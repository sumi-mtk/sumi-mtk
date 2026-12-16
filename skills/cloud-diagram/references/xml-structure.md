# draw.io XML Structure

draw.io XMLの基本構造とテンプレート。

## Complete Template

```xml
<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="Claude Code" modified="2024-01-01T00:00:00.000Z"
        agent="Claude Code" version="24.7.17">
  <diagram name="Page-1" id="diagram-unique-id">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10"
                  guides="1" tooltips="1" connect="1" arrows="1"
                  fold="1" page="1" pageScale="1"
                  pageWidth="827" pageHeight="1169"
                  defaultFontFamily="Noto Sans JP"
                  math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />

        <!-- Content elements go here -->

      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

## Element Types

### Vertex (Shape)

```xml
<mxCell id="unique-id" value="Label Text"
        style="rounded=0;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;"
        vertex="1" parent="1">
  <mxGeometry x="100" y="100" width="120" height="60" as="geometry" />
</mxCell>
```

**Required attributes:**
- `id` - Unique identifier
- `value` - Display text
- `style` - Visual style (MUST include fontFamily)
- `vertex="1"` - Marks as shape
- `parent="1"` - Parent cell reference

### Edge (Arrow/Connector)

```xml
<mxCell id="edge-id" value=""
        style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
        edge="1" parent="1" source="source-id" target="target-id">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
```

**Required attributes:**
- `id` - Unique identifier
- `edge="1"` - Marks as connector
- `source` - Source cell ID
- `target` - Target cell ID

### Text Only

```xml
<mxCell id="text-id" value="Standalone Text"
        style="text;html=1;fontFamily=Noto Sans JP;fontSize=18;align=center;"
        vertex="1" parent="1">
  <mxGeometry x="200" y="200" width="100" height="30" as="geometry" />
</mxCell>
```

## ID Naming Convention

| Element Type | Prefix | Example |
|--------------|--------|---------|
| Shape | shape_ | shape_start, shape_process1 |
| Edge | edge_ | edge_1, edge_flow1 |
| Text | text_ | text_note1 |
| Group | group_ | group_subprocess |

## Coordinate System

- Origin (0, 0) is top-left
- X increases rightward
- Y increases downward
- Units are pixels

```
(0,0) ────────────────────→ X
  │
  │    (100, 100)
  │         ┌─────────┐
  │         │  Shape  │
  │         └─────────┘
  │
  ↓
  Y
```

## mxGraphModel Attributes

| Attribute | Description | Default |
|-----------|-------------|---------|
| dx | Canvas offset X | 1200 |
| dy | Canvas offset Y | 800 |
| grid | Show grid | 1 |
| gridSize | Grid cell size | 10 |
| pageWidth | Page width (A4) | 827 |
| pageHeight | Page height (A4) | 1169 |
| defaultFontFamily | Default font | Noto Sans JP |

## Style Properties

### Common Properties

| Property | Description | Example |
|----------|-------------|---------|
| rounded | Rounded corners | 0 or 1 |
| whiteSpace | Text wrapping | wrap |
| html | Enable HTML | 1 |
| fontFamily | Font name | Noto Sans JP |
| fontSize | Font size | 18 |
| fontColor | Text color | #333333 |
| fillColor | Background | #ffffff |
| strokeColor | Border | #000000 |
| strokeWidth | Border width | 1 |

### Shape-Specific

| Property | Description | Example |
|----------|-------------|---------|
| arcSize | Corner radius (rounded=1) | 20 |
| rhombus | Diamond shape | (no value) |
| ellipse | Oval shape | (no value) |

### Edge-Specific

| Property | Description | Example |
|----------|-------------|---------|
| edgeStyle | Routing style | orthogonalEdgeStyle |
| orthogonalLoop | Loop handling | 1 |
| jettySize | Connection offset | auto |
| endArrow | Arrow head | classic |
| startArrow | Start arrow | none |
| dashed | Dashed line | 1 |

## Minimal Valid Document

```xml
<mxfile>
  <diagram name="Page-1" id="page1">
    <mxGraphModel defaultFontFamily="Noto Sans JP">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <mxCell id="shape_1" value="Hello" vertex="1" parent="1"
                style="rounded=0;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;">
          <mxGeometry x="100" y="100" width="120" height="60" as="geometry" />
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```
