# motion パターンの引き場所

**CSS の catalog はここに書かない。** motion の実装パターンは別で配布される `transitions-dev` スキルにまとまっている。使える環境ではそちらから引く。

## 時間は DESIGN.md が正本

`transitions-dev` は独自の duration スケール（`--duration-slow: 400ms`、`--duration-very-slow: 500ms` など）を持つ。**DESIGN.md の Motion 表と食い違ったら DESIGN.md が勝つ。** `transitions-dev` は「どう作るか」を見るために使い、時間はプロダクト側に合わせる。

## よく要るものの引き先

| やりたいこと | 探すパターン |
| --- | --- |
| skeleton から実データへ | skeleton reveal |
| 進行中のテキストを光らせる | shimmer text |
| agent の思考状態 | thinking states |
| 回答を流す | streaming text |
| 推論ログを流す | reasoning stream |
| 折りたたみ | accordion |
| 選択状態 | sliding tabs |
| トースト・バナー | toast / banner stacking |

## 押さえる原則

**skeleton は寸法を実データと一致させる**。カードの padding や行の高さを読み込み前後で揃える。ずれるとデータ到着の瞬間に画面が跳ね、利用者が読み始めた位置を見失う。骨組みの「形」を似せることより、この一致のほうが効く。

**shimmer は文字を動かさない**。`background-clip: text` に 200% 幅のグラデーションを流し、`background-position` だけを動かす。文字自体に `transform` をかけると読めなくなる。

**ドットは幅を固定する**。`".".repeat(n)` を `width: 1.5em; text-align: left` の span に入れる。固定しないと 1 文字増えるたびに隣が動く。

**実行中と完了はアイコンを差し替える**。スピナーを消してチェックを出す。同じ要素の色だけ変えると、終わったことに気づかれない。

**選択は `scaleY` で表す**。バーの `width` や `height` を動かすとレイアウトが再計算される。`transform: scaleY()` なら合成のみで済む。

**JS でタイミングを持つときは reduced-motion で待ち時間もゼロにする**。CSS のトランジションだけ止めて JS の `setTimeout` を残すと、動かないのに待たされる画面になる。

## 禁止

- レイアウトプロパティ(`width` / `height` / `top` / `left` / `margin` / `padding`)のアニメーション
- セクションごとの fade-up / slide-up の繰り返し
- 全要素の hover アニメーション
- `prefers-reduced-motion` 未対応
