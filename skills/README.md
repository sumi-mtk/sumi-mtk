# Agent Skills

このリポジトリで公開している Agent Skills の一覧です。
<!-- このファイルは scripts/build_catalog.py が生成する。手で編集しない。 -->

スキルは [Agent Skills](https://agentskills.io/specification) の `skills/<name>/SKILL.md` 構成に従います。

## Skill 一覧

| Skill | カテゴリ | 状態 | 概要 |
| --- | --- | --- | --- |
| [baseline-ui](baseline-ui/SKILL.md) | UI・フロントエンド | 安定 | Tailwind CSS の UI で守る MUST/NEVER 集。React/Vue の pack 付き |
| [cloud-diagram](cloud-diagram/SKILL.md) | 図・構成図 | 安定 | draw.io でクラウド構成図と一般的な図を生成・検証する |
| [ui-harness](ui-harness/SKILL.md) | UI・フロントエンド | 安定 | DESIGN.md を基準に、UI を実レンダリングで検証・批評する工程を強制する |
| [yomiyasu](yomiyasu/SKILL.md) | 文章 | 安定 | AI が書いた日本語の比喩・主述・文末を、意味を変えずに整える推敲スキル |

## 各スキル

### [baseline-ui](baseline-ui/SKILL.md)

Tailwind CSS の UI で守る MUST/NEVER 集。React/Vue の pack 付き

- カテゴリ: UI・フロントエンド
- タグ: `tailwind`, `accessibility`, `frontend`, `react`, `vue`
- 状態: 安定
- ライセンス: MIT
- 出典: adapted（[上流](https://github.com/ibelick/skills) を改変）
- 最終レビュー: 2026-12-16
- 次回レビュー期限: 2027-03-16
- インストール: `npx skills add sumi-mtk/sumi-mtk --skill baseline-ui`
- 注記: 上流の baseline-ui をベースに、React/Vue pack と DESIGN.md 優先の規則を追加した公開版

### [cloud-diagram](cloud-diagram/SKILL.md)

draw.io でクラウド構成図と一般的な図を生成・検証する

- カテゴリ: 図・構成図
- タグ: `drawio`, `architecture`, `aws`, `azure`, `gcp`
- 状態: 安定
- ライセンス: MIT
- 出典: original
- 最終レビュー: 2026-12-16
- 次回レビュー期限: 2027-03-16
- インストール: `npx skills add sumi-mtk/sumi-mtk --skill cloud-diagram`

### [ui-harness](ui-harness/SKILL.md)

DESIGN.md を基準に、UI を実レンダリングで検証・批評する工程を強制する

- カテゴリ: UI・フロントエンド
- タグ: `ui`, `frontend`, `design-review`, `verification`
- 状態: 安定
- ライセンス: MIT
- 出典: original
- 最終レビュー: 2026-12-16
- 次回レビュー期限: 2027-03-16
- インストール: `npx skills add sumi-mtk/sumi-mtk --skill ui-harness`
- 注記: 公開用に社内向けの参考資料とキャンバス雛形を除いた版

### [yomiyasu](yomiyasu/SKILL.md)

AI が書いた日本語の比喩・主述・文末を、意味を変えずに整える推敲スキル

- カテゴリ: 文章
- タグ: `japanese`, `proofreading`, `markdown`
- 状態: 安定
- ライセンス: MIT
- 出典: original
- 最終レビュー: 2026-12-16
- 次回レビュー期限: 2027-03-16
- インストール: `npx skills add sumi-mtk/sumi-mtk --skill yomiyasu`
