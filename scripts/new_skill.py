#!/usr/bin/env python3
"""Scaffold a new public skill and register it in catalog.json."""

from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from pathlib import Path

from build_catalog import main as build_main
from skilllib import ROOT, SKILLS_DIRNAME, CatalogError, dump_catalog, load_catalog
from validate import NAME_RE


def create_skill(
    root: Path,
    name: str,
    category: str,
    summary: str,
    tags: list[str],
    *,
    description: str | None = None,
    license_name: str = "MIT",
    today: date | None = None,
) -> Path:
    root = Path(root).resolve()
    if not NAME_RE.match(name) or len(name) > 64:
        raise ValueError("name は64文字以下の小文字英数ハイフンにする")
    catalog = load_catalog(root)
    entries = catalog.get("skills")
    if not isinstance(entries, list):
        raise ValueError("catalog.json の skills は配列にする")
    if any(isinstance(entry, dict) and entry.get("name") == name for entry in entries):
        raise ValueError(f"{name} は catalog.json に登録済み")
    skill_dir = root / SKILLS_DIRNAME / name
    if skill_dir.exists():
        raise ValueError(f"{skill_dir} が既にある")
    template_path = root / "templates" / "SKILL.md.tmpl"
    template = template_path.read_text(encoding="utf-8")
    body = (
        template.replace("__NAME__", name)
        .replace("__DESCRIPTION__", description or summary)
        .replace("__LICENSE__", license_name)
    )
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text(body, encoding="utf-8")

    today = today or date.today()
    interval = catalog.get("review_interval_days", 90)
    entries.append(
        {
            "name": name,
            "path": f"{SKILLS_DIRNAME}/{name}",
            "category": category,
            "tags": tags,
            "summary": summary,
            "status": "experimental",
            "last_reviewed": today.isoformat(),
            "review_by": (today + timedelta(days=int(interval))).isoformat(),
            "provenance": "original",
            "license": license_name,
        }
    )
    entries.sort(key=lambda entry: str(entry.get("name", "")))
    catalog["skills"] = entries
    dump_catalog(root, catalog)
    return skill_dir


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("--category", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--tags", default="", help="comma-separated tags")
    parser.add_argument("--description", help="frontmatter description (default: summary)")
    parser.add_argument("--license", default="MIT", dest="license_name")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--today", help="YYYY-MM-DD (default: today)")
    args = parser.parse_args(argv)
    try:
        today = date.fromisoformat(args.today) if args.today else None
    except ValueError:
        print("new_skill: --today は YYYY-MM-DD で指定する", file=sys.stderr)
        return 2
    tags = [tag.strip() for tag in args.tags.split(",") if tag.strip()]
    try:
        skill_dir = create_skill(
            args.root,
            args.name,
            args.category,
            args.summary,
            tags,
            description=args.description,
            license_name=args.license_name,
            today=today,
        )
    except (CatalogError, ValueError) as exc:
        print(f"new_skill: {exc}", file=sys.stderr)
        return 1
    code = build_main(["--root", str(args.root)])
    if code:
        return code
    print(f"new_skill: {skill_dir.relative_to(Path(args.root).resolve())} を作成した")
    print("SKILL.md を書き、python3 scripts/validate.py を実行してから PR を出す")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
