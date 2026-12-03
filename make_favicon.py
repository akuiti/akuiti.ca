#!/usr/bin/env python3
"""Build a multi-size browser favicon from the site's inline SVG logo mark."""
import re
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw

from build import LOGO_MARK


def main():
    mark = ET.fromstring(LOGO_MARK)
    size = 1024
    scale = size / 60
    image = Image.new("RGBA", (size, size), "#fbfbfa")
    draw = ImageDraw.Draw(image)

    for group in mark:
        stroke = group.get("stroke")
        width = float(group.get("stroke-width", "0"))
        for shape in group:
            if shape.tag == "path":
                # The header mark uses a move and a line for each spoke.
                coords = [float(n) * scale for n in re.findall(r"[-+]?\d*\.?\d+", shape.get("d", ""))]
                draw.line(coords, fill=stroke, width=round(width * scale), joint="curve")
            elif shape.tag == "circle":
                cx = float(shape.get("cx")) * scale
                cy = float(shape.get("cy")) * scale
                r = float(shape.get("r")) * scale
                outline = shape.get("stroke") or stroke
                outline_width = float(shape.get("stroke-width", str(width)))
                draw.ellipse(
                    (cx - r, cy - r, cx + r, cy + r),
                    fill=shape.get("fill"),
                    outline=outline,
                    width=round(outline_width * scale) if outline else 0,
                )

    icon = image.resize((256, 256), Image.Resampling.LANCZOS)
    icon.save("favicon.ico", format="ICO",
              sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])


if __name__ == "__main__":
    main()
