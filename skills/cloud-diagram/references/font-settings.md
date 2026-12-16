# Font Settings for draw.io

draw.ioでのフォント設定に関する詳細ルール。

## The Font Problem

draw.ioの`defaultFontFamily`属性は、**PNG出力時には適用されない**。
各テキスト要素に明示的にfontFamilyを指定する必要がある。

## Solution: Explicit Font Declaration

### Rule 1: Set Default (for editor UI)

```xml
<mxGraphModel defaultFontFamily="Noto Sans JP" ...>
```

これはdraw.ioエディタのUI用であり、出力には影響しない。

### Rule 2: Set Per-Element (REQUIRED for rendering)

**すべてのテキスト要素**に以下を含める:

```
fontFamily=Noto Sans JP;fontSize=18;
```

## Recommended Fonts

| Language | Font | Fallback |
|----------|------|----------|
| Japanese | Noto Sans JP | Meiryo, Yu Gothic |
| English | Noto Sans | Arial, Helvetica |
| Code | Noto Sans Mono | Consolas, Monaco |

## Font Style Template

### For Japanese Content

```
fontFamily=Noto Sans JP;fontSize=18;fontColor=#333333;
```

### For English Content

```
fontFamily=Noto Sans;fontSize=14;fontColor=#333333;
```

### For Code/Monospace

```
fontFamily=Noto Sans Mono;fontSize=12;fontColor=#333333;
```

## Common Mistakes

### WRONG: Missing fontFamily

```xml
<mxCell value="日本語テキスト"
        style="rounded=0;whiteSpace=wrap;html=1;" />
```

Result: Falls back to system default, may render incorrectly in PNG.

### WRONG: Only defaultFontFamily

```xml
<mxGraphModel defaultFontFamily="Noto Sans JP">
  <mxCell value="日本語テキスト"
          style="rounded=0;whiteSpace=wrap;html=1;" />
</mxGraphModel>
```

Result: Still uses system default in PNG output.

### CORRECT: Explicit fontFamily

```xml
<mxGraphModel defaultFontFamily="Noto Sans JP">
  <mxCell value="日本語テキスト"
          style="rounded=0;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;" />
</mxGraphModel>
```

## Font Installation

### macOS

```bash
# Check if installed
fc-list | grep -i "noto sans jp"

# Install via Homebrew
brew install --cask font-noto-sans-cjk-jp
```

### Alternative: System fonts (no installation)

macOSで確実に存在するフォント:
- Hiragino Sans (ヒラギノ角ゴシック)
- Hiragino Kaku Gothic ProN

```
fontFamily=Hiragino Sans;fontSize=18;
```

## Complete Style Examples

### Process Box (Japanese)

```
rounded=0;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;fillColor=#ffffff;strokeColor=#333333;
```

### Decision Diamond (Japanese)

```
rhombus;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;fillColor=#ffffcc;strokeColor=#333333;
```

### Start/End Ellipse (Japanese)

```
ellipse;whiteSpace=wrap;html=1;fontFamily=Noto Sans JP;fontSize=18;fillColor=#d5e8d4;strokeColor=#82b366;
```

### Text Label (Japanese)

```
text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontFamily=Noto Sans JP;fontSize=14;
```

## Validation

`scripts/validate_drawio.py`を使用してフォント設定を確認:

```bash
python3 scripts/validate_drawio.py your-diagram.drawio
```

出力例:
```
⚠️  WARNINGS (2):
  • mxCell id='shape_1' with text content missing fontFamily in style
  • mxCell id='shape_2' with text content missing fontFamily in style
```

## Checklist

図を作成する際のチェックリスト:

- [ ] `mxGraphModel`に`defaultFontFamily`を設定
- [ ] 各テキスト要素のstyleに`fontFamily=フォント名;`を追加
- [ ] `fontSize=18;`（またはそれ以上）を指定
- [ ] PNG変換後に文字が正しく表示されるか確認
