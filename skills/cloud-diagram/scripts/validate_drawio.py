#!/usr/bin/env python3
"""
Validate draw.io XML file structure and best practices.

Usage:
    python validate_drawio.py <file.drawio>

Checks:
    - XML syntax validity
    - defaultFontFamily on mxGraphModel
    - fontFamily in each text element's style
    - Element order (edges before vertices)
    - Font size recommendations
    - ID uniqueness
"""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List


class DrawioValidator:
    """Validator for draw.io XML files."""

    RECOMMENDED_FONT = "Noto Sans JP"
    MIN_FONT_SIZE = 14

    def __init__(self, filepath: str):
        self.filepath = Path(filepath)
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.tree = None
        self.root = None

    def validate(self) -> bool:
        """Run all validations. Returns True if no errors."""
        if not self._parse_xml():
            return False

        self._check_default_font()
        self._check_element_fonts()
        self._check_element_order()
        self._check_text_sizing()
        self._check_id_uniqueness()
        self._check_html_in_text()

        return len(self.errors) == 0

    def _parse_xml(self) -> bool:
        """Parse XML file."""
        try:
            self.tree = ET.parse(self.filepath)
            self.root = self.tree.getroot()
            return True
        except ET.ParseError as e:
            self.errors.append(f"XML Parse Error: {e}")
            return False
        except FileNotFoundError:
            self.errors.append(f"File not found: {self.filepath}")
            return False

    def _check_default_font(self):
        """Check if defaultFontFamily is set."""
        model = self.root.find(".//mxGraphModel")
        if model is not None:
            default_font = model.get("defaultFontFamily")
            if not default_font:
                self.warnings.append(
                    "mxGraphModel missing defaultFontFamily attribute"
                )
            elif default_font != self.RECOMMENDED_FONT:
                self.warnings.append(
                    f"defaultFontFamily is '{default_font}', "
                    f"recommended: '{self.RECOMMENDED_FONT}'"
                )

    def _check_element_fonts(self):
        """Check if all text elements have explicit fontFamily."""
        cells = self.root.findall(".//mxCell")
        for cell in cells:
            value = cell.get("value", "")
            style = cell.get("style", "")

            # Skip if no text content
            if not value or value.strip() == "":
                continue

            # Check for fontFamily in style
            if "fontFamily=" not in style:
                cell_id = cell.get("id", "unknown")
                self.warnings.append(
                    f"mxCell id='{cell_id}' with text '{value[:20]}...' "
                    f"missing fontFamily in style"
                )

    def _check_element_order(self):
        """Check if edges appear before vertices (for proper z-order)."""
        cells = self.root.findall(".//mxCell")
        last_edge_index = -1
        first_vertex_index = len(cells)

        for i, cell in enumerate(cells):
            if cell.get("edge") == "1":
                last_edge_index = i
            if cell.get("vertex") == "1" and first_vertex_index == len(cells):
                first_vertex_index = i

        if last_edge_index > first_vertex_index:
            self.warnings.append(
                "Some edges appear after vertices in XML. "
                "Edges should be listed first for proper z-order."
            )

    def _check_text_sizing(self):
        """Check for appropriate text sizing."""
        cells = self.root.findall(".//mxCell")
        for cell in cells:
            value = cell.get("value", "")
            style = cell.get("style", "")

            # Skip if no text content
            if not value or value.strip() == "":
                continue

            if "fontSize=" in style:
                try:
                    size_str = style.split("fontSize=")[1].split(";")[0]
                    size = int(size_str)
                    if size < self.MIN_FONT_SIZE:
                        cell_id = cell.get("id", "unknown")
                        self.warnings.append(
                            f"mxCell id='{cell_id}' has small fontSize={size}, "
                            f"recommended minimum: {self.MIN_FONT_SIZE}"
                        )
                except (ValueError, IndexError):
                    pass

    def _check_id_uniqueness(self):
        """Check for duplicate IDs."""
        cells = self.root.findall(".//mxCell")
        ids = [cell.get("id") for cell in cells if cell.get("id")]
        duplicates = set([x for x in ids if ids.count(x) > 1])

        if duplicates:
            self.errors.append(
                f"Duplicate mxCell IDs found: {', '.join(duplicates)}"
            )

    def _check_html_in_text(self):
        """Check for HTML tags in text values."""
        cells = self.root.findall(".//mxCell")
        html_patterns = ["<br>", "<br/>", "&nbsp;", "&lt;", "&gt;", "&amp;"]

        for cell in cells:
            value = cell.get("value", "")
            style = cell.get("style", "")

            # Skip if html=1 is in style (HTML is intentional)
            if "html=1" in style:
                continue

            for pattern in html_patterns:
                if pattern in value:
                    cell_id = cell.get("id", "unknown")
                    self.warnings.append(
                        f"mxCell id='{cell_id}' contains HTML '{pattern}' "
                        f"but style lacks 'html=1'"
                    )
                    break

    def report(self) -> str:
        """Generate validation report."""
        lines = [
            f"Validation Report: {self.filepath.name}",
            "=" * 50
        ]

        if self.errors:
            lines.append(f"\n❌ ERRORS ({len(self.errors)}):")
            for e in self.errors:
                lines.append(f"  • {e}")

        if self.warnings:
            lines.append(f"\n⚠️  WARNINGS ({len(self.warnings)}):")
            for w in self.warnings:
                lines.append(f"  • {w}")

        if not self.errors and not self.warnings:
            lines.append("\n✅ No issues found!")

        # Summary
        lines.append("\n" + "-" * 50)
        if self.errors:
            lines.append(f"Result: FAILED ({len(self.errors)} errors, {len(self.warnings)} warnings)")
        elif self.warnings:
            lines.append(f"Result: PASSED with warnings ({len(self.warnings)} warnings)")
        else:
            lines.append("Result: PASSED")

        return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: validate_drawio.py <file.drawio>")
        print("\nChecks:")
        print("  - XML syntax validity")
        print("  - defaultFontFamily on mxGraphModel")
        print("  - fontFamily in each text element's style")
        print("  - Element order (edges before vertices)")
        print("  - Font size recommendations (min 14px)")
        print("  - ID uniqueness")
        print("  - HTML in non-HTML mode")
        sys.exit(1)

    filepath = sys.argv[1]
    validator = DrawioValidator(filepath)
    is_valid = validator.validate()
    print(validator.report())

    sys.exit(0 if is_valid else 1)


if __name__ == "__main__":
    main()
