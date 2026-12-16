# Arrow Positioning in draw.io

矢印（Edge）の配置テクニック。

## Edge-bound Labels (矢印に紐づくラベル)

矢印に説明ラベルを付ける場合、**別のmxCellとしてparent属性でedgeに紐づける**。
これにより、矢印が移動してもラベルが自動的に追従する。

### 正しい方法 (edgeLabelスタイル)

```xml
<!-- Edge本体 -->
<mxCell id="edge_1" value="" edge="1" parent="1"
        style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
        source="shape_a" target="shape_b">
  <mxGeometry relative="1" as="geometry" />
</mxCell>

<!-- ラベル（parentでedgeに紐づけ → 追従する） -->
<mxCell id="edge_1_label" connectable="0" parent="edge_1" value="1. Request"
        style="edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;points=[];fontSize=10;fontColor=#666666;fontStyle=1;" vertex="1">
  <mxGeometry relative="1" x="0" y="-10" as="geometry">
    <mxPoint as="offset"/>
  </mxGeometry>
</mxCell>
```

**重要な属性:**
- `connectable="0"`: 接続ポイントを無効化
- `parent="edge_1"`: **edgeのIDを指定**（parent="1"ではない！）
- `style="edgeLabel;..."`: edgeLabelスタイルを使用
- `vertex="1"`: vertexとして定義

### 間違った方法 (追従しない)

```xml
<!-- 矢印 -->
<mxCell id="edge_1" value="" edge="1" parent="1" ... />

<!-- 別の要素としてラベル（parent="1" = 追従しない） -->
<mxCell id="text_flow1" value="1. Request" vertex="1" parent="1" style="text;..." >
  <mxGeometry x="140" y="240" width="60" height="20" as="geometry" />
</mxCell>
```

### ラベル位置の調整

edgeLabelの位置は `mxGeometry` の `x`, `y` 属性で調整:

```xml
<mxCell id="edge_1_label" connectable="0" parent="edge_1" value="Label"
        style="edgeLabel;..." vertex="1">
  <mxGeometry relative="1" x="-0.3" y="-10" as="geometry">
    <!-- x: -1（始点）〜 0（中央）〜 1（終点）-->
    <!-- y: 負=上、正=下 -->
    <mxPoint as="offset"/>
  </mxGeometry>
</mxCell>
```

---

## XML Order = Render Order (Z-Index)

draw.ioでは**XMLの記述順が描画順**になる。

- XMLで**先に記述**された要素は**下層**（背面）に描画
- XMLで**後に記述**された要素は**上層**（前面）に描画

## Correct Element Order

矢印を最背面に配置するため、**矢印を先に記述**する。

```xml
<root>
  <mxCell id="0" />
  <mxCell id="1" parent="0" />

  <!-- Layer 1: Arrows (FIRST = BOTTOM) -->
  <mxCell id="edge_1" edge="1" ... />
  <mxCell id="edge_2" edge="1" ... />

  <!-- Layer 2: Background shapes -->
  <mxCell id="shape_bg1" vertex="1" ... />

  <!-- Layer 3: Main shapes -->
  <mxCell id="shape_main1" vertex="1" ... />
  <mxCell id="shape_main2" vertex="1" ... />

  <!-- Layer 4: Labels/Text (LAST = TOP) -->
  <mxCell id="text_label1" vertex="1" ... />
</root>
```

## Arrow to Label Spacing

矢印とラベルは**最低20px**離す。

### Problem Case

```
Y=220: [Box A] ----"label"----> [Box B]
Y=210:               ^ ラベルが矢印と被る！
```

### Solution

ラベルを矢印から離れた位置に配置:

```xml
<!-- 矢印: Y=220 -->
<mxCell id="edge_1" edge="1" ...>
  <mxGeometry relative="1" as="geometry">
    <mxPoint x="280" y="220" as="sourcePoint"/>
    <mxPoint x="500" y="220" as="targetPoint"/>
  </mxGeometry>
</mxCell>

<!-- ラベル: Y=180 (40px上) -->
<mxCell id="text_label" value="処理" vertex="1" parent="1"
        style="text;html=1;fontFamily=Noto Sans JP;fontSize=14;">
  <mxGeometry x="350" y="180" width="60" height="20" as="geometry"/>
</mxCell>
```

## Arrow Connection Points

### Exit/Entry Points (0-1 scale)

```
exitX/entryX:
  0   = Left edge
  0.5 = Center
  1   = Right edge

exitY/entryY:
  0   = Top edge
  0.5 = Center
  1   = Bottom edge
```

### Visual Reference

```
          entryY=0
             ↓
        ┌─────────┐
entryX=0│         │entryX=1
   →    │  Shape  │    ←
        │         │
        └─────────┘
             ↑
          entryY=1
```

### Common Connection Patterns

```xml
<!-- Left to Right (Horizontal) -->
style="...exitX=1;exitY=0.5;entryX=0;entryY=0.5;"

<!-- Top to Bottom (Vertical) -->
style="...exitX=0.5;exitY=1;entryX=0.5;entryY=0;"

<!-- Diagonal (Lower-right) -->
style="...exitX=1;exitY=1;entryX=0;entryY=0;"
```

## Arrow Styles

### Orthogonal (90-degree turns) - Default

```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;
```

Best for: Grid-aligned diagrams, flowcharts

### Curved/Elbow

```
edgeStyle=elbowEdgeStyle;elbow=horizontal;
```

Best for: Organic layouts

### Straight

```
edgeStyle=none;
```

Best for: Simple point-to-point connections

### Entity Relation (ER diagrams)

```
edgeStyle=entityRelationEdgeStyle;
```

Best for: Database ER diagrams

## Arrow Heads

| Style | Value | Usage |
|-------|-------|-------|
| Standard | endArrow=classic; | Default arrow |
| Open | endArrow=open; | Lightweight |
| Block | endArrow=block; | Filled arrow |
| Diamond | endArrow=diamond; | Aggregation |
| Diamond (filled) | endArrow=diamondThin;endFill=1; | Composition |
| None | endArrow=none; | Line only |

### Start Arrow

同様に`startArrow`で始点側の矢印を指定:

```
startArrow=none;endArrow=classic;
```

## Explicit Coordinate Connection

テキスト要素への矢印接続では、exit/entry pointsが効かない場合がある。
座標を明示的に指定する:

```xml
<mxCell id="edge_1" edge="1" parent="1"
        style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;">
  <mxGeometry relative="1" as="geometry">
    <mxPoint x="190" y="300" as="sourcePoint"/>
    <mxPoint x="490" y="300" as="targetPoint"/>
  </mxGeometry>
</mxCell>
```

## Waypoints (Intermediate Points)

複雑な経路を指定する場合:

```xml
<mxCell id="edge_1" edge="1" parent="1">
  <mxGeometry relative="1" as="geometry">
    <Array as="points">
      <mxPoint x="300" y="200"/>
      <mxPoint x="300" y="400"/>
    </Array>
  </mxGeometry>
</mxCell>
```

## Complete Arrow Example

```xml
<mxCell id="edge_process" value=""
        style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;
               jettySize=auto;html=1;strokeColor=#333333;strokeWidth=2;
               exitX=1;exitY=0.5;entryX=0;entryY=0.5;
               endArrow=classic;endFill=1;"
        edge="1" parent="1" source="shape_1" target="shape_2">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
```

## Validation

`scripts/validate_drawio.py`で要素順序を確認:

```bash
python3 scripts/validate_drawio.py your-diagram.drawio
```

出力例:
```
⚠️  WARNINGS (1):
  • Some edges appear after vertices in XML. Edges should be listed first for proper z-order.
```

## Line Jump Settings

矢印が交差する場合、ジャンプスタイルで視認性を向上させる。

### Jump Style Options

| Style | 効果 | 推奨用途 |
|-------|------|---------|
| `arc` | 半円アーク | 一般的な構成図（推奨） |
| `gap` | 線の切れ目 | シンプルな図 |
| `sharp` | 尖った山型 | 強調したい交差 |
| `none` | ジャンプなし | デフォルト |

### XML Style属性

edgeのstyleに追加:
```
jumpStyle=arc;jumpSize=6;
```

- `jumpSize`: ジャンプの大きさ（px）。デフォルト6、複雑な図では8-10推奨。
- 全てのedgeに一括適用すること（一部のみだと不整合になる）。

### 適用例

**CORRECT (ジャンプあり):**
```xml
<mxCell style="edgeStyle=orthogonalEdgeStyle;rounded=1;jumpStyle=arc;jumpSize=6;html=1;strokeColor=#232F3E;strokeWidth=2;" edge="1" ... />
```

**WRONG (ジャンプなし - 交差が不明瞭):**
```xml
<mxCell style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#232F3E;strokeWidth=2;" edge="1" ... />
```

## Exit/Entry Point Best Practices

矢印がアイコンに被る問題を防ぐため、明示的にexit/entryを指定する。

### 基本ルール

**常に指定すべき4属性:**
```
exitX=N;exitY=N;exitDx=0;exitDy=0;entryX=N;entryY=N;entryDx=0;entryDy=0;
```

N は 0.0〜1.0 の範囲:
- X: 0=左端, 0.5=中央, 1=右端
- Y: 0=上端, 0.5=中央, 1=下端

### 推奨パターン

| 接続方向 | exit | entry |
|---------|------|-------|
| 水平（右→左） | exitX=1;exitY=0.5 | entryX=0;entryY=0.5 |
| 垂直（下→上） | exitX=0.5;exitY=1 | entryX=0.5;entryY=0 |
| 斜め回避（右下→左上） | exitX=1;exitY=0.75 | entryX=0;entryY=0.25 |
| 斜め回避（右上→左下） | exitX=1;exitY=0.25 | entryX=0;entryY=0.75 |

### 複数矢印の出発点分散

同一アイコンから複数矢印が出る場合、exitX/Yを分散させてかぶりを防ぐ:

```
右方向に3本出す場合:
- 上寄り:   exitX=1;exitY=0.25
- 中央:     exitX=1;exitY=0.5
- 下寄り:   exitX=1;exitY=0.75

上方向に5本出す場合:
- 左端:     exitX=0.1;exitY=0
- 左寄り:   exitX=0.25;exitY=0
- 中央:     exitX=0.5;exitY=0
- 右寄り:   exitX=0.75;exitY=0
- 右端:     exitX=0.9;exitY=0
```

## Border Overlap Prevention (矢印とボーダー線の重複回避)

exit/entry値が0や1の場合、矢印の始点/終点がアイコンやグループの枠線と完全に一致し、
矢印が視認しにくくなる。

### 問題パターン

1. **グループ枠との重複**: `exitY=0`でグループ上辺から出る矢印が、orthogonalEdgeStyleの水平セグメントとグループ上辺ボーダーに重なる
2. **コーナーポイント**: `entryX=1;entryY=0`や`exitX=0;exitY=0`のような角で矢印始終点が枠線交差点と一致
3. **隣接アイコン間**: 至近距離のアイコン間で矢印がアイコン枠に沿って走る

### 解決策

#### Waypoint追加（グループ枠からの脱出）

グループのexit/entryが境界値(0/1)の場合、waypointでボーダーから即座に離脱:

```xml
<mxCell id="edge_group_to_icon" edge="1" source="grp_xxx" target="icon_yyy"
        style="...exitX=0.5;exitY=0;...">
  <mxGeometry relative="1" as="geometry">
    <Array as="points">
      <mxPoint x="[exitX座標]" y="[グループ枠Y - 15]"/>
    </Array>
  </mxGeometry>
</mxCell>
```

15pxのオフセットで枠線と矢印を視覚的に分離する。

#### コーナー回避

entryX/Yが(0,0), (1,0), (0,1), (1,1)のコーナーポイントは避ける。
片方の値を0.15〜0.85にオフセットする:

```
NG: entryX=1;entryY=0   (右上コーナー)
OK: entryX=0.85;entryY=0 (上辺の右寄り)

NG: exitX=0;exitY=1     (左下コーナー)
OK: exitX=0.15;exitY=1  (下辺の左寄り)
```

#### 最小距離ルール

矢印の始点/終点からグループ枠・アイコン枠まで最低10pxの距離を確保する。
orthogonalEdgeStyleでは `jettySize=auto` により自動調整されるが、
グループ枠からの出発時はwaypointで明示的に制御する必要がある。

## Arrow Style Differentiation (矢印の重要度別スタイル)

矢印の重要度を視覚的に3段階で区別する:

### 3-Layer System

| Layer | strokeWidth | strokeColor | dashed | 用途 |
|-------|------------|-------------|--------|------|
| Primary (データパス) | 2 | #232F3E | 0 | ユーザーリクエストが通る主要経路 |
| Secondary (管理) | 1 | #AAAAAA | 1 | 補助接続 (Logs, Image Pull, Secrets) |
| Accent (特定機能) | 1.5 | カテゴリ色 | 0 | 特定機能の強調 (CW→SNS等) |

### Primary (メインデータパス)

```
strokeColor=#232F3E;strokeWidth=2;dashed=0;
```

対象: Users → ALB → Web → DB/Cache, Worker → DB/Cache, Web → ClickHouse

### Secondary (補助・管理接続)

```
strokeColor=#AAAAAA;strokeWidth=1;dashed=1;
```

対象: ECS → ECR (Image Pull), ECS → S3, ECS → CW (Logs), ECS → SM (Credentials)

### Accent (機能固有の強調)

```
strokeColor=#E7157B;strokeWidth=1.5;dashed=0;
```

対象: CW → SNS (Alarms) - カテゴリ色を使用して関係性を強調

## Bidirectional Exit Strategy (上下分散ルーティング)

グループから多数の補助矢印が出る場合、全てを同方向(exitY=0のみ等)にしない。
上下に分散してルーティングする:

### Pattern

VPC上方のサービスへ: `exitY=0` (グループ上辺から出発)
VPC下方のサービスへ: `exitY=1` (グループ下辺から出発)

### 利点

- 矢印がグループの上辺に集中しない
- 交差ポイントが分散
- グループ枠のボーダーとの重複が各辺で1-2本に抑えられる

### 同方向並列矢印のX座標分散

同方向に2本以上の矢印が出る場合、exitXを分散:

```
上方向2本: exitX=0.25;exitY=0 と exitX=0.75;exitY=0
下方向2本: exitX=0.25;exitY=1 と exitX=0.75;exitY=1
上方向3本: exitX=0.25, exitX=0.5, exitX=0.75 (等間隔)
```

### 密集エリアのWaypoint活用

同一アイコンに3本以上矢印が集中する場合、waypointで中間経路を明示:

```xml
<mxCell id="edge_xxx" edge="1" ...>
  <mxGeometry relative="1" as="geometry">
    <Array as="points">
      <mxPoint x="[中間X]" y="[中間Y1]"/>
      <mxPoint x="[中間X]" y="[中間Y2]"/>
    </Array>
  </mxGeometry>
</mxCell>
```

X座標をずらすことで並列矢印を視覚的に区別する。
