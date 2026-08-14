#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Turn a scripted-murder (剧本杀) spreadsheet into the site's archive JSON.

    python3 tools/xlsx_to_json.py records.xlsx -o data/scripted-murder.json
    python3 tools/xlsx_to_json.py records.csv  -o data/scripted-murder.json

Reads .xlsx directly (a zip of XML — no third-party library needed) or .csv /
.tsv. The first non-empty row is treated as the header; columns are matched
against the aliases in HEADERS below, in either language, ignoring case,
spaces and punctuation. Unrecognised columns are not discarded — they are
folded into the entry's notes so nothing from the workbook is silently lost.

Run `--list-headers` to see what a workbook's columns mapped to before
committing to a conversion.
"""

import argparse
import csv
import json
import re
import sys
import zipfile
from datetime import date, datetime, timedelta
from pathlib import Path
from xml.etree import ElementTree

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

#: canonical field -> header spellings that map onto it
HEADERS = {
    "title":      ["title", "name", "script", "剧本", "剧本名", "本名", "名称", "标题"],
    "titleEn":    ["titleen", "englishtitle", "英文名", "英文标题"],
    "genre":      ["genre", "genres", "tag", "tags", "type", "category",
                   "题材", "类型", "标签", "分类"],
    "players":    ["players", "playercount", "people", "人数", "玩家人数", "几人本"],
    "duration":   ["duration", "length", "hours", "time", "时长", "游戏时长"],
    "difficulty": ["difficulty", "level", "难度", "难度等级"],
    "date":       ["date", "played", "playdate", "dateplayed", "日期",
                   "游玩日期", "时间", "游玩时间"],
    "venue":      ["venue", "shop", "store", "place", "店", "店铺", "场馆", "店名"],
    "city":       ["city", "location", "城市", "地点"],
    "dm":         ["dm", "host", "gm", "主持人", "dm主持", "主持"],
    "role":       ["role", "character", "角色", "扮演角色", "人物"],
    "rating":     ["rating", "score", "stars", "评分", "打分", "星级"],
    "status":     ["status", "state", "状态"],
    "notes":      ["notes", "note", "comment", "comments", "review", "verdict",
                   "备注", "评价", "感想", "短评", "笔记"],
}

STATUS_PLAYED = {"played", "done", "玩过", "已玩", "完成"}
STATUS_WISH = {"wishlist", "want", "todo", "想玩", "待玩", "未玩"}

_norm_re = re.compile(r"[\s_\-/·.()（）\[\]【】:：,，]+")


def norm(s: str) -> str:
    return _norm_re.sub("", str(s or "")).strip().lower()


ALIAS = {norm(a): field for field, aliases in HEADERS.items() for a in aliases}


# ── .xlsx reading ───────────────────────────────────────────────────────

def col_index(ref: str) -> int:
    """'C7' -> 2 (zero-based column)."""
    letters = "".join(ch for ch in ref if ch.isalpha())
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch.upper()) - 64)
    return n - 1


def serial_to_date(value: float) -> str:
    """Excel stores dates as days since 1899-12-30 (its 1900 leap-year bug)."""
    try:
        return (date(1899, 12, 30) + timedelta(days=float(value))).isoformat()
    except (ValueError, OverflowError):
        return str(value)


def read_xlsx(path: Path, sheet: int = 0):
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ElementTree.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall(f"{NS}si"):
                shared.append("".join(t.text or "" for t in si.iter(f"{NS}t")))

        # Number formats tell us which numeric cells are really dates.
        date_styles = set()
        if "xl/styles.xml" in z.namelist():
            styles = ElementTree.fromstring(z.read("xl/styles.xml"))
            custom = {}
            for nf in styles.iter(f"{NS}numFmt"):
                custom[int(nf.get("numFmtId"))] = nf.get("formatCode", "")
            xfs = styles.find(f"{NS}cellXfs")
            if xfs is not None:
                for i, xf in enumerate(xfs.findall(f"{NS}xf")):
                    fid = int(xf.get("numFmtId", 0))
                    code = custom.get(fid, "")
                    if (14 <= fid <= 22) or (fid >= 164 and re.search(r"[ymd]", code)):
                        date_styles.add(i)

        sheets = sorted(n for n in z.namelist()
                        if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n))
        if not sheets:
            raise SystemExit(f"{path}: no worksheets found")
        if sheet >= len(sheets):
            raise SystemExit(f"{path}: sheet {sheet} out of range ({len(sheets)})")
        root = ElementTree.fromstring(z.read(sheets[sheet]))

        for row in root.iter(f"{NS}row"):
            cells = {}
            for c in row.findall(f"{NS}c"):
                ref = c.get("r") or ""
                idx = col_index(ref) if ref else len(cells)
                ctype = c.get("t")
                if ctype == "inlineStr":
                    node = c.find(f"{NS}is")
                    text = "".join(t.text or "" for t in node.iter(f"{NS}t")) if node is not None else ""
                else:
                    v = c.find(f"{NS}v")
                    text = v.text if v is not None and v.text is not None else ""
                    if ctype == "s" and text != "":
                        text = shared[int(text)]
                    elif ctype is None and text != "":
                        style = c.get("s")
                        if style is not None and int(style) in date_styles:
                            text = serial_to_date(text)
                cells[idx] = (text or "").strip()
            if cells:
                width = max(cells) + 1
                yield [cells.get(i, "") for i in range(width)]


def read_delimited(path: Path):
    delim = "\t" if path.suffix.lower() in (".tsv", ".tab") else ","
    with path.open(newline="", encoding="utf-8-sig") as fh:
        for row in csv.reader(fh, delimiter=delim):
            yield [(c or "").strip() for c in row]


# ── Normalisation ───────────────────────────────────────────────────────

def clean_date(value: str) -> str:
    v = str(value or "").strip()
    if not v:
        return ""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return v
    v = v.replace("年", "-").replace("月", "-").replace("日", "")
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d/%m/%Y", "%m/%d/%Y", "%Y-%m", "%Y.%m.%d"):
        try:
            return datetime.strptime(v.strip("-"), fmt).date().isoformat()
        except ValueError:
            continue
    m = re.search(r"(20\d{2})\D{0,2}(\d{1,2})?\D{0,2}(\d{1,2})?", v)
    if m:
        y, mo, d = m.group(1), m.group(2) or "1", m.group(3) or "1"
        try:
            return date(int(y), int(mo), int(d)).isoformat()
        except ValueError:
            return y
    return v


def clean_rating(value):
    v = str(value or "").strip()
    if not v:
        return None
    stars = v.count("★") + v.count("*") + v.count("⭐")
    if stars:
        return float(stars)
    m = re.search(r"\d+(\.\d+)?", v)
    if not m:
        return None
    n = float(m.group(0))
    if n > 5:                      # a /10 or /100 scale
        n = n / 2 if n <= 10 else n / 20
    return round(min(n, 5) * 2) / 2


def clean_status(value, played_date):
    v = norm(value)
    if v in STATUS_WISH:
        return "wishlist"
    if v in STATUS_PLAYED:
        return "played"
    if value:
        return str(value).strip()
    return "played" if played_date else "wishlist"


def split_genres(value):
    parts = re.split(r"[,，/、;；|\s]+", str(value or "").strip())
    return [p for p in parts if p]


def convert(rows, keep_extra=True):
    rows = [r for r in rows if any(str(c).strip() for c in r)]
    if not rows:
        raise SystemExit("no rows found")

    header = rows[0]
    mapping, unmapped = {}, {}
    for i, cell in enumerate(header):
        field = ALIAS.get(norm(cell))
        if field and field not in mapping.values():
            mapping[i] = field
        elif str(cell).strip():
            unmapped[i] = str(cell).strip()

    if "title" not in mapping.values():
        raise SystemExit(
            "no title column recognised. Headers seen: "
            + ", ".join(repr(h) for h in header if str(h).strip())
            + "\nAdd the spelling to HEADERS in tools/xlsx_to_json.py.")

    entries = []
    for row in rows[1:]:
        rec = {}
        for i, field in mapping.items():
            if i < len(row):
                rec[field] = str(row[i]).strip()
        if not rec.get("title") and not rec.get("titleEn"):
            continue

        extras = []
        if keep_extra:
            for i, label in unmapped.items():
                if i < len(row) and str(row[i]).strip():
                    extras.append(f"{label}: {str(row[i]).strip()}")

        notes = " · ".join(filter(None, [rec.get("notes", "")] + extras))
        played = clean_date(rec.get("date", ""))
        entries.append({
            "title": rec.get("title", ""),
            "titleEn": rec.get("titleEn", ""),
            "genre": split_genres(rec.get("genre", "")),
            "players": rec.get("players", ""),
            "duration": rec.get("duration", ""),
            "difficulty": rec.get("difficulty", ""),
            "date": played,
            "venue": rec.get("venue", ""),
            "city": rec.get("city", ""),
            "dm": rec.get("dm", ""),
            "role": rec.get("role", ""),
            "rating": clean_rating(rec.get("rating")),
            "status": clean_status(rec.get("status"), played),
            "notes": notes,
        })

    return entries, mapping, unmapped, header


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("workbook", help=".xlsx, .csv or .tsv file")
    ap.add_argument("-o", "--out", default="data/scripted-murder.json")
    ap.add_argument("--sheet", type=int, default=0, help="sheet index (xlsx)")
    ap.add_argument("--drop-extra-columns", action="store_true",
                    help="discard unrecognised columns instead of folding "
                         "them into notes")
    ap.add_argument("--list-headers", action="store_true",
                    help="report the column mapping and exit without writing")
    args = ap.parse_args()

    src = Path(args.workbook)
    if not src.exists():
        raise SystemExit(f"{src}: not found")

    reader = read_xlsx(src, args.sheet) if src.suffix.lower() in (".xlsx", ".xlsm") \
        else read_delimited(src)
    entries, mapping, unmapped, header = convert(
        list(reader), keep_extra=not args.drop_extra_columns)

    if args.list_headers:
        print(f"{src.name}: {len(header)} columns, {len(entries)} entries\n")
        for i, cell in enumerate(header):
            if not str(cell).strip():
                continue
            target = mapping.get(i)
            print(f"  {chr(65 + i) if i < 26 else i:>3}  {str(cell)[:28]:<30} "
                  f"-> {target or ('notes (unmapped)' if i in unmapped else '—')}")
        return

    out = Path(args.out)
    existing = {}
    if out.exists():
        try:
            existing = json.loads(out.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            existing = {}

    payload = {
        "_comment": existing.get("_comment",
                                 "Generated by tools/xlsx_to_json.py."),
        "sample": False,
        "generated": datetime.now().astimezone().isoformat(timespec="seconds"),
        "source": src.name,
        "schema": existing.get("schema", {}),
        "entries": entries,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
                   encoding="utf-8")

    played = sum(1 for e in entries if e["status"] == "played")
    genres = {g for e in entries for g in e["genre"]}
    print(f"wrote {len(entries)} entries ({played} played) "
          f"across {len(genres)} genres -> {out}")
    if unmapped and not args.drop_extra_columns:
        print("folded into notes: " + ", ".join(sorted(unmapped.values())))
    print("now run: python3 build.py")


if __name__ == "__main__":
    sys.exit(main())
