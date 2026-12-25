#!/usr/bin/env python3
"""Catalogue of the scores.

  catalog.py           update the table in README.md
  catalog.py --check   fail if a score is badly named, lacks data or is not in the table
  catalog.py --dist    copy the compiled files from build/ to dist/
  catalog.py --site    build the web page, with the compiled files, in site/

Each score is scores/<composer>/<work>/<piece>_<instrument>.ly, and the rest of
the data is read from its \\header block.
"""

import re
import shutil
import sys
from html import escape
from itertools import groupby
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
PAGE = ROOT / "scripts" / "index.template.html"
SITE = "https://xavierjimenezalban.github.io/music-scores"
DOWNLOAD = "https://github.com/xavierjimenezalban/music-scores/releases/latest/download"
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"

SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
# Movement numbers have two digits (06-menuet) so that files sort correctly
PATH = re.compile(rf"({SLUG})/({SLUG})/((?!\d-){SLUG})_({SLUG})\.ly")
FIELDS = ("composer", "title", "catalog-key", "catalog-style",
          "catalog-difficulty", "catalog-type")
ALLOWED = {
    "catalog-difficulty": ("Beginner", "Intermediate", "Advanced"),
    "catalog-type": ("Original", "Transcription", "Arrangement", "Edition"),
}


def read_score(path, errors):
    """Return the data of a score, or None if something is wrong with it."""
    rel = path.relative_to(ROOT / "scores").as_posix()
    match = PATH.fullmatch(rel)
    if not match:
        errors.append(f"{rel}: expected <composer>/<work>/<piece>_<instrument>.ly, "
                      "in lowercase, with hyphens, no accents and two-digit "
                      "movement numbers (06-menuet)")
        return None
    composer, work, piece, instrument = match.groups()

    source = re.sub(r"%\{.*?%\}", "", path.read_text(encoding="utf-8"), flags=re.S)
    source = re.sub(r"^\s*%.*$", "", source, flags=re.M)
    data = {}
    ok = True
    for field in FIELDS:
        found = re.search(rf'^\s*{field}\s*=\s*"([^"]+)"', source, flags=re.M)
        if not found:
            errors.append(f'{rel}: missing {field} = "..." in \\header')
            ok = False
            continue
        data[field] = found.group(1)
        allowed = ALLOWED.get(field)
        if allowed and data[field] not in allowed:
            errors.append(f"{rel}: {field} must be one of: {', '.join(allowed)}")
            ok = False
    if not ok:
        return None

    # A single-piece work repeats its name in the file: write it only once
    parts = [composer, work, piece, instrument]
    if piece == work:
        parts.remove(piece)
    data["build"] = ROOT / "build" / rel.removesuffix(".ly")
    data["asset"] = "_".join(parts)
    data["instrument"] = instrument.replace("-", " ").capitalize()
    data["midi"] = "\\midi" in source
    return data


def table(scores):
    rows = ["| Composer | Work | Instrument | Key | Style | Difficulty | Type | Download |",
            "|---|---|---|---|---|---|---|---|"]
    for s in scores:
        links = [f"[View]({SITE}/{s['asset']}.pdf)",
                 f"[PDF]({DOWNLOAD}/{s['asset']}.pdf)"]
        if s["midi"]:
            links.append(f"[MIDI]({DOWNLOAD}/{s['asset']}.midi)")
        cells = [s["composer"], s["title"], s["instrument"], s["catalog-key"],
                 s["catalog-style"], s["catalog-difficulty"], s["catalog-type"],
                 " · ".join(links)]
        rows.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
    return "\n".join(rows)


def web_page(scores):
    """Return the web page: the scores grouped by composer."""
    html = []
    for composer, group in groupby(scores, key=lambda s: s["composer"]):
        html.append(f"<section>\n<h2>{escape(composer)}</h2>\n<ul>")
        for s in group:
            details = " · ".join(s[k] for k in ("instrument", "catalog-key", "catalog-style",
                                                "catalog-difficulty", "catalog-type"))
            files = [f'<a href="{s["asset"]}.pdf" download>PDF</a>']
            if s["midi"]:
                files.append(f'<a href="{s["asset"]}.midi" download>MIDI</a>')
            html.append(f'<li>\n<a class="title" href="{s["asset"]}.pdf">{escape(s["title"])}</a>\n'
                        f'<p>{escape(details)}</p>\n'
                        f'<p class="files">Download: {" · ".join(files)}</p>\n</li>')
        html.append("</ul>\n</section>")
    return Template(PAGE.read_text(encoding="utf-8")).substitute(
        catalog="\n".join(html), url=f"{SITE}/")


def copy_files(scores, folder):
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir()
    for s in scores:
        for ext in ["pdf"] + ["midi"] * s["midi"]:
            target = folder / f"{s['asset']}.{ext}"
            shutil.copyfile(f"{s['build']}.{ext}", target)
            print(target.relative_to(ROOT))


def main():
    option = sys.argv[1] if len(sys.argv) > 1 else ""
    if option not in ("", "--check", "--dist", "--site"):
        sys.exit(__doc__)

    errors = []
    paths = sorted((ROOT / "scores").rglob("*.ly"))
    scores = [read_score(p, errors) for p in paths]
    if errors:
        sys.exit("\n".join(errors))

    if option in ("--dist", "--site"):
        folder = ROOT / option.strip("-")
        copy_files(scores, folder)
        if option == "--site":
            (folder / "index.html").write_text(web_page(scores), encoding="utf-8")
        return

    readme = README.read_text(encoding="utf-8")
    before, rest = readme.split(START)
    after = rest.split(END)[1]
    updated = f"{before}{START}\n{table(scores)}\n{END}{after}"
    if option == "--check":
        if updated != readme:
            sys.exit("The catalogue in README.md is out of date: run 'make catalog'")
    elif updated != readme:
        README.write_text(updated, encoding="utf-8")
    print(f"Catalogue up to date: {len(scores)} score(s)")


if __name__ == "__main__":
    main()
