# Repository guide

このリポジトリは、GitHub プロフィールと公開できる Agent Skills のホームです。

## Layout

| Path | 役割 |
| --- | --- |
| `README.md` | GitHub プロフィールに表示される入口。`skills:start` / `skills:end` の間は生成物 |
| `skills/<name>/SKILL.md` | 公開スキル本体。frontmatter は Agent Skills の仕様に従う |
| `skills/README.md` | スキル一覧（生成物） |
| `catalog.json` | 公開スキルの正本。カテゴリ・タグ・出典・レビュー日を持つ |
| `scripts/` | 雛形作成・生成・検証のスクリプト（Python 標準ライブラリのみ） |
| `tests/` | スクリプトの単体テスト |
| `docs/` | 改善の回し方と調査メモ |

## Commands

```sh
python3 scripts/validate.py           # カタログ・frontmatter・リンク・生成物・公開チェック
python3 scripts/validate.py --strict-review
python3 scripts/build_catalog.py      # 一覧を再生成（--check で差分確認）
python3 scripts/new_skill.py <name> --category writing --summary "..."
python3 -m unittest discover -s tests -v
```

## Rules

- 公開してよいスキルだけを置く。社内固有の名前・ローカルパス・認証情報・内部 URL を入れない。`validate.py` の公開チェックで止まったら、消すか公開対象から外す。
- `skills/<name>/SKILL.md` の `name` はディレクトリ名と一致させる。`description` には「何をするか」と「いつ使うか」を書く。本文は 500 行以内に収め、詳細は `references/` に分ける。
- スキルを追加・更新したら `catalog.json` の `last_reviewed` と `review_by` を更新し、`python3 scripts/build_catalog.py` で生成物を更新する。`review_by` は `last_reviewed` の90日後にする。
- GitHub Actions のアクションは commit SHA で固定する（`validate.py` が確認する）。更新は Dependabot の PR で行う。
- `skills/README.md` と `README.md` の生成ブロックは手で編集しない。
- 第三者のスキルを元にするときは `catalog.json` の `provenance` と `source_url` を埋め、`THIRD_PARTY_NOTICES.md` にライセンスと出典を書く。
- `main` に直接 push しない。branch を切って PR を出し、CI が通ってから merge する。
- コミットに `Co-Authored-By:` を付けない。
