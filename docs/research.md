# 調査メモ: ホームリポジトリとスキルの持ち方

調査日: 2026-12-16。公開されている仕様・公式ドキュメント・人気リポジトリ・記事を読み、このリポジトリの構成に反映した。外部ページの内容は変わることがあるため、採用理由と一緒に残す。

## 調べたこと

### Agent Skills の形式と書き方

- [Agent Skills Specification](https://agentskills.io/specification): `skills/<name>/SKILL.md` に YAML frontmatter（`name` / `description` / `license` など）を置く。補足は `references/`、スクリプトは `scripts/`、素材は `assets/` に分ける。`SKILL.md` は 500 行以内が目安で、必要になったときだけ詳細を読ませる段階的開示が推奨されている。
- [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices): スキルにはエージェントが知らない固有の手順・制約・落とし穴だけを書く。1スキルを関数のようにまとまった単位にし、説明しすぎない。
- [Claude Docs: Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): `description` は三人称で、何をするかと、いつ使うかの両方を書く。1,024 文字以内、XML タグを含めない。本文が長くなったら `references/` に移す。
- [GitHub Docs: Creating agent skills for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/create-skills): スキルの置き場所は `.github/skills` や `.agents/skills` など。ディレクトリ名は小文字とハイフンにする。
- [Anthropic: Equipping agents for the real world with Agent Skills](https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills): スキルは評価から始めて小さく作り、複雑になったらファイルを分ける。

### 人気のスキルリポジトリの持ち方

- [vercel-labs/skills](https://github.com/vercel-labs/skills): `npx skills add <owner>/<repo>` でリポジトリからスキルを入れられる。`skills/<name>/SKILL.md` の配置に対応し、`metadata.internal: true` で非公開扱いにできる。`skills/` の下は浅い階層を推奨。
- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills): `skills/` の下にスキルを置き、README に「Use when」付きの一覧を書く。変更ごとに discovery index を作る仕組みを持つ。
- [anthropics/skills](https://github.com/anthropics/skills): `skills/` と `template/` を分け、README から全体を案内する。第三者由来のものを区別する `THIRD_PARTY_NOTICES.md` を置く。
- [ibelick/skills](https://github.com/ibelick/skills): 個人の UI スキル集。`baseline-ui` の上流であり、MIT ライセンスで配布されている。
- [How to Organize AI Agent Skills](https://skillscout.sh/guides/how-to-organize-agent-skills): 個人・チーム・プロジェクト固有のスキルを分ける。所有情報やレビュー日などのメタデータを持ち、第三者のスキルはコードと同じようにライセンスと出所を確認して固定する。

### GitHub プロフィール（ホーム）README

- [About your profile - GitHub Docs](https://docs.github.com/en/account-and-profile/concepts/personal-profile): プロフィール README は自己紹介、取り組み、参加しているコミュニティなどを共有する場所。
- [What Should You Put in a GitHub Profile README? - GitSkins](https://www.gitskins.com/blog/what-to-put-in-github-profile-readme): 最初に何をする人かを1文で示す。プロジェクトは2〜4個に絞って1行で説明する。スキルは仕事のまとまりでグループ化する。画像やアニメーションは情報が増えるときだけ使い、大きなアニメーションは主要内容の下に置く。
- [How to write a GitHub profile README - resumefromgit.com](https://resumefromgit.com/blog/github-profile-readme-guide): 「10秒で何をする人か・何を作ったか・連絡先が分かるか」を基準にする。バッジやスキルの進捗バーなど、情報量の少ない装飾を避ける。
- [What Should You Put in a GitHub Profile README? - Sefism](https://www.sefism.com/checklists/github-profile-checklist/profile-readme/): プロフィールは四半期ごとなどに見直し、古い「現在学習中」やリンク切れを残さない。

## このリポジトリで採用したこと

| 判断 | 採用した形 | 根拠 |
| --- | --- | --- |
| スキルの置き場所 | `skills/<name>/SKILL.md` | Agent Skills 仕様と `npx skills add` の標準的な探索先に合わせる |
| 公開範囲 | 公開してよいスキルだけを置く。社内・業務固有は出さない | ホームリポジトリが公開設定のため。検証スクリプトで機械的に止める |
| メタデータ | `catalog.json` にカテゴリ・タグ・出典・レビュー日を集約 | 一覧の生成とレビュー期限の管理を1か所にまとめる |
| 一覧の生成 | `scripts/build_catalog.py` で README と `skills/README.md` を生成 | 手書きの一覧が実物とずれるのを防ぐ |
| 公開前チェック | `scripts/validate.py` を CI で実行 | frontmatter・リンク・生成物・公開禁止語・期限切れを機械で確認する |
| 継続的な見直し | `review_by` を90日後に設定し、月次ワークフローで期限切れを通知 | 使われないスキルを残し続けない |
| 第三者のスキル | `provenance` と `source_url` を記録し、`THIRD_PARTY_NOTICES.md` にライセンスを残す | MIT などの表示義務と出所の追跡 |
| エージェント向け案内 | ルートに `AGENTS.md` と `CLAUDE.md` を置く | このリポジトリを触るエージェントが同じ手順・制約を読めるようにする |
| プロフィール README | 短い自己紹介、注目プロジェクト3件、スキル一覧、回し方、最後に貢献グラフ | 訪問者が最初の画面で何をする人か分かり、装飾に埋もれないようにする |
