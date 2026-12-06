"""Construct two brush-lettered faces from the registered Polar quadratic outlines."""

import argparse
import math
from pathlib import Path

import cv2
import numpy as np
from fontTools.pens.basePen import BasePen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize

from .brush_masters import MASTERS, draw_master

STYLES = ("chao", "kai")
EM = 1000
GRID = 256
BASELINE = 225


class BrushContour(BasePen):
    """Sample both ends and the midpoint so a brush can bend a straight segment."""

    def __init__(self):
        super().__init__(None)
        self.points = []
        self.contours = []

    def _moveTo(self, p):
        self.start = self.last = np.array(p, dtype=float)
        self.points.append(self.start)

    def _qCurveToOne(self, control, end):
        start = self.last
        control, end = np.array(control), np.array(end)
        count = max(
            1,
            math.ceil(
                (np.linalg.norm(control - start) + np.linalg.norm(end - control)) / 52
            ),
        )
        for i in range(1, count * 2 + 1):
            t = i / (count * 2)
            self.points.append(
                (1 - t) ** 2 * start + 2 * t * (1 - t) * control + t * t * end
            )
        self.last = end

    def _lineTo(self, end):
        self._qCurveToOne((self.last + end) / 2, end)

    def _closePath(self):
        if not np.array_equal(self.last, self.start):
            self._lineTo(self.start)
        self.contours.append(len(self.points))

    def glyph(self, points):
        pen = TTGlyphPen(None)
        start = 0
        for end in self.contours:
            pen.moveTo(tuple(points[start]))
            for i in range(start + 1, end, 2):
                a, middle, b = points[i - 1 : i + 2]
                control = 2 * middle - (a + b) / 2
                if np.max(np.abs(control - (a + b) / 2)) < 1:
                    pen.lineTo(tuple(b))
                else:
                    pen.qCurveTo(tuple(control), tuple(b))
            pen.closePath()
            start = end
        return pen.glyph()


def brush_fields(image, xy):
    """Sample local stroke width, direction, and outward-facing terminals."""
    mask = (np.asarray(image) >= 128).astype(np.uint8)
    skeleton = skeletonize(mask).astype(np.uint8)
    y, x = np.nonzero(skeleton)
    centers = np.column_stack((x, y))
    radii = cv2.distanceTransform(mask, cv2.DIST_L2, 5)[y, x]

    def blur(a):
        return cv2.GaussianBlur(a, (0, 0), 3.5)

    ink = blur(mask.astype(np.float32))
    gx = cv2.Sobel(ink, cv2.CV_32F, 1, 0)
    gy = cv2.Sobel(ink, cv2.CV_32F, 0, 1)
    # Structure tensor of the two edges. cos(2a)=1 for a vertical stroke.
    horizontal = blur(gx * gx - gy * gy)[y, x]
    diagonal = blur(2 * gx * gy)[y, x]
    norm = np.maximum(0.001, np.hypot(horizontal, diagonal))
    distances, idx = cKDTree(centers).query(xy, k=min(6, len(centers)))
    distances, idx = distances.reshape(len(xy), -1), idx.reshape(len(xy), -1)
    weights = np.exp(-(distances - distances[:, :1]) / 1.6)
    weights /= weights.sum(axis=1)[:, None]

    def sample(values):
        return (weights * values[idx]).sum(axis=1)

    offset = xy - np.column_stack((sample(x), sample(y)))
    radius = sample(radii)
    offset *= np.minimum(
        1, 1.25 * radius / np.maximum(0.1, np.linalg.norm(offset, axis=1))
    )[:, None]

    neighbors = cv2.filter2D(skeleton, -1, np.ones((3, 3), np.uint8))[y, x]
    tips = centers[neighbors == 2]
    tip_direction = np.zeros_like(xy)
    near_tip = np.zeros(len(xy))
    if len(tips):
        tree = cKDTree(centers)
        directions = []
        for tip in tips:
            around = centers[tree.query_ball_point(tip, 8)]
            vec = tip - around.mean(axis=0)
            directions.append(vec / max(np.linalg.norm(vec), 0.1))
        distance, nearest = cKDTree(tips).query(xy)
        tip_direction = np.asarray(directions)[nearest]
        near_tip = np.exp(-0.5 * (distance / (1.45 * radius + 3)) ** 2)
    return (
        offset,
        sample(horizontal / norm),
        sample(diagonal / norm),
        radius,
        near_tip,
        tip_direction,
    )


def letter(xy, fields, style, pressure):
    offset, vertical, diagonal, radius, tip, direction = fields
    x, y = xy.T
    u, v = (x - GRID / 2) / GRID, (y - GRID / 2) / GRID
    # Paper coordinates increase downwards. Diagonal nib angle separates the
    # weight of falling and rising strokes, even in symbols without terminals.
    rhythm = np.sin(8 * u + 5 * v)
    end = np.clip(0.55 + 0.68 * direction[:, 0] + 0.65 * direction[:, 1], 0, 1)
    if style == "kai":
        width = (
            0.83
            + 0.34 * vertical
            - 0.20 * diagonal
            + 0.12 * rhythm
            + tip * (0.26 - 0.34 * end)
        )
        axis = np.column_stack(
            (
                0.98 * x + 0.02 * GRID / 2 + 0.018 * GRID * np.sin(5 * v),
                y - 0.059 * (x - GRID / 2) + 0.008 * GRID * np.sin(6 * u),
            )
        )
        # Angular brush stops; opposite edges of each terminal finish at different lengths.
        wedge = offset[:, 0] * direction[:, 1] - offset[:, 1] * direction[:, 0]
        tip_length = 0.32 * radius + 0.65 * wedge
    else:
        width = (
            0.77 + 0.22 * vertical - 0.30 * diagonal + 0.18 * rhythm - 0.32 * tip * end
        )
        axis = np.column_stack(
            (
                x - 0.16 * (y - GRID / 2) + GRID * 0.027 * np.sin(7 * v + 2 * u),
                y - 0.091 * (x - GRID / 2) + GRID * 0.018 * np.sin(6 * u - 3 * v),
            )
        )
        tip_length = radius * (0.47 + 1.5 * end) + offset[:, 0] * 0.32
    stroke = offset * (np.maximum(0.28, width) - 1)[:, None]
    stroke += direction * (tip * tip_length)[:, None]
    return axis + pressure * stroke


def topology(mask):
    contours, hierarchy = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    counts = [0, 0]
    if hierarchy is not None:
        for i, contour in enumerate(contours):
            if cv2.contourArea(contour) < 4:
                continue
            parent, depth = hierarchy[0, i, 3], 0
            while parent >= 0:
                depth += 1
                parent = hierarchy[0, parent, 3]
            counts[depth % 2] += 1
    return counts


def shape_counts(points, contours):
    # Sample quadratic midpoints as well as endpoints at the design resolution.
    polygons = np.split(np.rint(points * 16).astype(np.int32), contours[:-1])
    image = np.zeros((GRID, GRID), dtype=np.uint8)
    cv2.fillPoly(image, polygons, 255, shift=4)
    return topology(image)


def install_glyph(font, name, glyph, advance):
    font["glyf"][name] = glyph
    glyph.recalcBounds(font["glyf"])
    font["hmtx"][name] = (advance, glyph.xMin)


def build_faces(source, destination, codes=None):
    """With codes, generate a specimen subset for visual proofing."""
    destination.mkdir(parents=True, exist_ok=True)
    reader = ImageFont.truetype(str(source), GRID)
    fonts = {style: TTFont(source, recalcTimestamp=False) for style in STYLES}
    original = TTFont(source)
    cmap = original.getBestCmap()
    selected = [
        cp for cp in cmap if 0xF0000 <= cp <= 0xFFFFD and (codes is None or cp in codes)
    ]
    for cp in selected:
        name = cmap[cp]
        number = cp - 0xEFFFF
        if number in MASTERS:
            for style, font in fonts.items():
                glyph = draw_master(number, style)
                install_glyph(font, name, glyph, original["hmtx"][name][0])
            continue
        path = BrushContour()
        original["glyf"][name].draw(path, original["glyf"])
        xy = np.asarray(path.points) * [GRID / EM, -GRID / EM] + [0, BASELINE]
        image = Image.new("L", (GRID, GRID))
        ImageDraw.Draw(image).text(
            (0, BASELINE), chr(cp), font=reader, anchor="ls", fill=255
        )
        fields = brush_fields(image, xy)
        for style, font in fonts.items():
            # Match the counter and island counts after the broad pen motion.
            # Reduce local pressure only on letters where a small gap would close.
            reference = shape_counts(letter(xy, fields, style, 0), path.contours)
            for pressure in (1.0, 0.72, 0.45, 0.24, 0.12, 0.0):
                placed = letter(xy, fields, style, pressure)
                if shape_counts(placed, path.contours) == reference:
                    break
            glyph = path.glyph((placed - [0, BASELINE]) * [EM / GRID, -EM / GRID])
            install_glyph(font, name, glyph, original["hmtx"][name][0])

    for style, font in fonts.items():
        family = "polar-shui-" + style
        for record in font["name"].names:
            value = {
                1: family,
                3: family + "-1.000",
                4: family,
                6: family + "-Regular",
                5: "Version 1.000",
                16: family,
            }.get(record.nameID)
            if value:
                record.string = value.encode(record.getEncoding())
        font["head"].fontRevision = 1
        if codes is not None:
            from fontTools import subset

            sub = subset.Subsetter()
            sub.populate(unicodes=selected)
            sub.subset(font)
        font.save(destination / (family + ".ttf"))
        font.flavor = "woff2"
        font.save(destination / (family + ".woff2"))
        font.close()
    original.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    build_faces(args.source, args.destination)
