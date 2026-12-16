#!/bin/bash
# Convert draw.io file to PNG or SVG
#
# Usage:
#   convert_to_png.sh <input.drawio> [output] [format]
#
# Arguments:
#   input.drawio   Input draw.io file (required)
#   output         Output file (default: same name as input with appropriate extension)
#   format         Output format: png (default) or svg
#
# Example:
#   convert_to_png.sh diagram.drawio                    # PNG output
#   convert_to_png.sh diagram.drawio output.png         # PNG with custom name
#   convert_to_png.sh diagram.drawio output.drawio.svg svg  # SVG output

set -e

usage() {
    echo "Usage: convert_to_png.sh <input.drawio> [output] [format]"
    echo ""
    echo "Arguments:"
    echo "  input.drawio   Input draw.io file (required)"
    echo "  output         Output file (default: same name as input)"
    echo "  format         Output format: png (default) or svg"
    echo ""
    echo "Formats:"
    echo "  png    PNG image (high resolution, 2x scale)"
    echo "  svg    SVG image (.drawio.svg, editable in draw.io, ideal for GitHub)"
    echo ""
    echo "Example:"
    echo "  convert_to_png.sh diagram.drawio                         # PNG"
    echo "  convert_to_png.sh diagram.drawio diagram.drawio.svg svg  # SVG"
}

# Check arguments
if [ $# -lt 1 ]; then
    usage
    exit 1
fi

INPUT="$1"
FORMAT="${3:-png}"

# Set default output based on format
if [ -z "$2" ]; then
    if [ "$FORMAT" = "svg" ]; then
        OUTPUT="${INPUT%.drawio}.drawio.svg"
    else
        OUTPUT="${INPUT%.drawio}.png"
    fi
else
    OUTPUT="$2"
fi

# Check if input file exists
if [ ! -f "$INPUT" ]; then
    echo "❌ Error: Input file not found: $INPUT"
    exit 1
fi

# Check if drawio CLI is available
if ! command -v drawio &> /dev/null; then
    echo "❌ Error: drawio CLI not found."
    echo ""
    echo "Install with:"
    echo "  macOS:   brew install --cask drawio"
    echo "  Linux:   Download from https://github.com/jgraph/drawio-desktop/releases"
    echo "  Windows: Download from https://github.com/jgraph/drawio-desktop/releases"
    exit 1
fi

# Convert based on format
echo "🔄 Converting: $INPUT → $OUTPUT"
echo "   Format: $FORMAT"

if [ "$FORMAT" = "svg" ]; then
    echo "   Options: editable SVG (.drawio.svg), white background, embed diagram"
    drawio -x -f svg --embed-diagram -o "$OUTPUT" "$INPUT" 2>/dev/null
    # Fix draw.io CLI issues for GitHub compatibility
    if [ -f "$OUTPUT" ]; then
        # Fix transparent background to white
        sed -i '' 's/background: transparent; background-color: transparent;/background: #ffffff; background-color: #ffffff;/g' "$OUTPUT"
        # Force light mode (fix dark mode color inversion on GitHub)
        sed -i '' 's/color-scheme: light dark;/color-scheme: light;/g' "$OUTPUT"
        # Remove light-dark() CSS functions (use light mode values only)
        python3 -c "
import re, sys
with open('$OUTPUT', 'r') as f: c = f.read()
c = re.sub(r'light-dark\((rgb\([^)]+\)),\s*rgb\([^)]+\)\)', r'\1', c)
c = re.sub(r'light-dark\((#[A-Fa-f0-9]+),\s*#[A-Fa-f0-9]+\)', r'\1', c)
with open('$OUTPUT', 'w') as f: f.write(c)
" 2>/dev/null || true
    fi
else
    echo "   Options: white background, crop, 2x scale"
    drawio -x -f png -s 2 --crop -o "$OUTPUT" "$INPUT" 2>/dev/null
fi

# Verify output
if [ -f "$OUTPUT" ]; then
    SIZE=$(ls -lh "$OUTPUT" | awk '{print $5}')
    echo ""
    echo "✅ Success!"
    echo "   Output: $OUTPUT"
    echo "   Size: $SIZE"
    echo ""
    if [ "$FORMAT" = "svg" ]; then
        echo "📋 Next steps:"
        echo "   1. Add to README.md: ![Diagram](./$(basename "$OUTPUT"))"
        echo "   2. Open in draw.io to edit"
        echo "   3. Commit the .drawio.svg file"
    else
        echo "📋 Next steps:"
        echo "   1. Open the PNG to verify rendering"
        echo "   2. Check that Japanese text displays correctly"
        echo "   3. Verify arrows connect to correct elements"
    fi
else
    echo "❌ Conversion failed"
    exit 1
fi
