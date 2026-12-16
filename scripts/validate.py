#!/usr/bin/env python3
"""Validate the public skill home: catalog, frontmatter, links, generated docs, privacy, and review dates."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

from skilllib import (
    CATALOG_FILENAME,
    SKILLS_DIRNAME,
    STATUS_LABELS,
    CatalogError,
    load_catalog,
    parse_frontmatter,
    render_all,
)

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
XML_TAG_RE = re.compile(r"</?[A-Za-z][\w-]*\s[^>]*>")
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKILL_PATH_REF_RE = re.compile(r"(?<![\w/.-])((?:scripts|references|templates|assets)/[A-Za-z0-9._/-]+)")
REQUIRED_ENTRY_KEYS = (
    "name",
    "path",
    "category",
    "tags",
    "summary",
    "status",
    "last_reviewed",
    "review_by",
    "provenance",
    "license",
)
PRIVACY_RULES = (
    ("local home path", re.compile(r"(?:/Users/[A-Za-z0-9._-]+|~/\.(?:agent|claude|codex|local)\b)")),
    ("internal organization", re.compile(r"(?i)\b(?:wni|weathernews)\b|wni\.com|sea[-_]?genai")),
    ("internal system name", re.compile(r"api-agent-ops|site-sn-agent|obsidian/work|#sea-|sea-agent-ops")),
    (
        "credential-like value",
        re.compile(
            r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}"
            r"|xox[abprs]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{35}"
        ),
    ),
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
)
SCAN_SUFFIXES = {
    ".md",
    ".json",
    ".yml",
    ".yaml",
    ".txt",
    ".toml",
    ".sh",
    ".py",
    ".mjs",
    ".js",
    ".html",
    ".css",
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
}


def parse_iso_date(value: str) -> date | None:
    if not isinstance(value, str) or not DATE_RE.match(value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def check_catalog(root: Path, errors: list[str]) -> list[dict]:
    try:
        catalog = load_catalog(root)
    except CatalogError as exc:
        errors.append(str(exc))
        return []
    if catalog.get("schema_version") != 1:
        errors.append("catalog.json: schema_version は 1 にする")
    interval = catalog.get("review_interval_days")
    if not isinstance(interval, int) or interval <= 0:
        errors.append("catalog.json: review_interval_days は正の整数にする")
    entries = catalog.get("skills")
    if not isinstance(entries, list) or not entries:
        errors.append("catalog.json: skills は1件以上の配列にする")
        return []

    seen = set()
    names = []
    for index, entry in enumerate(entries):
        label = f"catalog.json skills[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{label}: オブジェクトにする")
            continue
        missing = [key for key in REQUIRED_ENTRY_KEYS if key not in entry]
        if missing:
            errors.append(f"{label}: 必須項目が無い: {', '.join(missing)}")
            continue
        name = entry["name"]
        if not isinstance(name, str) or not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{label}: name は64文字以下の小文字英数ハイフンにする")
            continue
        names.append(name)
        if name in seen:
            errors.append(f"catalog.json: name が重複している: {name}")
        seen.add(name)
        expected_path = f"{SKILLS_DIRNAME}/{name}"
        if entry["path"] != expected_path:
            errors.append(f"{name}: path は {expected_path} にする")
        if not isinstance(entry["category"], str) or not entry["category"].strip():
            errors.append(f"{name}: category を入れる")
        if not isinstance(entry["tags"], list) or not all(isinstance(tag, str) and tag for tag in entry["tags"]):
            errors.append(f"{name}: tags は文字列の配列にする")
        if not isinstance(entry["summary"], str) or not entry["summary"].strip():
            errors.append(f"{name}: summary を入れる")
        if entry["status"] not in STATUS_LABELS:
            errors.append(f"{name}: status は {', '.join(STATUS_LABELS)} のどれか")
        if entry["provenance"] not in {"original", "adapted"}:
            errors.append(f"{name}: provenance は original か adapted")
        if not isinstance(entry["license"], str) or not entry["license"].strip():
            errors.append(f"{name}: license を入れる")
        last_reviewed = parse_iso_date(entry["last_reviewed"])
        review_by = parse_iso_date(entry["review_by"])
        if last_reviewed is None:
            errors.append(f"{name}: last_reviewed は YYYY-MM-DD にする")
        if review_by is None:
            errors.append(f"{name}: review_by は YYYY-MM-DD にする")
        if last_reviewed and review_by and review_by <= last_reviewed:
            errors.append(f"{name}: review_by は last_reviewed より後にする")
    if names != sorted(names):
        errors.append("catalog.json: skills は name 順に並べる")
    return entries


def check_skills(root: Path, entries: list[dict], errors: list[str], warnings: list[str]) -> int:
    skills_root = root / SKILLS_DIRNAME
    if not skills_root.is_dir():
        errors.append("skills/ ディレクトリが無い")
        return 0
    listed = {str(entry.get("name")) for entry in entries if isinstance(entry, dict) and entry.get("name")}
    actual = {path.name for path in skills_root.iterdir() if path.is_dir() and not path.name.startswith(".")}
    for extra in sorted(actual - listed):
        errors.append(f"skills/{extra}: catalog.json に無いスキルディレクトリ")
    allowed_skill_files = {skills_root / name / "SKILL.md" for name in listed}
    for skill_file in sorted(root.rglob("SKILL.md")):
        if any(part in {".git", "node_modules"} for part in skill_file.relative_to(root).parts):
            continue
        if skill_file not in allowed_skill_files:
            errors.append(
                f"{skill_file.relative_to(root)}: SKILL.md は skills/<name>/SKILL.md にだけ置く"
            )
    count = 0
    for name in sorted(listed):
        skill_dir = skills_root / name
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"skills/{name}: SKILL.md が無い")
            continue
        count += 1
        text = skill_file.read_text(encoding="utf-8")
        try:
            meta, body = parse_frontmatter(text)
        except ValueError as exc:
            errors.append(f"skills/{name}/SKILL.md: frontmatter を読めない: {exc}")
            continue
        if meta.get("name") != name:
            errors.append(f"skills/{name}/SKILL.md: name がディレクトリ名と一致しない")
        if not isinstance(meta.get("name"), str) or not NAME_RE.match(str(meta.get("name", ""))):
            errors.append(f"skills/{name}/SKILL.md: name の形式が不正")
        description = meta.get("description")
        if not isinstance(description, str) or not description.strip():
            errors.append(f"skills/{name}/SKILL.md: description が空")
        else:
            if len(description) > 1024:
                errors.append(f"skills/{name}/SKILL.md: description が1024文字を超える")
            if XML_TAG_RE.search(description):
                errors.append(f"skills/{name}/SKILL.md: description に XML タグのような文字列がある")
        if not body.strip():
            errors.append(f"skills/{name}/SKILL.md: 本文が空")
        line_count = len(body.splitlines())
        if line_count > 500:
            errors.append(f"skills/{name}/SKILL.md: 本文が500行を超える ({line_count}行)")
        if len(body.encode("utf-8")) > 24 * 1024:
            warnings.append(f"skills/{name}/SKILL.md: 本文が24KBを超える。詳細を references/ に分けるか検討する")
        if not meta.get("license"):
            errors.append(f"skills/{name}/SKILL.md: licence を frontmatter に入れる")
        entry = next((item for item in entries if item.get("name") == name), {})
        if entry and meta.get("license") and entry.get("license") != meta.get("license"):
            errors.append(f"skills/{name}: catalog.json と SKILL.md の license が一致しない")

        for md_file in sorted(skill_dir.rglob("*.md")):
            md_text = md_file.read_text(encoding="utf-8")
            for match in SKILL_PATH_REF_RE.finditer(md_text):
                token = match.group(1).rstrip(".,:;)]}`")
                if not token:
                    continue
                target = skill_dir / token.rstrip("/")
                if not target.exists():
                    errors.append(
                        f"{md_file.relative_to(root)}: 参照先が無い: {match.group(1)}"
                    )
    return count


def iter_markdown_files(root: Path) -> list[Path]:
    files = []
    for path in sorted(root.rglob("*.md")):
        relative_parts = path.relative_to(root).parts
        if any(part in {".git", "node_modules"} for part in relative_parts):
            continue
        files.append(path)
    return files


def strip_code(text: str) -> str:
    text = re.sub(r"(?ms)^```.*?^```\s*$", "", text)
    text = re.sub(r"`[^`\n]*`", "", text)
    return text


def check_links(root: Path, errors: list[str]) -> int:
    checked = 0
    for md_file in iter_markdown_files(root):
        checked += 1
        text = strip_code(md_file.read_text(encoding="utf-8"))
        for match in MARKDOWN_LINK_RE.finditer(text):
            raw = match.group(1).strip()
            if raw.startswith("<") and ">" in raw:
                target = raw[1 : raw.index(">")]
            else:
                target = raw.split()[0] if raw else ""
            if not target:
                continue
            if target.startswith(("#", "http://", "https://", "mailto:", "tel:")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (md_file.parent / target_path).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                errors.append(f"{md_file.relative_to(root)}: リポジトリ外を指すローカルリンク: {target}")
                continue
            if not resolved.exists():
                errors.append(f"{md_file.relative_to(root)}: リンク先が無い: {target}")
    return checked


def check_generated(root: Path, errors: list[str]) -> None:
    try:
        rendered = render_all(root)
    except (CatalogError, ValueError) as exc:
        errors.append(f"生成物を比較できない: {exc}")
        return
    for relative, content in rendered.items():
        path = root / relative
        if not path.is_file():
            errors.append(f"{relative}: 生成物が無い")
            continue
        if path.read_text(encoding="utf-8") != content:
            errors.append(f"{relative}: 生成物が古い。python3 scripts/build_catalog.py を実行する")


def check_privacy(root: Path, errors: list[str]) -> None:
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(root)
        if any(part in {".git", "scripts", "tests", "profile-3d-contrib", "node_modules"} for part in relative.parts):
            continue
        suffix = path.suffix.lower()
        if suffix not in SCAN_SUFFIXES and path.name not in {"LICENSE", "README"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for line_number, line in enumerate(text.splitlines(), 1):
            for label, pattern in PRIVACY_RULES:
                if pattern.search(line):
                    errors.append(f"{relative}:{line_number}: 公開できない文字列の疑い ({label})")


def check_workflows(root: Path, errors: list[str]) -> int:
    workflows_dir = root / ".github" / "workflows"
    if not workflows_dir.is_dir():
        return 0
    count = 0
    for workflow in sorted([*workflows_dir.glob("*.yml"), *workflows_dir.glob("*.yaml")]):
        count += 1
        text = workflow.read_text(encoding="utf-8")
        for line_number, line in enumerate(text.splitlines(), 1):
            match = re.match(r"""^\s*(?:-\s*)?uses:\s*["']?([^"'\s#]+)""", line)
            if not match:
                continue
            value = match.group(1)
            if value.startswith("./"):
                continue
            if "@" not in value:
                errors.append(
                    f"{workflow.relative_to(root)}:{line_number}: アクションを commit SHA で固定する ({value})"
                )
                continue
            ref = value.rsplit("@", 1)[1]
            if not re.fullmatch(r"[0-9a-f]{40}", ref):
                errors.append(
                    f"{workflow.relative_to(root)}:{line_number}: アクションを commit SHA で固定する ({value})"
                )
    return count


def check_review(
    entries: list[dict],
    interval: int | None,
    today: date,
    strict_review: bool,
    errors: list[str],
    warnings: list[str],
) -> date | None:
    next_due = None
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        name = entry.get("name", "?")
        last_reviewed = parse_iso_date(entry.get("last_reviewed", ""))
        review_by = parse_iso_date(entry.get("review_by", ""))
        if review_by is None:
            continue
        if last_reviewed is not None and interval and (review_by - last_reviewed).days != interval:
            errors.append(
                f"{name}: review_by は last_reviewed + {interval}日に設定する"
            )
        if next_due is None or review_by < next_due:
            next_due = review_by
        if review_by < today:
            message = f"{name}: レビュー期限切れ ({review_by.isoformat()})。catalog.json の last_reviewed と review_by を更新する"
            if strict_review:
                errors.append(message)
            else:
                warnings.append(message)
    return next_due


def validate_repo(
    root: Path = Path("."), today: date | None = None, strict_review: bool = False
) -> dict:
    root = Path(root).resolve()
    today = today or date.today()
    errors: list[str] = []
    warnings: list[str] = []
    entries = check_catalog(root, errors)
    interval = None
    try:
        raw_interval = load_catalog(root).get("review_interval_days")
        if isinstance(raw_interval, int) and raw_interval > 0:
            interval = raw_interval
    except CatalogError:
        pass
    skill_count = check_skills(root, entries, errors, warnings)
    link_files = check_links(root, errors)
    workflow_files = check_workflows(root, errors)
    check_generated(root, errors)
    check_privacy(root, errors)
    next_due = check_review(entries, interval, today, strict_review, errors, warnings)
    return {
        "errors": errors,
        "warnings": warnings,
        "skill_count": skill_count,
        "link_files": link_files,
        "workflow_files": workflow_files,
        "next_due": next_due,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--today", help="YYYY-MM-DD (default: today)")
    parser.add_argument(
        "--strict-review",
        action="store_true",
        help="fail when a skill is past its review_by date",
    )
    args = parser.parse_args(argv)
    today = parse_iso_date(args.today) if args.today else None
    if args.today and today is None:
        print("validate: --today は YYYY-MM-DD で指定する", file=sys.stderr)
        return 2

    result = validate_repo(args.root, today=today, strict_review=args.strict_review)
    print(
        f"skills: {result['skill_count']} 件, markdown: {result['link_files']} ファイル, "
        f"workflows: {result['workflow_files']} ファイル"
    )
    if result["next_due"]:
        print(f"next review due: {result['next_due'].isoformat()}")
    for warning in result["warnings"]:
        print(f"[warn] {warning}")
    for error in result["errors"]:
        print(f"[error] {error}", file=sys.stderr)
    if result["errors"]:
        print(f"validate: NG ({len(result['errors'])} errors)", file=sys.stderr)
        return 1
    print("validate: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
