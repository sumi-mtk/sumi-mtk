---
name: cloud-diagram
description: |
  Create cloud architecture diagrams and general diagrams using draw.io.
  Supports AWS/Azure/GCP architecture diagrams with official icons, and general diagrams (flowcharts, sequence, ER, state diagrams).

  Triggers:
  - /cloud-diagram aws|azure|gcp <description>  - Cloud architecture diagram
  - /drawio create <type> <description>         - General diagram (flowchart, sequence, er, state)
  - /drawio validate <file>                     - Validate draw.io XML
  - /drawio convert <file>                      - Convert to PNG
  - Keywords: architecture diagram, 構成図, アーキテクチャ図, クラウド図, 図, フローチャート, シーケンス図, ER図, 状態遷移図, .drawio
license: MIT
---

# Cloud & General Diagram Skill

Create professional diagrams using draw.io format.

## Cloud Architecture Commands

### /cloud-diagram <provider> <description>

**Providers**: `aws`, `azure`, `gcp`

**Example**:
```
/cloud-diagram aws "Lambda + API Gateway + DynamoDB serverless API"
/cloud-diagram azure "App Service with SQL Database"
/cloud-diagram gcp "Cloud Run with Firestore"
```

### /cloud-diagram search <icon-name>

Search for icon style definition. Run `scripts/icon_lookup.py` for token-efficient lookup.

## General Diagram Commands

### /drawio create <type> <description>

Create a new diagram file.

**Types:**
- `flowchart` - フローチャート/処理フロー図
- `sequence` - シーケンス図
- `er` - ER図/エンティティ関係図
- `state` - 状態遷移図
- `mindmap` - マインドマップ
- `network` - ネットワーク図
- `generic` - 汎用図

**Example:**
```
/drawio create flowchart "ユーザー登録処理フロー"
/drawio create sequence "API認証シーケンス"
/drawio create er "注文管理システムのER図"
```

### /drawio validate <file>

Validate draw.io XML structure using `scripts/validate_drawio.py`.

### /drawio convert <file> [format]

Convert to image format using `scripts/convert_to_png.sh`.

**Formats:**
- `png` (default) - PNG画像（高解像度、2xスケール）
- `svg` - SVG画像（.drawio.svg形式、GitHubでの表示＆編集に最適）

**Example:**
```
/drawio convert diagram.drawio           # PNG出力
/drawio convert diagram.drawio svg       # SVG出力（.drawio.svg）
```

---

## Critical Rules (MUST FOLLOW)

### 1. Font Settings - EXPLICIT fontFamily Required

`defaultFontFamily` on mxGraphModel is NOT sufficient. Each text element needs explicit fontFamily.

**WRONG:**
```xml
<mxGraphModel defaultFontFamily="Noto Sans JP">
  <mxCell value="テキスト" style="rounded=0;whiteSpace=wrap;html=1;" />
</mxGraphModel>
```

**CORRECT:**
```xml
<mxGraphModel defaultFontFamily="Noto Sans JP">
  <mxCell value="テキスト" style="rounded=0;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;" />
</mxGraphModel>
```

See `references/font-settings.md` for details.

### 2. Arrow Drawing Order (XML Order = Render Order)

Arrows (edges) MUST appear FIRST in XML to render BEHIND other elements.

```xml
<root>
  <mxCell id="0" />
  <mxCell id="1" parent="0" />
  <!-- FIRST: Arrows (background) -->
  <mxCell id="arrow1" edge="1" ... />
  <!-- THEN: Shapes (foreground) -->
  <mxCell id="box1" vertex="1" ... />
</root>
```

See `references/arrow-positioning.md` for details.

### 3. Arrow Labels (Edge-bound) - MANDATORY

矢印に説明ラベルを付ける場合、**別のmxCellとしてparent属性でedgeに紐づける**。
これにより矢印移動時にラベルが自動的に追従する。

**正しい方法 (edgeLabelスタイル):**
```xml
<!-- Edge本体 -->
<mxCell id="edge_1" value="" edge="1" parent="1" source="shape_a" target="shape_b"
        style="edgeStyle=orthogonalEdgeStyle;...">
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

**間違った方法 (追従しない):**
```xml
<mxCell id="edge_1" value="" edge="1" ... />
<mxCell id="text_label" value="1. Request" parent="1" vertex="1" ... />  <!-- parent="1" = 追従しない！ -->
```

**ラベル位置調整 (mxGeometry):**
- `x`: -1（始点）〜 0（中央）〜 1（終点）
- `y`: 負=上、正=下

See `references/arrow-positioning.md` for details.

### 4. Arrow-Label Spacing

Maintain at least **20px** between arrows and text labels.

### 5. Additional Text Label Offset

アイコンに `verticalLabelPosition=bottom` がある場合、追加テキストは **icon.y + 105px 以上** に配置。

```
Icon (y=260, h=78) → Icon name auto-placed at y≈338-358
Additional text → y=365+ (icon.y + 105)
```

See `references/layout-guidelines.md` for details.

### 6. Japanese Text Sizing

- Recommended font size: **18px** (1.5x default)
- Width calculation: **~35px per character** at fontSize=18

See `references/text-sizing.md` for details.

### 7. NEVER invent resources (Cloud diagrams)

Only diagram what is explicitly mentioned.

### 8. Users OUTSIDE the cloud

Users are NOT cloud resources. Place them outside the cloud boundary.

### 9. NEVER use HTML in text

draw.io does NOT render HTML. Use plain text only.

| Wrong | Correct |
|-------|---------|
| `value="S3<br>Bucket"` | `value="S3 Bucket"` |

### 10. Labels to the RIGHT, not below

Place annotations to the RIGHT of icons/shapes.

### 11. White Background for Dark Mode

**ALWAYS set `background="#ffffff"`** in mxGraphModel for GitHub dark mode compatibility.

```xml
<mxGraphModel dx="1200" dy="800" background="#ffffff" ...>
```

### 12. AWS Cloud Group (MANDATORY)

AWS構成図では**必ず**以下の階層でGroupを使用:

```
AWS Cloud (最外層、最背面)
└── Region (ap-northeast-1 等)
    └── VPC
        └── Availability Zone
            └── Subnet (Public/Private)
                └── Security Group
```

See `references/grouping-rules.md` for group styles.

### 13. Group Z-Order (XML Order)

XMLでの記述順序（上から下 = 背面から前面）:

```
1. Edges (矢印) - 最背面
2. AWS Cloud Group
3. Region Group
4. VPC Group
5. AZ/Subnet Group
6. Security Group
7. リソースアイコン
8. ラベル - 最前面
```

---

## Cloud Architecture Workflow

1. **Extract resources** from description
2. **Plan layout** (main flow horizontal, auxiliary services above/below)
3. **Create layers** (Background, Groups, Resources, Connections, Labels)
4. **Draw group frames** (Cloud boundary, VPC, Subnet, AZ)
5. **Place resource icons** using `add-cell-of-shape`
6. **Add connections** using `add-edge`
7. **Add labels** to the right of icons
8. **Save and open**: write the XML to a `.drawio` file and open it in the draw.io desktop app. Use the claude.ai draw.io connector to display it only when that connector is available (the local `drawio` MCP server was removed on 2026-12-09)

## General Diagram Workflow

1. **Identify elements** from description
2. **Choose diagram type** (flowchart, sequence, etc.)
3. **Plan layout** using grid system
4. **Write XML** with proper structure
5. **Add edges FIRST** (for proper z-order)
6. **Add shapes** with explicit fontFamily
7. **Validate** using `scripts/validate_drawio.py`
8. **Convert to PNG** for verification
9. **Save and open**: write the XML to a `.drawio` file and open it in the draw.io desktop app (see below)

---

## Reference Files

### Cloud Architecture
- `references/aws-icons.md` - AWS icon styles and resIcon values
- `references/azure-icons.md` - Azure icon styles
- `references/gcp-icons.md` - GCP icon styles
- `references/layout-guidelines.md` - Grid system and positioning
- `references/grouping-rules.md` - VPC/Subnet/AZ grouping
- `references/color-schemes.md` - Category color palettes

### General Diagrams
- `references/xml-structure.md` - XML基本構造とテンプレート
- `references/font-settings.md` - フォント設定の詳細ルール
- `references/arrow-positioning.md` - 矢印配置テクニック
- `references/text-sizing.md` - テキストサイズ計算方法
- `references/png-conversion.md` - PNG変換手順

---

## draw.io での表示

生成した XML は `.drawio` ファイルに保存し、draw.io のデスクトップ版で開く。claude.ai の draw.io コネクタ（`mcp__claude_ai_draw_io__*`）が使えるときは、それで表示してもよい。手元の `drawio` MCP サーバー（`open_drawio_xml` などの表示ツール）は、使用頻度が低いため 2026-12-09 に外した。

---

## XML Basic Structure (General Diagrams)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="Claude Code" version="24.x">
  <diagram name="Page-1" id="unique-id">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10"
                  defaultFontFamily="Noto Sans JP" pageWidth="827" pageHeight="1169">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />

        <!-- Edges FIRST (background) -->
        <mxCell id="edge_1" edge="1" parent="1" source="shape_1" target="shape_2"
                style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Shapes AFTER (foreground) -->
        <mxCell id="shape_1" value="処理A" vertex="1" parent="1"
                style="rounded=0;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;">
          <mxGeometry x="100" y="100" width="120" height="60" as="geometry" />
        </mxCell>

      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

---

## Common Styles

### Rectangle (Basic Shape)
```
rounded=0;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;
```

### Rounded Rectangle
```
rounded=1;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;arcSize=20;
```

### Diamond (Decision)
```
rhombus;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;
```

### Ellipse (Start/End)
```
ellipse;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;
```

### Arrow Style
```
edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;
```

---

## Grid System

- **Icon size**: 78x78 px (cloud icons)
- **Shape size**: 120x60 px (general shapes)
- **Horizontal spacing**: 180 px
- **Vertical spacing**: 200 px
- **Group padding**: 40 px

### Position Calculation
```
x = base_x + (col * 180)
y = base_y + (row * 200)
```

---

## Layer Order

1. **Background** - Cloud boundary frame / diagram border
2. **Groups** - VPC, Subnet, AZ frames / grouping boxes
3. **Resources** - Service icons / shapes
4. **Connections** - Edges between resources
5. **Labels** - Text annotations

---

## Quick Reference: Common AWS Icons

| Service | resIcon | Category |
|---------|---------|----------|
| EC2 | `mxgraph.aws4.ec2` | Compute |
| Lambda | `mxgraph.aws4.lambda_function` | Compute |
| S3 | `mxgraph.aws4.s3` | Storage |
| RDS | `mxgraph.aws4.rds` | Database |
| DynamoDB | `mxgraph.aws4.dynamodb` | Database |
| VPC | `mxgraph.aws4.vpc` | Networking |
| ALB | `mxgraph.aws4.elastic_load_balancing` | Networking |
| API Gateway | `mxgraph.aws4.api_gateway` | Networking |
| CloudFront | `mxgraph.aws4.cloudfront` | Networking |
| Bedrock | `mxgraph.aws4.bedrock` | AI/ML |

See `references/aws-icons.md` for complete list.

---

## Scripts

- `scripts/icon_lookup.py` - Search cloud provider icons
- `scripts/validate_drawio.py` - Validate XML structure
- `scripts/convert_to_png.sh` - Convert to PNG
