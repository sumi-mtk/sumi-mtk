# Layout Guidelines

Positioning and layout rules for cloud architecture diagrams.

## Grid System

### Base Units
```
Icon size:        78 x 78 px
Horizontal gap:   100 px
Vertical gap:     120 px
Group padding:    40 px
Label offset:     20 px (right of icon)
```

### Text Label Positioning (IMPORTANT)

アイコンに `verticalLabelPosition=bottom` を設定すると、アイコン名がアイコンの下に表示される。
追加の説明テキストを配置する場合、**アイコン名との重なりを避けるため**に十分なY座標オフセットが必要。

```
Icon bottom edge:     icon.y + 78 = 338 (if icon.y=260)
Icon name label:      ~338 to ~358 (約20px)
Additional text:      icon.y + 78 + 30 = 368 以降 (30px以上の間隔)
```

**計算式:**
```
additional_text.y = icon.y + icon.height + 25〜30
```

**例:**
```
Icon y=260, height=78:
  - Icon bottom: y=338
  - Icon name: 自動配置 (約y=338〜358)
  - Additional text: y=365以上 (y=260+78+27=365)

Icon y=460, height=78:
  - Icon bottom: y=538
  - Icon name: 自動配置 (約y=538〜558)
  - Additional text: y=570以上 (y=460+78+32=570)
```

### Calculated Spacing
```
Horizontal step:  180 px (78 + 100 + 2)
Vertical step:    200 px (78 + 120 + 2)
```

## Position Calculation

### Icon Placement
```python
def calculate_position(row: int, col: int, base_x: int = 100, base_y: int = 100) -> tuple:
    """Calculate icon position based on grid coordinates."""
    x = base_x + (col * 180)
    y = base_y + (row * 200)
    return x, y

# Example:
# Row 0, Col 0: (100, 100)
# Row 0, Col 1: (280, 100)
# Row 1, Col 0: (100, 300)
```

### Group Frame Sizing
```python
def calculate_group_size(rows: int, cols: int, padding: int = 40) -> tuple:
    """Calculate group frame dimensions."""
    width = (cols * 180) + (padding * 2) - 100  # subtract last gap
    height = (rows * 200) + (padding * 2) - 120  # subtract last gap
    return width, height

# Example: 2 cols, 2 rows
# Width:  (2 * 180) + 80 - 100 = 340 px
# Height: (2 * 200) + 80 - 120 = 360 px
```

## Layout Principles

### 1. Main Flow on Horizontal Line

Place primary data flow (request path) on a single horizontal row at y=300.

```
[Entry] → [Service A] → [Service B] → [Service C]
y=300      y=300         y=300         y=300
```

### 2. Auxiliary Services Above or Below

Services that connect TO a main service (monitoring, storage) go above or below.

```
              [Monitoring]           ← Auxiliary (y=100)
                   |
[User] → [Gateway] → [Compute] → [Database]   ← Main (y=300)
                   |
              [Storage]              ← Auxiliary (y=500)
```

### 3. External Entities Outside Cloud

Users, on-premises, external services go OUTSIDE the cloud boundary.

```
                    +---------------------------+
[Users]  ────────→  | Cloud                     |
(x=50)              | [Service A] → [Service B] |
                    +---------------------------+
                                                   ────→ [External API]
                                                         (x=800)
```

### 4. Labels to the Right

Place annotations to the RIGHT of icons, never below (to avoid collision).

```
WRONG:                          CORRECT:
[CloudFront]                    [CloudFront] ── "Cache: 1 year"
     |
"Cache: 1 year" ← Overlaps!     [S3] ── "Private bucket"
     |
[S3]
```

## Layer Order

Create layers in this order (bottom to top):

| Order | Layer Name | Contents |
|-------|------------|----------|
| 1 | Background | Cloud boundary frame, region labels |
| 2 | Groups | VPC, Subnet, AZ frames |
| 3 | Resources | Service icons |
| 4 | Connections | Edges between resources |
| 5 | Labels | Text annotations, notes |

### Implementation
```
1. create-layer("Background")
2. create-layer("Groups")
3. create-layer("Resources")
4. create-layer("Connections")
5. create-layer("Labels")
```

## Common Patterns

### 3-Tier Architecture
```
Row 0 (y=100):  [Users]
Row 1 (y=300):  [Load Balancer] → [Web Servers] → [App Servers]
Row 2 (y=500):                                    → [Database]
```

### Serverless API
```
Row 0 (y=100):  [Users]
Row 1 (y=300):  [API Gateway] → [Lambda] → [DynamoDB]
```

### Event-Driven
```
Row 0 (y=100):  [Producer]
Row 1 (y=300):  [EventBridge/Pub-Sub] → [Consumer A]
Row 2 (y=500):                        → [Consumer B]
```

### Microservices
```
                    [Service A]
                   ↗           ↘
[Load Balancer] →              → [Database]
                   ↘           ↗
                    [Service B]
```

## Spacing Reference

### Small Diagram (3-5 services)
```
Canvas: 800 x 600 px
Cloud frame: 700 x 400 px
Base position: (100, 100)
```

### Medium Diagram (6-10 services)
```
Canvas: 1200 x 800 px
Cloud frame: 1000 x 600 px
Base position: (100, 100)
```

### Large Diagram (10+ services)
```
Canvas: 1600 x 1000 px
Cloud frame: 1400 x 800 px
Base position: (100, 100)
Consider multiple regions/VPCs
```

## Edge Routing

### Orthogonal (Default)
```
edgeStyle=orthogonalEdgeStyle;rounded=0;
```
Best for grid-aligned diagrams.

### Entity Relation
```
edgeStyle=entityRelationEdgeStyle;
```
Best for database diagrams.

### Straight
```
edgeStyle=none;
```
Best for simple point-to-point connections.

## Exit Points

### Standard Exit Points (for edges)
```
exitX=1;exitY=0.5    ← Right side, middle
entryX=0;entryY=0.5  ← Left side, middle
```

### Vertical Connections
```
exitX=0.5;exitY=1    ← Bottom, center
entryX=0.5;entryY=0  ← Top, center
```

## Alignment Tips

1. **Align icons by center** - Not by edge
2. **Consistent spacing** - Use grid system
3. **Group related services** - Use frames
4. **Minimize edge crossings** - Rearrange if needed
5. **Use straight lines** - When possible

## Regional Services Layout (VPC外サービスの配置)

### Anti-Pattern: 水平一列 / 全サービス上方配置

全サービスを同一方向に並べると矢印が集中し交差が増える。VPCとの関係性も不明瞭。

### Recommended: VPC上下分割パターン

VPCとの関係性でサービスを上下に配置し、矢印の方向を分散させる:

```
VPC上方: デプロイ時・非同期アクセス系
  [ECR]  [S3]  [Bedrock]

┌────── VPC ──────┐
│  [ALB] → [ECS]  │
│         → [DB]   │
└─────────────────┘

VPC下方: ランタイム運用系
  [Secrets Mgr]  [CloudWatch] → [SNS]  [Cloud Map]
```

#### 配置基準

| 位置 | 基準 | サービス例 |
|------|------|-----------|
| VPC上方 | デプロイ時アクセス、低頻度 | ECR, CodeDeploy |
| VPC上方 | ストレージ（非同期） | S3 |
| VPC上方 | 外部API呼出し | Bedrock, SageMaker |
| VPC下方 | ログ・メトリクス出力 | CloudWatch, X-Ray |
| VPC下方 | 通知・アラート | SNS, EventBridge |
| VPC下方 | シークレット取得 | Secrets Manager, KMS |
| VPC下方 | サービス検出 | Cloud Map, Route 53 |

#### 利点

- 矢印が上下に分散し交差が半減
- VPCグループの上下に余白が生まれ、矢印がグループ枠と重なりにくい
- 運用系サービスが下方にまとまり、データパスと管理パスが視覚的に分離

#### 配置のコツ

1. **関連サービスを隣接**: CW→SNS（アラート関係）は横並びに
2. **VPC内の接続先に近い位置**: ECSから頻繁にアクセスするサービスはECSの真上/真下に配置
3. **X座標をVPC内要素と揃える**: 補助矢印が垂直に近くなり交差が減少
4. **上下の余白**: VPC枠から補助サービスまで最低80px確保（ラベル表示領域）

## Icon Size (アイコンサイズ)

全てのResource Iconは **78x78px** に統一する。サイズの差による視覚的階層は使用しない。
サービスの重要度は矢印のスタイル（太さ・色・実線/破線）で表現する。

| 対象 | サイズ |
|------|--------|
| Resource Icon (全サービス) | 78 x 78 px |
| Generic Icon (Users等) | 78 x 78 px |

## SVG Export for GitHub (SVGエクスポート時の注意)

draw.ioからSVGエクスポート後、GitHub README埋め込み時にdark modeで表示崩れが発生する。
必ず以下のpost-processing を行う。

### 問題

draw.ioのSVGエクスポートはデフォルトで以下のstyleを生成する:

```
style="background: transparent; background-color: #ffffff; color-scheme: light dark;"
```

- `background: transparent` がショートハンド属性として `background-color` を上書き → 背景が透明になる
- `color-scheme: light dark` → GitHub dark modeでsubnetの薄い背景色が黒背景上で不可視に
- AWSアイコンの `strokeColor=#ffffff` (白線) が透過背景で見えなくなる

### 修正コマンド

SVGエクスポート後に必ず実行:

```bash
# 1. SVGエクスポート (--embed-diagram で編集可能なまま保持)
drawio -x -f svg --embed-diagram input.drawio -o output.drawio.svg

# 2. 背景とカラースキーム修正
sed -i '' 's/style="background: transparent; background-color: #ffffff; color-scheme: light dark;"/style="background-color: #ffffff; color-scheme: light;"/' output.drawio.svg
```

### ポイント

- `background: transparent;` を削除 (background-colorの上書きを防止)
- `color-scheme: light dark;` → `color-scheme: light;` (dark mode適用を防止)
- GitHub READMEでの埋め込み: `![Alt](docs/architecture.drawio.svg)`
