# sumi-m / sumi-mtk

気象・海運ドメインのソフトウェアエンジニアです。サーバーサイドとインフラを土台に、生成 AI を日々の業務で使える形にするためのエージェントスキルを育てています。

## いま取り組んでいること

- 気象・海運サービスのサーバーサイド開発と運用
- 生成 AI エージェント向けスキルの整備と、継続的に見直す仕組みづくり
- 小さなツールや Web アプリを作って公開すること

## Agent Skills

このリポジトリは、公開できる自分の [Agent Skills](https://agentskills.io/specification) をまとめるホームです。スキルは `skills/<name>/SKILL.md` に置き、`npx skills` でインストールできます。業務・社内固有のスキルは非公開の環境で管理し、ここには置きません。

<!-- skills:start -->
<!-- このブロックは scripts/build_catalog.py が生成する。手で編集しない。 -->
公開中のスキルは 4 件です。タグ・ライセンス・レビュー日は [skills/README.md](skills/README.md) を参照してください。

| Skill | カテゴリ | 概要 |
| --- | --- | --- |
| [baseline-ui](skills/baseline-ui/SKILL.md) | UI・フロントエンド | Tailwind CSS の UI で守る MUST/NEVER 集。React/Vue の pack 付き |
| [cloud-diagram](skills/cloud-diagram/SKILL.md) | 図・構成図 | draw.io でクラウド構成図と一般的な図を生成・検証する |
| [ui-harness](skills/ui-harness/SKILL.md) | UI・フロントエンド | DESIGN.md を基準に、UI を実レンダリングで検証・批評する工程を強制する |
| [yomiyasu](skills/yomiyasu/SKILL.md) | 文章 | AI が書いた日本語の比喩・主述・文末を、意味を変えずに整える推敲スキル |
<!-- skills:end -->

インストール例:

```sh
npx skills add sumi-mtk/sumi-mtk --skill yomiyasu
```

一覧・タグ・ライセンス・レビュー日は [skills/README.md](skills/README.md) にあります。

## Projects

- [typing-frontier-web](https://github.com/sumi-mtk/typing-frontier-web) — ローマ字タイピング練習と街づくりを組み合わせたブラウザゲーム（Vite + React + TypeScript）
- [google-drive-monitoring](https://github.com/sumi-mtk/google-drive-monitoring) — Google Drive のファイル数を監視するスクリプト
- [get-iam-tool](./get-iam-tool) — IAM ユーザー一覧を取得して CSV に整形する小ツール（このリポジトリ内）

## このホームの回し方

- 追加・更新: `python3 scripts/new_skill.py <name>` で雛形を作り、`catalog.json` とスキルを編集する
- 検証: `python3 scripts/validate.py`（CI と月次のレビュー期限チェックで自動実行）
- 見直し: 90 日ごとに `last_reviewed` と `review_by` を更新し、使われないスキルは整理する

手順と背景は [docs/improvement-loop.md](docs/improvement-loop.md)、調査メモと採用理由は [docs/research.md](docs/research.md) を参照してください。

## Contribution graph

![GitHub contribution graph](./profile-3d-contrib/profile-green-animate.svg)

連絡は [GitHub のプロフィール](https://github.com/sumi-mtk) からどうぞ。
