"""Stroke corrections for the four seasons, on a 200-unit proof grid.

Each run starts at its first point. Following pairs give quadratic controls and
ends. Widths refer to the foot, belly and tip of a loaded brush.
"""

import numpy as np
from fontTools.pens.ttGlyphPen import TTGlyphPen

MASTERS = {
    28: [
        ([(39, 51), (76, 48), (106, 48), (134, 48), (155, 46)], 15),
        ([(95, 49), (100, 62), (96, 82)], 17),
        ([(59, 88), (85, 82), (105, 82), (120, 82), (133, 83)], 16),
        ([(64, 85), (62, 114), (58, 138), (53, 165), (38, 183)], 18),
        ([(130, 80), (135, 121), (142, 146), (149, 172), (161, 182)], 17),
        ([(61, 119), (85, 113), (115, 117)], 13),
        ([(77, 144), (96, 142), (115, 146)], 13),
        ([(72, 169), (96, 166), (118, 165)], 14),
    ],
    29: [
        ([(92, 40), (96, 54), (94, 69), (94, 82), (94, 98)], 17),
        ([(94, 75), (120, 74), (148, 69)], 13),
        ([(33, 98), (65, 94), (95, 95), (127, 94), (159, 92)], 17),
        ([(50, 98), (77, 126), (101, 139), (132, 163), (168, 181)], 18),
        ([(151, 91), (143, 115), (127, 127), (78, 154), (37, 184)], 18),
    ],
    30: [
        ([(73, 41), (70, 72), (71, 111), (71, 150), (71, 177)], 16),
        ([(72, 49), (62, 67), (53, 74), (41, 84), (31, 89)], 17),
        ([(71, 103), (55, 111), (51, 117), (40, 128), (32, 135)], 15),
        ([(70, 148), (57, 156), (50, 165), (42, 175), (35, 182)], 16),
        ([(97, 54), (99, 81), (95, 109), (100, 138), (96, 173)], 20),
        ([(123, 41), (123, 74), (123, 113), (123, 148), (123, 179)], 18),
        ([(124, 45), (133, 64), (145, 77), (156, 93), (165, 100)], 16),
        ([(125, 94), (135, 109), (145, 117), (158, 129), (168, 138)], 16),
        ([(124, 145), (132, 156), (141, 166), (150, 177), (160, 182)], 16),
    ],
    31: [
        ([(43, 55), (58, 51), (93, 52), (128, 52), (149, 50)], 16),
        (
            [(46, 52), (44, 62), (56, 67), (74, 78), (98, 85), (139, 103), (171, 127)],
            17,
        ),
        (
            [
                (146, 51),
                (141, 61),
                (125, 69),
                (106, 79),
                (95, 86),
                (62, 109),
                (29, 128),
            ],
            18,
        ),
        ([(105, 88), (104, 99), (95, 108), (79, 120), (69, 128)], 13),
        ([(111, 118), (99, 127), (88, 134), (77, 142), (67, 153)], 14),
        (
            [
                (108, 120),
                (112, 135),
                (123, 140),
                (108, 148),
                (97, 157),
                (79, 173),
                (62, 176),
            ],
            17,
        ),
    ],
}


def draw_master(number, style):
    pen = TTGlyphPen(None)
    for points, width in MASTERS[number]:
        control = np.asarray(points, dtype=float)
        segments = []
        for i in range(0, len(control) - 2, 2):
            t = np.linspace(0, 1, 13)[:, None]
            curve = (
                (1 - t) ** 2 * control[i]
                + 2 * t * (1 - t) * control[i + 1]
                + t * t * control[i + 2]
            )
            segments.extend(curve if i == 0 else curve[1:])
        xy = np.asarray(segments)
        distance = np.r_[0, np.cumsum(np.linalg.norm(np.diff(xy, axis=0), axis=1))]
        t = distance / distance[-1]
        horizontal = abs(xy[-1, 0] - xy[0, 0]) > 2 * abs(xy[-1, 1] - xy[0, 1])
        if style == "chao":
            xy[:, 0] += 0.12 * (105 - xy[:, 1]) + 2.5 * np.sin(t * np.pi)
            xy[:, 1] -= 0.055 * (xy[:, 0] - 100) + (3 if horizontal else -2) * np.sin(
                t * 2 * np.pi
            )
            pressure = np.interp(
                t, [0, 0.10, 0.27, 0.62, 0.83, 1], [0.09, 0.80, 1.05, 0.45, 0.65, 0.035]
            )
            edge = 0.28
        else:
            xy[:, 1] -= 0.038 * (xy[:, 0] - 100)
            pressure = np.interp(
                t, [0, 0.07, 0.22, 0.62, 0.86, 1], [0.15, 1.05, 0.82, 0.72, 1.05, 0.18]
            )
            edge = 0.6
        tangent = np.gradient(xy, axis=0)
        tangent /= np.linalg.norm(tangent, axis=1)[:, None]
        normal = np.column_stack((-tangent[:, 1], tangent[:, 0]))
        nib = width * 0.50 * pressure * np.where(horizontal, 0.85, 1.04)
        skew = np.where(horizontal, -edge, edge)
        side = (normal + skew * tangent) * nib[:, None]
        outline = np.vstack((xy + side, (xy - side)[::-1]))
        # Draw all overlapping strokes with the same winding, also in SVG.
        p = (outline * [5, -5] + [0, 880]).round().astype(int)
        pen.moveTo(tuple((p[-1] + p[0]) / 2))
        for i in range(len(p)):
            pen.qCurveTo(tuple(p[i]), tuple((p[i] + p[(i + 1) % len(p)]) / 2))
        pen.closePath()
    return pen.glyph()
