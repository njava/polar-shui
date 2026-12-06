#!/usr/bin/env python3
"""Typeset the two unencoded glossary illustrations on temporary Polar-shui font proofs.

From the font project, install requirements.txt and skia-pathops==0.9.2,
then run python -m polar_shui.name_specimens to rebuild the six PNGs.
"""

from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

import pathops
from fontTools import subset
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

from .calligraphy import EM, STYLES, build_faces, install_glyph

ROOT = Path(__file__).resolve().parents[1]
# These slots only exist in the temporary proof subsets, never in encoding.tsv.
SIGNS = {0xFFFFC: "wzl-249-book", 0xFFFFD: "wzl-266-sui"}
BASELINE = 880
SIZE = 384


def master_glyph(svg):
    group = ElementTree.parse(svg).getroot().find("{*}g")
    ink = pathops.Path()
    for element in group.findall("{*}path"):
        attrs = group.attrib | element.attrib
        path = pathops.Path()
        parse_path(attrs["d"], path.getPen())
        if attrs["stroke"] != "none":
            path.stroke(
                float(attrs["stroke-width"]),
                pathops.LineCap.ROUND_CAP,
                pathops.LineJoin.ROUND_JOIN,
                4,
            )
            path.convertConicsToQuads(0.05)
        ink = pathops.op(ink, path, pathops.PathOp.UNION)
    # Both masters use a 256-unit square. Keep their relative sizes and positions.
    scale = EM / 256
    pen = TTGlyphPen(None)
    ink.draw(TransformPen(Cu2QuPen(pen, 0.5), (scale, 0, 0, -scale, 0, BASELINE)))
    return pen.glyph()


def proof_copy(family, outlines, folder):
    destination = folder / f"{family}.ttf"
    with TTFont(ROOT / "fonts" / destination.name, recalcTimestamp=False) as font:
        cmap = font.getBestCmap()
        if cmap.keys() & SIGNS.keys():
            raise ValueError("Proof slots overlap registered characters")
        for cp, name in SIGNS.items():
            install_glyph(font, name, outlines[cp], EM)
            cmap[cp] = name
        keep = subset.Subsetter()
        keep.populate(unicodes=SIGNS)
        keep.subset(font)
        font.save(destination)
    return destination


def render(proof):
    face = ImageFont.truetype(str(proof), SIZE)
    margin = 16
    for cp, name in SIGNS.items():
        page = Image.new("L", (SIZE + 2 * margin, SIZE + 2 * margin), 255)
        ImageDraw.Draw(page).text(
            (margin, margin + round(BASELINE * SIZE / EM)),
            chr(cp),
            fill=24,
            font=face,
            anchor="ls",
        )
        page.save(ROOT / "figures" / f"{name}-{proof.stem.lower()}.png")


def main():
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        masters = {
            cp: master_glyph(ROOT / "figures" / f"{name}.svg")
            for cp, name in SIGNS.items()
        }
        original = proof_copy("Polar-shui", masters, folder)
        render(original)
        # Apply the same brush construction used to build the released families.
        brush = folder / "brush"
        build_faces(original, brush, codes=SIGNS)
        for style in STYLES:
            family = f"polar-shui-{style}"
            with TTFont(brush / f"{family}.ttf") as drawn:
                cmap = drawn.getBestCmap()
                outlines = {cp: drawn["glyf"][cmap[cp]] for cp in SIGNS}
                render(proof_copy(family, outlines, folder))


if __name__ == "__main__":
    main()
