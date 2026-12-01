#!/usr/bin/env python

"""
Build the public CV PDFs into static/cv/ from the CV in the private ../data repo.

The CV's single source is ../data/markdown/cv_generic.{en,he}.md, which stays
private. This site publishes only the built PDF of the generic variant, with
the phone number taken out of the contact section: the sources, their history
and the targeted variants (ai, cloud, embedded, ...) are never published.

The site's CI cannot read the private repo, so the PDFs are committed: run this
by hand after editing the CV in ../data, then commit static/cv/. The PDF's
date is the source file's last commit (SOURCE_DATE_EPOCH), not the time of the
run. The bytes still differ from run to run (the xelatex/rspandoc output is not
reproducible), so commit the PDFs only when the CV itself changed.

Needs rspandoc and xelatex (with the Hebrew support ../data's build installs).
"""

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT.parent / "data"
TARGET = ROOT / "static" / "cv"
LANGS = ("en", "he")

# A contact bullet holding a phone number: "- +972-50-..." or the RTL
# "- 972-50-...+" of the Hebrew file.
PHONE = re.compile(r"^- [+\d][\d+ ()-]{8,}")


def source(lang: str) -> Path:
    return DATA / "markdown" / f"cv_generic.{lang}.md"


def target(lang: str) -> Path:
    return TARGET / f"mark-veltzer-cv.{lang}.pdf"


def strip_phone(text: str) -> str:
    """The CV without its phone line; fails unless there is exactly one."""
    lines = text.splitlines(keepends=True)
    kept = [line for line in lines if not PHONE.match(line)]
    if len(lines) - len(kept) != 1:
        msg = f"expected exactly one phone line, found {len(lines) - len(kept)}"
        raise ValueError(msg)
    return "".join(kept)


def commit_epoch(path: Path) -> str:
    return subprocess.run(
        ["git", "-C", str(path.parent), "log", "-1", "--format=%ct", "--", path.name],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def build(lang: str) -> None:
    src = source(lang)
    public = strip_phone(src.read_text(encoding="utf-8"))
    env = dict(os.environ, SOURCE_DATE_EPOCH=commit_epoch(src))
    TARGET.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        md = Path(tmp) / src.name
        md.write_text(public, encoding="utf-8")
        subprocess.run(
            ["rspandoc", "convert", "--pdf-engine=xelatex", "-o", str(target(lang)), str(md)],
            check=True,
            env=env,
        )
    print(f"{src} -> {target(lang).relative_to(ROOT)}")


def main() -> int:
    if not DATA.is_dir():
        print(f"{DATA} not found: clone the data repo next to this one", file=sys.stderr)
        return 1
    for lang in LANGS:
        build(lang)
    return 0


if __name__ == "__main__":
    sys.exit(main())
