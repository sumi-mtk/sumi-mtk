# スキルを継続的に改善する回し方

このホームリポジトリは、公開できるスキルを置く場所であると同時に、定期的に見直して育てるための仕組みを持つ。手順は短く保ち、迷ったら `python3 scripts/validate.py` が通る状態を正とする。

## 1. 追加・更新する

新しいスキルは雛形から作る。

```sh
python3 scripts/new_skill.py my-skill \
  --category writing \
  --summary "何をするスキルかを1文で"
```

`skills/my-skill/SKILL.md` と `catalog.json` の項目ができるので、次を編集する。

- `SKILL.md` の `description`: 何をするかと、いつ使うかを書く。三人称で、検索に効く語を入れる。
- `SKILL.md` の本文: エージェントが知らない手順・制約・落とし穴に絞る。500 行を超えそうなら `references/` に分ける。
- `catalog.json`: `category`・`tags`・`summary`・`last_reviewed`・`review_by` を更新する。

既存スキルを直したときも、`last_reviewed` を今日に、`review_by` を90日後に更新する。

## 2. 公開してよいか確認する

このリポジトリは公開される。次を含むスキルはここに置かず、非公開の環境に残す。

- 会社名・社内プロジェクト名・内部 URL・チャットのチャンネル名
- 手元のマシンの絶対パスや個人の設定ディレクトリのパス
- 認証情報、API キー、顧客情報、個人情報

第三者のスキルを元にするときは `catalog.json` に `provenance: adapted` と `source_url` を書き、`THIRD_PARTY_NOTICES.md` にライセンス本文と変更点を残す。`validate.py` は公開禁止の文字列の疑いを検出するが、最終判断は人間が行う。

## 3. 生成して検証する

```sh
python3 scripts/build_catalog.py      # README と skills/README.md を更新
python3 scripts/validate.py           # カタログ・frontmatter・リンク・生成物・公開チェック
python3 -m unittest discover -s tests -v
```

`validate.py` が確認すること:

- `catalog.json` と `skills/` のディレクトリ・`SKILL.md` が一致しているか
- frontmatter の `name` / `description` / `license` と本文の行数が仕様の範囲内か
- `SKILL.md` から参照している `scripts/`・`references/`・`templates/` が実在するか
- README やドキュメントのローカルリンクが切れていないか
- 生成物が最新か
- 公開禁止の文字列や認証情報らしい値が混ざっていないか
- GitHub Actions のアクションが commit SHA で固定されているか
- `review_by` が `last_reviewed` + 90日で、期限を過ぎたスキルがないか（`--strict-review` でエラー、通常は警告）

## 4. PR を出して merge する

1. `main` から短命の branch を切る。
2. 変更と生成物をコミットする（`Co-Authored-By:` は付けない）。
3. PR を出す。GitHub Actions の `Validate home` が `validate.py`・生成物チェック・単体テストを回す。
4. CI が通ったら merge する。

## 5. 90 日ごとに見直す

`catalog.json` の `review_by` が過ぎると、月次の `Monthly skill review` ワークフローが失敗して知らせる。見直しでは次を行う。

- スキルが今も使われているか、内容が現実と合っているかを確認する。
- `last_reviewed` を更新し、`review_by` を90日後に延ばす。
- 使われないスキルは `status` を `deprecated` にするか、ディレクトリごと削除して `catalog.json` から外す。
- 変更内容を `CHANGELOG.md` に1行で残す。
- GitHub Actions の更新 PR は Dependabot が作り、CI が通ったら merge する。

## 判断に迷ったときの原則

- 一覧は `catalog.json` と `skills/` から生成する。手書きの一覧を残さない。
- スキルの説明は短く具体的にする。一般的な知識や長い背景説明を増やさない。
- 公開できないものは無理にぼかして載せず、非公開側に置く。
- 仕組みで防げるもの（リンク切れ、形式、公開禁止語、期限切れ）は文書ではなく検証スクリプトに置く。
