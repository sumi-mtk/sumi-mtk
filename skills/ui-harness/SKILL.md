---
name: ui-harness
description: UI/フロントエンドを作る・直す・レビューするときの工程を定義する。task分析→情報設計→visual hierarchy→実装→実レンダリングの検証→批評→修正、の順序と完了条件を強制し、AI生成UI特有の破綻(文字過多・のっぺり・動線不明・小さすぎる文字・崩れ・意味のないアニメーション)を出荷前に潰す。Use when creating or changing any UI, component, page, layout, styling, or when the user complains the UI looks generic, cluttered, broken on mobile, or hard to navigate.
license: MIT
---

# UI harness

UI の品質はソースコードを読んでも判定できない。**描画結果を見るまで完了ではない。**

呼び出し方: Claude Code は `/ui-harness`、Codex は `$ui-harness`。暗黙発火でも同じ手順を適用する。

## 適用条件

次のいずれかに当てはまる作業でこの工程に従う:

- 画面・コンポーネント・レイアウト・スタイルの新規作成または変更
- UI の見た目・使いやすさに関する指摘への対応
- フロントエンドの PR レビュー

CSS 1行の色変更のような自明な変更は、Step 5 の機械判定だけ行い、Step 6 の批評と
完了条件の 2 / 3 を省略してよい。省略したことを報告に書く。

## 基準の所在

品質基準の正本は **repo root の `DESIGN.md`**。数値(文字サイズ下限・motion duration・viewport)も anti-patterns もそこにある。
このスキルは基準を複製しない。矛盾したら DESIGN.md が勝つ。

DESIGN.md が無い repo では、`templates/DESIGN.md` を雛形に作ることをユーザーに提案する。
勝手に作らない。作る場合は必ずそのプロダクトの用途・利用者・利用時間を聞いてから埋める。

**DESIGN.md が無い間は Step 5 の `ui-check.mjs` は実行できない**(基準値の出所が無いため、
スクリプトは exit 2 で止まる)。その場合は「機械判定 未実施 / DESIGN.md 無し」と報告し、
Step 6 の目視批評だけを行う。既定値を仮置きして動かさない。

## 工程

### Step 1. 基準を読む

`<repo-root>/DESIGN.md` を全文読む。無ければ「DESIGN.md 無し」と明示して進み、最後にその旨を報告する。

### Step 2. ユーザーのタスクを特定する

コンポーネントや CSS から始めない。先に言語化する:

- この画面で利用者は何を達成しようとしているか
- 1回の訪問で何回その操作をするか(1回きりか、1日中か)
- 失敗したときのコストは何か

### Step 3. 情報設計を決める

各画面が答えるべき問いを順に並べる:

1. いま何が起きているか
2. 異常はあるか
3. 何をすべきか
4. 詳細はどこを見ればよいか

視覚的階層・ラベル・アイコン・段階的開示で伝えられることは、文章で書かない。
1つのタスク文脈につき primary action は原則1つ。

### Step 4. 実装する

- 既存のコンポーネント・デザイントークンを先に探す。新しい primitive を作る前に repo 内を検索する
- 実装中の MUST/NEVER は `baseline-ui` スキルに従う
- 視覚的な方向性で迷ったら `frontend-design` スキルを参照する(登録されていれば)
- motion は `references/motion-patterns.md` を先に読む(どのパターンをどこから引くか、と実例の場所)

### Step 5. 実際に描画して検証する

**ソースコードだけを見て品質を判断しない。** dev server を起動し、ブラウザで開く。

機械判定(横スクロール・文字サイズ下限)は先にスクリプトで潰す:

```bash
# DESIGN.md の frontmatter から基準値を読んで4viewportを検査する。
# --design を省略すると CWD の DESIGN.md を探すので、repo root 以外から実行するときは明示する。
node <スキル配置ディレクトリ>/scripts/ui-check.mjs \
  --url http://localhost:5173/ \
  --design "$(git rev-parse --show-toplevel)/DESIGN.md"
```

Codex のサンドボックス下では Chromium の起動が拒否される。実行許可を求めること。

exit 0 = 違反なし。exit 1 = 違反あり(JSON レポートと各 viewport のスクリーンショットが出力される)。exit 2 = 設定不備。

違反が出たら **文字を小さくして解決しない**。語数を減らす・要素を減らす・折り返す・段階的開示にする。

### Step 6. 描画結果を批評する

スクリーンショットを実際に見る。`design-review` スキルの7フェーズで、少なくとも次を評価する:

- 動線: primary action が3秒で見つかるか
- 情報密度: カードの入れ子・余白の不統一・意味のない区切り線
- 文章量: 視覚的階層で代替できる説明文が残っていないか
- 独自性: DESIGN.md の anti-patterns に列挙された「AI生成UIの典型」に寄っていないか
- motion: 状態変化を説明していない装飾アニメーションが無いか
- アクセシビリティ: `fixing-accessibility` スキル

実装した本人の自己評価は甘くなる。可能なら別セッション・別エージェントに批評させる。

### Step 7. 修正して Step 5 に戻る

視覚的・UX 上の問題を直してから完了とする。

## 完了条件

次をすべて満たすまで「完成」と報告しない:

1. `ui-check.mjs` が exit 0、または残った違反を理由付きで明示している
   (DESIGN.md 不在で実行できなかった場合はその旨)
2. 4つの viewport のスクリーンショットを実際に見た
3. Step 6 の各観点について、問題なし/対応済み/未対応(理由) のいずれかを言えている

自明な変更(適用条件を参照)では 2 と 3 を省略してよい。省略したことを報告に書く。

検証できなかった項目は **未検証と明記する**。「たぶん大丈夫」と書かない。
dev server が起動できない等で描画検証ができなかった場合は、その事実を最初に報告する。

## モックを作るとき

実装前に画面を並べて合意を取りたいときは、使えるデザインキャンバス系のツール（Claude Design など）でモックを作ってもよい。その場合も配色・時間・テーマは対象プロダクトの実物から取り、記憶で書かない。

案は2つ以上出し、**各案の長所と短所を必ず両方書く**。長所しか書かれていない案の集まりは選択肢ではない。

## 参照

- `references/motion-patterns.md` — motion の引き場所と押さえる原則
- `templates/DESIGN.md` — repo に置く DESIGN.md の雛形
