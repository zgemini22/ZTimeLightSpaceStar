#!/usr/bin/env bash
# Build the site and publish it to the Lightsail host over SSH.
#
#   ./deploy/deploy.sh                        # uses the defaults below
#   KEY=~/keys/lightsail.pem ./deploy/deploy.sh
#   HOST=example.com REMOTE_USER=ubuntu ./deploy/deploy.sh
#
# Idempotent: rsync only sends what changed, and --delete removes files that
# no longer exist in the build so stale pages can't linger on the server.
# Pass --dry-run to see what would be transferred without touching the host.

set -euo pipefail

HOST="${HOST:-52.77.216.225}"
REMOTE_USER="${REMOTE_USER:-ubuntu}"
KEY="${KEY:-$HOME/.ssh/LightsailDefaultKey-ap-southeast-1.pem}"
REMOTE_ROOT="${REMOTE_ROOT:-/var/www/ztimelightspace}"
DRY_RUN=""

for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN="--dry-run" ;;
    *) echo "unknown argument: $arg" >&2; exit 2 ;;
  esac
done

cd "$(dirname "$0")/.."

if [[ ! -f "$KEY" ]]; then
  echo "private key not found: $KEY" >&2
  echo "set KEY=/path/to/key.pem, or copy the .pem there (chmod 600)." >&2
  exit 1
fi
chmod 600 "$KEY" 2>/dev/null || true

SSH="ssh -i $KEY -o StrictHostKeyChecking=accept-new"

echo "==> building"
python3 build.py

echo "==> preparing $REMOTE_USER@$HOST:$REMOTE_ROOT"
$SSH "$REMOTE_USER@$HOST" "
  set -e
  if ! command -v nginx >/dev/null; then
    sudo apt-get update -qq && sudo apt-get install -y nginx
  fi
  sudo mkdir -p '$REMOTE_ROOT'
  sudo chown -R $REMOTE_USER:$REMOTE_USER '$REMOTE_ROOT'
"

echo "==> syncing"
# shellcheck disable=SC2086
rsync -avz --delete $DRY_RUN -e "$SSH" dist/ "$REMOTE_USER@$HOST:$REMOTE_ROOT/"

if [[ -n "$DRY_RUN" ]]; then
  echo "==> dry run complete, nothing was changed"
  exit 0
fi

echo "==> installing nginx config"
scp -i "$KEY" -o StrictHostKeyChecking=accept-new \
    deploy/nginx.conf "$REMOTE_USER@$HOST:/tmp/ztimelightspace.conf"
$SSH "$REMOTE_USER@$HOST" "
  set -e
  sudo mv /tmp/ztimelightspace.conf /etc/nginx/sites-available/ztimelightspace
  sudo ln -sf /etc/nginx/sites-available/ztimelightspace \
              /etc/nginx/sites-enabled/ztimelightspace
  sudo rm -f /etc/nginx/sites-enabled/default
  sudo nginx -t
  sudo systemctl reload nginx
"

echo "==> verifying"
code=$(curl -s -o /dev/null -w '%{http_code}' "http://$HOST/")
lic=$(curl -s -o /dev/null -w '%{http_code}' \
      "http://$HOST/psychology/cbt/three-column-notebook/license/")
echo "    /                                              $code"
echo "    /psychology/cbt/three-column-notebook/license/ $lic  (linked from the app)"

if [[ "$code" == "200" && "$lic" == "200" ]]; then
  echo "==> live at http://$HOST/"
else
  echo "==> deployed, but a check did not return 200 — see the output above" >&2
  exit 1
fi
