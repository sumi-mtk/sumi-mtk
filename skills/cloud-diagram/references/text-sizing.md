# Text Sizing for draw.io

日本語テキストのサイズ計算方法。

## Japanese Text Width Calculation

日本語文字は英数字より幅が広い。

### Formula

```
fontSize=18の場合:
  幅 = 文字数 × 35px

fontSize=12の場合:
  幅 = 文字数 × 24px
```

### Examples

| Text | Characters | Width (18px) | Width (12px) |
|------|------------|--------------|--------------|
| 処理開始 | 4 | 140px | 96px |
| ユーザー認証 | 6 | 210px | 144px |
| データベース更新 | 8 | 280px | 192px |
| 注文処理システム | 8 | 280px | 192px |

## Recommended Font Sizes

| Use Case | Font Size | Line Height |
|----------|-----------|-------------|
| Title | 24px | 1.4 |
| Section Header | 20px | 1.3 |
| Shape Label | 18px | 1.3 |
| Edge Label | 14px | 1.2 |
| Note/Comment | 12px | 1.2 |

### Why 18px?

draw.ioのデフォルトは12px。
日本語では小さすぎてPDF/スライドで読みづらい。
**1.5倍の18pxを推奨**。

## Shape Sizing Based on Text

### Formula

```
width  = max(120, text_width + 40)   # 左右20pxパディング
height = max(60, line_count × 30 + 20)  # 上下10pxパディング
```

### Example Calculation

Text: "ユーザー認証処理" (8 characters)

```
text_width  = 8 × 35 = 280px
shape_width = max(120, 280 + 40) = 320px
shape_height = 60px (single line)
```

```xml
<mxCell id="shape_auth" value="ユーザー認証処理" vertex="1" parent="1"
        style="rounded=0;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;">
  <mxGeometry x="100" y="100" width="320" height="60" as="geometry" />
</mxCell>
```

## Multi-line Text

### Using Line Breaks

`html=1`スタイルで`<br>`を使用:

```xml
<mxCell value="1行目<br>2行目<br>3行目"
        style="...html=1;whiteSpace=wrap;..." />
```

### Height Calculation for Multi-line

```
height = (line_count × font_size × 1.5) + 20
```

Example: 3 lines at fontSize=18
```
height = (3 × 18 × 1.5) + 20 = 101px → 100px
```

## Text Alignment

### Horizontal Alignment

```
align=left;      # 左揃え
align=center;    # 中央揃え (default)
align=right;     # 右揃え
```

### Vertical Alignment

```
verticalAlign=top;     # 上揃え
verticalAlign=middle;  # 中央 (default)
verticalAlign=bottom;  # 下揃え
```

### Combined Example

```xml
<mxCell value="左上揃えテキスト" vertex="1" parent="1"
        style="...align=left;verticalAlign=top;..." />
```

## Overflow Handling

```
overflow=hidden;   # はみ出し非表示
overflow=visible;  # はみ出し表示
overflow=fill;     # 収まるようにスケール
whiteSpace=wrap;   # 自動折り返し有効
```

### Recommended Combination

```
whiteSpace=wrap;overflow=hidden;
```

## Quick Reference Table

| Content Type | Width | Height | Font Size |
|--------------|-------|--------|-----------|
| Short label (2-4 chars) | 120px | 60px | 18px |
| Medium label (5-8 chars) | 200px | 60px | 18px |
| Long label (9+ chars) | 320px | 60px | 18px |
| Multi-line (2 lines) | 200px | 80px | 18px |
| Multi-line (3 lines) | 200px | 100px | 18px |
| Edge label | auto | 20px | 14px |
| Note/Comment | 200px | auto | 12px |

## Style Templates

### Process Box (Japanese)

```
rounded=0;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;
```

Width calculation: `max(120, char_count × 35 + 40)`

### Decision Diamond (Japanese)

```
rhombus;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;
```

Note: Diamond shapes need extra width for the same text.
Width calculation: `max(160, char_count × 35 + 60)`

### Edge Label (Japanese)

```
text;html=1;strokeColor=none;fillColor=none;fontFamily=Noto Sans JP;fontSize=14;
```

Width: auto (based on text)

## Validation

幅が不足していないか確認するチェックリスト:

- [ ] 日本語テキストの幅 = 文字数 × 35px + パディング
- [ ] fontSize=18以上
- [ ] `whiteSpace=wrap;`で折り返し有効
- [ ] PNG出力後に文字が切れていないか確認
