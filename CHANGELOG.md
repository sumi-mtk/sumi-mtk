# Changelog

## 2026-12-16

- プロフィール README を、自己紹介・注目プロジェクト・スキル一覧・改善の回し方が分かる構成に整理した。
- 公開できる Agent Skills を `skills/` にまとめ、`catalog.json` を正本にした。
- `scripts/build_catalog.py` で README とスキル一覧を生成し、`scripts/validate.py` で frontmatter・リンク・生成物・公開禁止語・レビュー期限を検査するようにした。
- `scripts/new_skill.py` と `templates/SKILL.md` で新しいスキルを追加しやすくし、`tests/` に単体テストを追加した。
- 調査メモと継続的改善の手順を `docs/` に追加した。
