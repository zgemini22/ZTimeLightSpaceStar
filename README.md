# ZTimeLightSpace 🌟

Personal website of Shengxing Zhang, in English and Simplified Chinese.

A static site with no framework and no runtime dependencies: `build.py` walks a
content tree and writes plain HTML into `dist/`, which nginx serves directly.
Both languages ship in every page and the stylesheet reveals one, so switching
language is instant, works from any page, and needs no second copy of the site.

## Build

```sh
python3 build.py            # -> dist/
python3 -m http.server -d dist 8000
```

Python 3.9+. No packages to install.

## Layout

```
build.py                   the whole build: templates, chrome, page emission
src/structure.py           the site outline — every page declared once
src/content/               page text, keyed by path, English + Chinese
src/styles/site.css        one stylesheet
src/scripts/               site.js (chrome), archive.js (scripted-murder index)
data/app.json              Three-Column Notebook release metadata
data/scripted-murder.json  the archive's data
downloads/                 released APKs (not in git)
tools/                     data converters
deploy/                    nginx config and the deploy script
dist/                      build output (not in git)
```

To add a page: add a `Node` to `src/structure.py` and an entry with the same
key to `src/content/`. Navigation, sibling lists, prev/next links and the
sitemap all follow from the tree — the build fails loudly if a declared page
has no content.

## The five sections

**How to Be Happy** (cooking · the scripted-murder archive · CBT · dating ·
classical music: Beethoven, Debussy, Mozart) · **Learn** (relativity · computer
fundamentals · AI · psychology, with the Three-Column Notebook app · personal
care) · **Outlook** (nonviolent communication · intimate relationships ·
interpersonal communication) · **Work** (first use of ChatGPT, Gemini and
Claude, dated) · **About**.

## Scripted-murder archive

`/happy/cooking/scripted-murder/` renders `data/scripted-murder.json` in the
browser with full-text search, genre filters, year and status filters, and
sorting by date, rating or title.

Generate the data from a spreadsheet:

```sh
python3 tools/xlsx_to_json.py records.xlsx --list-headers   # check the mapping
python3 tools/xlsx_to_json.py records.xlsx -o data/scripted-murder.json
python3 build.py
```

The converter reads `.xlsx` directly (no third-party library), plus `.csv` and
`.tsv`. Column headers are matched in either language — `剧本名`/`title`,
`题材`/`genre`, `游玩日期`/`date` and so on, listed in `HEADERS` at the top of
the script. Columns it doesn't recognise are folded into each entry's notes
rather than dropped. Ratings on a /10 or /100 scale are rescaled to 5;
dates are normalised to `YYYY-MM-DD`.

**The current `data/scripted-murder.json` holds four placeholder rows** and is
flagged `"sample": true`, which makes the page show a banner saying so. Running
the converter clears both.

## Three-Column Notebook app

Source: [zgemini22/CBT-Three-Column](https://github.com/zgemini22/CBT-Three-Column).

The site publishes the app at `/learn/psychology/three-column-notebook/`, with
a download page carrying its version, file size, author and SHA-256, and the
full licence.

To publish a build:

```sh
python3 tools/update_apk.py downloads/three-column-notebook-1.0.apk
python3 build.py
```

`update_apk.py` copies the APK into `downloads/`, computes its exact size and
SHA-256, stamps the release date, and sets `available: true` in
`data/app.json`. Until then the download page states plainly that no build has
been published and the button stays disabled.

The app's About screen links to
`https://<host>/psychology/cbt/three-column-notebook/license/`, so the build
publishes the licence at that path as well as under Learn → Psychology. Don't
remove it without also changing `license_url` in the app's `strings.xml`.

## Deploy

```sh
./deploy/deploy.sh --dry-run     # show what would change
./deploy/deploy.sh
```

Builds, rsyncs `dist/` to `/var/www/ztimelightspace` on the host, installs
`deploy/nginx.conf`, reloads nginx, and checks that the home page and the
app's licence URL both return 200. Configure with `HOST`, `REMOTE_USER`, `KEY`
and `REMOTE_ROOT` environment variables; the defaults target
`ubuntu@52.77.216.225` with the Lightsail key at
`~/.ssh/LightsailDefaultKey-ap-southeast-1.pem`.

The app links to its licence over **https**, and no public CA issues
certificates for a bare IP address. Either point a domain at the host and run
certbot, or install a self-signed certificate and accept the browser warning —
both routes are written out at the bottom of `deploy/nginx.conf`.

## Design

Night by default, with a day theme. One serif family carries the site; the only
ornament is a single soft field of colour behind the large headings — Debussy's
sea-green and twilight violet. No external fonts, no analytics, no trackers, no
cookies. The only stored state is your language and theme choice, in
`localStorage`.

## Licence

[PolyForm Noncommercial License 1.0.0](LICENSE). Use, copy and modify it for any
noncommercial purpose. **Commercial use is prohibited without the author's prior
written permission.**
