# Changelog

## 2026-12-16

- プロフィール README を、自己紹介・注目プロジェクト・スキル一覧・改善の回し方が分かる構成に整理した。
- 公開できる Agent Skills を `skills/` にまとめ、`catalog.json` を正本にした。
- `scripts/build_catalog.py` で README とスキル一覧を生成し、`scripts/validate.py` で frontmatter・リンク・生成物・公開禁止語・レビュー期限を検査するようにした。
- `scripts/new_skill.py` と `templates/SKILL.md.tmpl` で新しいスキルを追加しやすくし、`tests/` に単体テストを追加した。
- 調査メモと継続的改善の手順を `docs/` に追加した。
- `templates/SKILL.md.tmpl` が `npx skills add --list` にスキルとして検出されないよう改名し、`skills/<name>/SKILL.md` 以外の `SKILL.md` を検証で禁止した。
- 3D contrib ワークフローのアクションを commit SHA 固定に更新し、権限を明示して差分があるときだけ commit するようにした。
- 月次のレビュー期限チェック `Monthly skill review` を追加した。
- `.editorconfig` と `.gitattributes` を追加した。
- GitHub Actions のアクションを commit SHA で固定する検査と、レビュー期限が `last_reviewed` + 90日であることの検査を `validate.py` に追加した。
- 収録スキルの補助スクリプトが動くことを確かめる `tests/test_public_skills.py` を追加した。
- GitHub Actions の更新を月次で受け取る `.github/dependabot.yml` を追加した。
- リポジトリの description を "GitHub profile and public Agent Skills home" に、topics を `github-profile`・`agent-skills`・`ai-agents`・`skills` に更新した。
