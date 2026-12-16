"""Shared helpers for the skill catalog and validation scripts."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIRNAME = "skills"
CATALOG_FILENAME = "catalog.json"
CATEGORY_LABELS = {
    "writing": "文章",
    "ui": "UI・フロントエンド",
    "diagram": "図・構成図",
    "engineering": "開発",
    "productivity": "生産性",
    "research": "調査",
}
STATUS_LABELS = {
    "stable": "安定",
    "beta": "ベータ",
    "experimental": "実験",
    "deprecated": "非推奨",
}


class CatalogError(RuntimeError):
    """Raised when catalog or skill metadata cannot be rendered."""


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Parse the small YAML frontmatter subset used by SKILL.md files."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("frontmatter must start with '---' on line 1")
    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        raise ValueError("frontmatter is missing a closing '---'")

    meta: dict = {}
    index = 1
    while index < end:
        line = lines[index]
        if not line.strip() or line.lstrip().startswith("#"):
            index += 1
            continue
        if line.startswith((" ", "\t")):
            raise ValueError(f"unexpected indented line {index + 1}")
        if ":" not in line:
            raise ValueError(f"line {index + 1} is not a key: value pair")
        key, raw = line.split(":", 1)
        key = key.strip()
        raw = raw.strip()
        if not key:
            raise ValueError(f"line {index + 1} has an empty key")
        if key in meta:
            raise ValueError(f"duplicate key {key!r}")

        if raw in {"|", "|-", ">", ">-"}:
            style = raw[0]
            block: list[str] = []
            index += 1
            while index < end:
                candidate = lines[index]
                if candidate.strip() and not candidate.startswith((" ", "\t")):
                    break
                block.append(candidate)
                index += 1
            indents = [len(item) - len(item.lstrip(" ")) for item in block if item.strip()]
            indent = min(indents) if indents else 0
            stripped = [item[indent:] if item.strip() else "" for item in block]
            while stripped and not stripped[-1]:
                stripped.pop()
            if style == "|":
                meta[key] = "\n".join(stripped)
            else:
                paragraphs: list[str] = []
                current: list[str] = []
                for item in stripped:
                    if not item:
                        if current:
                            paragraphs.append(" ".join(current))
                            current = []
                        paragraphs.append("")
                    else:
                        current.append(item.strip())
                if current:
                    paragraphs.append(" ".join(current))
                meta[key] = "\n".join(paragraphs).strip()
            continue

        if raw == "" and key == "metadata":
            nested: dict[str, str] = {}
            index += 1
            while index < end:
                candidate = lines[index]
                if not candidate.strip():
                    index += 1
                    continue
                if not candidate.startswith((" ", "\t")):
                    break
                if ":" not in candidate:
                    raise ValueError(f"line {index + 1} is not a metadata key: value pair")
                nested_key, nested_value = candidate.strip().split(":", 1)
                nested[nested_key.strip()] = _unquote(nested_value)
                index += 1
            meta[key] = nested
            continue

        if raw == "":
            meta[key] = ""
            index += 1
            continue

        meta[key] = _unquote(raw)
        index += 1

    body = "\n".join(lines[end + 1 :])
    return meta, body.lstrip("\n")


def load_catalog(root: Path = ROOT) -> dict:
    path = Path(root) / CATALOG_FILENAME
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise CatalogError(f"{CATALOG_FILENAME} が見つからない: {path}") from exc
    except json.JSONDecodeError as exc:
        raise CatalogError(f"{CATALOG_FILENAME} が JSON として読めない: {exc}") from exc
    if not isinstance(data, dict):
        raise CatalogError(f"{CATALOG_FILENAME} のトップレベルはオブジェクトにする")
    return data


def dump_catalog(root: Path, data: dict) -> None:
    path = Path(root) / CATALOG_FILENAME
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def escape_table(value: str) -> str:
    return " ".join(value.split()).replace("|", "\\|")


def category_label(category: str) -> str:
    return CATEGORY_LABELS.get(category, category)


def status_label(status: str) -> str:
    return STATUS_LABELS.get(status, status)


def load_skill_records(root: Path = ROOT) -> list[dict]:
    """Return catalog entries enriched with parsed SKILL.md metadata."""
    catalog = load_catalog(root)
    entries = catalog.get("skills")
    if not isinstance(entries, list):
        raise CatalogError("catalog.json の skills は配列にする")

    records = []
    for entry in sorted(entries, key=lambda item: str(item.get("name", ""))):
        name = entry.get("name")
        if not isinstance(name, str) or not name:
            raise CatalogError("catalog.json に name の無いスキルがある")
        path = Path(root) / entry.get("path", f"{SKILLS_DIRNAME}/{name}")
        skill_file = path / "SKILL.md"
        if not skill_file.is_file():
            raise CatalogError(f"{name}: {skill_file.relative_to(root)} が無い")
        meta, body = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
        if meta.get("name") != name:
            raise CatalogError(f"{name}: SKILL.md の name が {meta.get('name')!r} と一致しない")
        records.append(
            {
                "entry": entry,
                "path": path,
                "meta": meta,
                "body": body,
                "description": str(meta.get("description", "")),
            }
        )
    return records


def render_root_block(records: list[dict]) -> str:
    lines = [
        "<!-- skills:start -->",
        "<!-- このブロックは scripts/build_catalog.py が生成する。手で編集しない。 -->",
        f"公開中のスキルは {len(records)} 件です。タグ・ライセンス・レビュー日は [skills/README.md](skills/README.md) を参照してください。",
        "",
        "| Skill | カテゴリ | 概要 |",
        "| --- | --- | --- |",
    ]
    for record in records:
        entry = record["entry"]
        name = entry["name"]
        lines.append(
            "| [{name}]({path}/SKILL.md) | {category} | {summary} |".format(
                name=name,
                path=entry.get("path", f"{SKILLS_DIRNAME}/{name}"),
                category=escape_table(category_label(str(entry.get("category", "")))),
                summary=escape_table(str(entry.get("summary", record["description"]))),
            )
        )
    lines.append("<!-- skills:end -->")
    return "\n".join(lines)


def render_skills_readme(records: list[dict]) -> str:
    lines = [
        "# Agent Skills",
        "",
        "このリポジトリで公開している Agent Skills の一覧です。",
        "<!-- このファイルは scripts/build_catalog.py が生成する。手で編集しない。 -->",
        "",
        "スキルは [Agent Skills](https://agentskills.io/specification) の `skills/<name>/SKILL.md` 構成に従います。",
        "",
        "## Skill 一覧",
        "",
        "| Skill | カテゴリ | 状態 | 概要 |",
        "| --- | --- | --- | --- |",
    ]
    for record in records:
        entry = record["entry"]
        name = entry["name"]
        rel_path = f"{name}/SKILL.md"
        lines.append(
            "| [{name}]({rel_path}) | {category} | {status} | {summary} |".format(
                name=name,
                rel_path=rel_path,
                category=escape_table(category_label(str(entry.get("category", "")))),
                status=escape_table(status_label(str(entry.get("status", "")))),
                summary=escape_table(str(entry.get("summary", record["description"]))),
            )
        )

    lines.extend(["", "## 各スキル", ""])
    for record in records:
        entry = record["entry"]
        name = entry["name"]
        tags = entry.get("tags", [])
        tag_text = ", ".join(f"`{tag}`" for tag in tags) if isinstance(tags, list) else str(tags)
        provenance = str(entry.get("provenance", "original"))
        source_url = entry.get("source_url")
        if provenance == "adapted" and source_url:
            provenance_text = f"adapted（[上流]({source_url}) を改変）"
        elif provenance == "adapted":
            provenance_text = "adapted"
        else:
            provenance_text = provenance
        lines.extend(
            [
                f"### [{name}]({name}/SKILL.md)",
                "",
                str(entry.get("summary", record["description"])),
                "",
                f"- カテゴリ: {category_label(str(entry.get('category', '')))}",
                f"- タグ: {tag_text}",
                f"- 状態: {status_label(str(entry.get('status', '')))}",
                f"- ライセンス: {entry.get('license', record['meta'].get('license', ''))}",
                f"- 出典: {provenance_text}",
                f"- 最終レビュー: {entry.get('last_reviewed', '')}",
                f"- 次回レビュー期限: {entry.get('review_by', '')}",
                f"- インストール: `npx skills add sumi-mtk/sumi-mtk --skill {name}`",
            ]
        )
        notes = entry.get("notes")
        if notes:
            lines.append(f"- 注記: {notes}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_all(root: Path = ROOT) -> dict[str, str]:
    records = load_skill_records(root)
    root_readme = (Path(root) / "README.md").read_text(encoding="utf-8")
    start = "<!-- skills:start -->"
    end = "<!-- skills:end -->"
    if root_readme.count(start) != 1 or root_readme.count(end) != 1:
        raise CatalogError("README.md に skills 生成マーカーが1組必要")
    before, rest = root_readme.split(start, 1)
    _, after = rest.split(end, 1)
    rendered_root = before + render_root_block(records) + after
    return {
        "README.md": rendered_root,
        f"{SKILLS_DIRNAME}/README.md": render_skills_readme(records),
    }
