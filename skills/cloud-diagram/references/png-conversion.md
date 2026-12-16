# Export Formats for draw.io

draw.ioファイルをPNG/SVGに変換する手順。

## Format Selection

| Format | Extension | Use Case |
|--------|-----------|----------|
| PNG | `.png` | ドキュメント、プレゼンテーション |
| SVG | `.drawio.svg` | GitHub README（表示＆編集可能） |

---

## SVG Conversion (.drawio.svg) - RECOMMENDED for GitHub

### Why .drawio.svg?

- **GitHub表示**: README.mdに画像として直接表示される
- **編集可能**: draw.ioで開くと編集できる（XMLメタデータ埋め込み）
- **バージョン管理**: テキストベースでdiff可能
- **ベクター**: 拡大しても劣化しない

### Basic SVG Conversion

```bash
# --embed-diagram でdraw.ioメタデータを埋め込む（VSCode拡張で編集可能に）
drawio -x -f svg --embed-diagram -o output.drawio.svg input.drawio

# 背景を白に修正（CLIがbackground属性を無視するため必須）
sed -i '' 's/background: transparent; background-color: transparent;/background: #ffffff; background-color: #ffffff;/g' output.drawio.svg
```

### White Background for Dark Mode Compatibility (MANDATORY)

GitHubのダークモードでも見えるように、**背景は必ず白に固定する**。

**⚠️ 重要**:
- `-t`（transparent）フラグは**絶対に使用しない**
- draw.io CLIは `background="#ffffff"` 属性を**無視する**ので、変換後にsedで修正が必須

**手順1: XMLで指定（必須）**

`mxGraphModel`に`background="#ffffff"`を**必ず**追加:

```xml
<mxGraphModel dx="1200" dy="800" background="#ffffff" ...>
```

**手順2: 変換後にsedで修正（必須）**

```bash
# SVG変換
drawio -x -f svg --embed-diagram -o output.drawio.svg input.drawio

# 背景を白に修正（CLIが透明背景を出力するため）
sed -i '' 's/background: transparent; background-color: transparent;/background: #ffffff; background-color: #ffffff;/g' output.drawio.svg
```

**禁止パターン**:
```bash
# ❌ 透明背景になるので使用禁止
drawio -x -f png -s 2 -t --crop -o output.png input.drawio
```

### README.mdへの埋め込み

```markdown
## Architecture

![Architecture Diagram](./architecture.drawio.svg)
```

### SVG Conversion Options

```bash
drawio -x \
  -f svg \                    # SVG format
  --embed-diagram \           # draw.ioメタデータ埋め込み（VSCode拡張で編集可能）
  --embed-svg-images \        # 画像をSVGに埋め込み
  -o output.drawio.svg \
  input.drawio
```

---

## PNG Conversion

## Prerequisites

### Install draw.io CLI (Desktop)

```bash
# macOS
brew install --cask drawio

# Verify installation
drawio --version
```

### Other platforms

- **Windows**: Download from https://github.com/jgraph/drawio-desktop/releases
- **Linux**: Download AppImage from releases

## Basic Conversion

### Single File

```bash
drawio -x -f png -o output.png input.drawio
```

### With Scale (2x for high DPI) - RECOMMENDED

```bash
drawio -x -f png -s 2 -o output.png input.drawio
```

### Transparent Background

```bash
drawio -x -f png -s 2 -t -o output.png input.drawio
```

### Crop to Content

```bash
drawio -x -f png -s 2 -t --crop -o output.png input.drawio
```

## Full Command Options

```bash
drawio -x \
  -f png \           # Format: png, jpg, svg, pdf
  -s 2 \             # Scale: 1, 2, 3, 4
  -t \               # Transparent background
  -b 10 \            # Border (pixels)
  --crop \           # Crop to content
  -o output.png \    # Output file
  input.drawio       # Input file
```

### Option Reference

| Option | Description | Example |
|--------|-------------|---------|
| -x | Export mode | Required |
| -f | Output format | png, jpg, svg, pdf |
| -s | Scale factor | 1, 2, 3, 4 |
| -t | Transparent background | - |
| -b | Border size (px) | 10 |
| --crop | Crop to content | - |
| -o | Output file | output.png |
| -p | Page index | 0 (first page) |
| -a | Export all pages | - |

## Recommended Command

日常的な変換に推奨:

```bash
drawio -x -f png -s 2 -t --crop -o "${file%.drawio}.png" "$file"
```

## Batch Conversion Script

### convert_all.sh

```bash
#!/bin/bash
# Convert all .drawio files in current directory

for file in *.drawio; do
  if [ -f "$file" ]; then
    output="${file%.drawio}.png"
    echo "Converting: $file → $output"
    drawio -x -f png -s 2 -t --crop -o "$output" "$file"
  fi
done

echo "Done!"
```

## Pre-commit Hook Integration

### .pre-commit-config.yaml

```yaml
repos:
  - repo: local
    hooks:
      - id: drawio-to-png
        name: Convert draw.io to PNG
        entry: bash -c 'for f in "$@"; do drawio -x -f png -s 2 -t --crop -o "${f%.drawio}.png" "$f" 2>/dev/null && git add "${f%.drawio}.png"; done'
        language: system
        files: \.drawio$
        pass_filenames: true
```

### Install pre-commit

```bash
pip install pre-commit
pre-commit install
```

## Validation After Conversion

PNG変換後の確認チェックリスト:

### Visual Check

- [ ] すべてのテキストが読める
- [ ] 日本語文字が正しくレンダリングされている
- [ ] 矢印が正しい要素に接続されている
- [ ] 要素が重なっていない
- [ ] 余白が適切（切れていない）

### Open PNG

```bash
# macOS
open output.png

# Linux
xdg-open output.png

# Windows
start output.png
```

### Claude Codeでの確認

```
このPNGを確認して、レイアウトに問題がないかチェックしてください。
[PNG file path]
```

## Troubleshooting

### Font Not Rendering

**症状**: 日本語が文字化け、または表示されない

**原因**: フォントがシステムにインストールされていない

**解決**:
```bash
# macOS
brew install --cask font-noto-sans-cjk-jp

# Or use system font in XML
fontFamily=Hiragino Sans;
```

### Blank Output

**症状**: 出力が空白

**原因**: XML構文エラー、または要素がない

**解決**:
```bash
# XMLを検証
python3 scripts/validate_drawio.py input.drawio
```

### Wrong Size / Cut Off

**症状**: 図が切れている、またはサイズが不適切

**解決**:
```bash
# --crop で自動調整
drawio -x -f png -s 2 -t --crop -o output.png input.drawio

# または pageWidth/pageHeight を調整
<mxGraphModel pageWidth="1200" pageHeight="800" ...>
```

### Permission Denied

**症状**: 出力ファイルが作成できない

**解決**:
```bash
# 出力ディレクトリの権限確認
ls -la $(dirname output.png)

# 権限付与
chmod 755 $(dirname output.png)
```

## CI/CD Integration

### GitHub Actions

```yaml
- name: Convert draw.io to PNG
  run: |
    for file in $(find . -name "*.drawio"); do
      output="${file%.drawio}.png"
      drawio -x -f png -s 2 -t --crop -o "$output" "$file"
    done
```

### Docker (Headless)

```dockerfile
FROM jgraph/drawio-desktop:latest

COPY . /diagrams
WORKDIR /diagrams

RUN for f in *.drawio; do \
      drawio -x -f png -s 2 -t --crop -o "${f%.drawio}.png" "$f"; \
    done
```

## Scripts

このスキルには変換用スクリプトが含まれています:

```bash
# 単一ファイル変換
./scripts/convert_to_png.sh input.drawio

# カスタムスケール
./scripts/convert_to_png.sh input.drawio output.png 3
```
