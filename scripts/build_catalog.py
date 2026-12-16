#!/usr/bin/env python3
"""Generate the skill table in README.md and skills/README.md from catalog.json."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from skilllib import ROOT, CatalogError, render_all


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="exit 1 if generated files are stale")
    args = parser.parse_args(argv)

    try:
        rendered = render_all(args.root)
    except (CatalogError, ValueError) as exc:
        print(f"build_catalog: {exc}", file=sys.stderr)
        return 1

    stale = []
    for relative, content in rendered.items():
        path = args.root / relative
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == content:
            continue
        stale.append(relative)
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")

    if args.check and stale:
        print("build_catalog: 生成ファイルが古い: " + ", ".join(stale), file=sys.stderr)
        print("python3 scripts/build_catalog.py を実行して更新する", file=sys.stderr)
        return 1
    if not args.check:
        if stale:
            print("build_catalog: 更新した: " + ", ".join(stale))
        else:
            print("build_catalog: 変更なし")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
