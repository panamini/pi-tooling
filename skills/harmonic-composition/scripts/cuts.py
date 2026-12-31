#!/usr/bin/env python3
"""List the ways to cut a frame into three areas that follow a ratio exactly.

usage: cuts.py 2:3:5 [--frame 1440x900] [--family v] [--rules] [--top 3] [--svg sheet.svg] [--css]

The five families of Norma Studio: parallel, perpendicular, crossed, v, radiant.
--rules keeps only cuts with areas growing from left to right and the largest area at the bottom.
"""
import argparse
import math
from itertools import permutations

from ratio import parse

LETTERS = "ABC"
FAMILIES = ("parallel", "perpendicular", "crossed", "v", "radiant")
POSITIONS = {
    "1/4": 1 / 4, "1/3": 1 / 3, "φ⁻²": 0.381966, "1/δ": math.sqrt(2) - 1, "1/2": 1 / 2,
    "1/√3": 1 / math.sqrt(3), "φ⁻¹": 0.618034, "2/3": 2 / 3, "1/√2": 1 / math.sqrt(2), "3/4": 3 / 4,
}
PRIMARY = (15, 30, 36, 45, 60, 72, 90, 108, 120, 135, 144, 150)
CROSSING = (36, 45, 60, 90, 120, 135, 144)


def area(shape):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(shape, shape[1:] + shape[:1]))) / 2


def centre(shape):
    pairs = [(a, b, a[0] * b[1] - b[0] * a[1]) for a, b in zip(shape, shape[1:] + shape[:1])]
    total = sum(cross for *_, cross in pairs)
    return tuple(sum((a[i] + b[i]) * cross for a, b, cross in pairs) / (3 * total) for i in (0, 1))


def side(shape, normal, offset, sign):
    """The part of a convex shape where sign * (point . normal - offset) >= 0."""
    kept = []
    for a, b in zip(shape, shape[1:] + shape[:1]):
        da, db = (sign * (p[0] * normal[0] + p[1] * normal[1] - offset) for p in (a, b))
        if da >= 0:
            kept.append(a)
        if da * db < 0:
            t = da / (da - db)
            kept.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return kept


def slice_off(shape, degrees, wanted):
    """Cut a convex shape with a line at this angle, so that the first part has the wanted area."""
    normal = (-math.sin(math.radians(degrees)), math.cos(math.radians(degrees)))
    reach = [p[0] * normal[0] + p[1] * normal[1] for p in shape]
    low, high = min(reach), max(reach)
    for _ in range(60):
        middle = (low + high) / 2
        part = side(shape, normal, middle, -1)
        if len(part) > 2 and area(part) > wanted:
            high = middle
        else:
            low = middle
    return side(shape, normal, middle, -1), side(shape, normal, middle, 1)


def around(width, height, start):
    """The frame as a ring of points that begins at a point on its edge."""
    corners = [(0, 0), (width, 0), (width, height), (0, height)]
    lengths = [width, height, width, height]
    walked = 0
    for index, length in enumerate(lengths):
        if start < walked + length - 1e-9:
            a, b = corners[index], corners[(index + 1) % 4]
            t = (start - walked) / length
            point = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
            following = corners[index + 1:] + corners[:index + 1]
            return [point] + (following[:-1] if t < 1e-9 else following)
        walked += length
    raise ValueError("start is outside the frame edge")


def fan(ring, areas):
    """Two rays from the first point of a ring, exact for any areas."""
    origin, shapes, current, left = ring[0], [], [ring[0], ring[1]], areas[0]
    for a, b in zip(ring[1:], ring[2:]):
        while True:
            triangle = area([origin, a, b])
            if len(shapes) == 2 or triangle <= left + 1e-9:
                current.append(b)
                left -= triangle
                break
            t = left / triangle
            cut = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
            shapes.append(current + [cut])
            a, current, left = cut, [origin, cut], areas[len(shapes)]
    return shapes + [current]


def solutions(parts, width, height, families):
    total = width * height
    shares = [part / sum(parts) for part in parts]
    frame = [(0, 0), (width, 0), (width, height), (0, height)]
    for order in permutations(range(3)):
        a, b, c = (shares[i] * total for i in order)

        def found(family, note, shapes):
            shapes = [[p for p, q in zip(shape, shape[1:] + shape[:1]) if math.dist(p, q) > 1e-7 * (width + height)] for shape in shapes]
            return {"family": family, "note": note, "shapes": dict(zip((LETTERS[i] for i in order), shapes))}

        for name, degrees in (("columns", 90), ("rows", 0)):
            # At 90 degrees the normal points left, so the first part is the right-hand one.
            first, rest = slice_off(frame, degrees, a)
            if "parallel" in families:
                yield found("parallel", name, [first, *slice_off(rest, degrees, b)])
            if "perpendicular" in families:
                yield found("perpendicular", f"{name} first", [first, *slice_off(rest, 90 - degrees, b)])
                rest, first = slice_off(frame, degrees, total - a)
                yield found("perpendicular", f"{name} first", [first, *slice_off(rest, 90 - degrees, b)])
        if "crossed" in families:
            for primary in PRIMARY:
                for crossing in CROSSING:
                    if primary % 90 == 0 and (primary + crossing) % 90 == 0:
                        continue  # the upright cross is the perpendicular family
                    near, far = slice_off(frame, primary, a)
                    rest, last = slice_off(frame, primary, total - a)
                    for first, remainder in ((near, far), (last, rest)):
                        split = slice_off(remainder, primary + crossing, b)
                        if meets(first, split):
                            yield found("crossed", f"line {primary}°, crossing {crossing}°", [first, *split])
        if "v" in families:
            for name, start in (("top left", 0), ("top right", width), ("bottom right", width + height), ("bottom left", 2 * width + height)):
                yield found("v", f"from the {name} corner", fan(around(width, height, start), (a, b, c)))
        if "radiant" in families:
            for name, start, length in (("top", 0, width), ("right", width, height), ("bottom", width + height, width), ("left", 2 * width + height, height)):
                for label, share in POSITIONS.items():
                    offset = share if name in ("top", "right") else 1 - share
                    yield found("radiant", f"from {label} of the {name} edge", fan(around(width, height, start + offset * length), (a, b, c)))


def meets(first, split):
    """The second line must end on the first one, so all three areas share a crossing."""
    shared = [p for p in split[0] if any(math.dist(p, q) < 1e-6 * (1 + math.dist(p, (0, 0))) for q in split[1])]
    return len(shared) == 2 and any(on_edge(p, first) for p in shared)


def on_edge(point, shape):
    return any(abs(math.dist(a, point) + math.dist(point, b) - math.dist(a, b)) < 1e-5 for a, b in zip(shape, shape[1:] + shape[:1]))


def oblique(shapes, width, height):
    """Inner slanted edges as (length, rises to the right)."""
    edges = []
    for shape in shapes:
        for (x1, y1), (x2, y2) in zip(shape, shape[1:] + shape[:1]):
            if abs(x1 - x2) > 1e-6 * width and abs(y1 - y2) > 1e-6 * height:
                edges.append((math.dist((x1, y1), (x2, y2)), (y2 - y1) * (x2 - x1) < 0))
    return edges


def reading(cut, width, height):
    """Norma Studio's three sorting habits. None means the rule cannot be read here."""
    shapes = list(cut["shapes"].values())
    marks = [(centre(shape), area(shape)) for shape in shapes]
    across = sorted(marks, key=lambda mark: mark[0][0])
    apart = all(b[0][0] - a[0][0] >= 0.0125 * width for a, b in zip(across, across[1:]))
    tiny = 1e-6 * width * height
    grows = all(b[1] - a[1] > tiny for a, b in zip(across, across[1:])) if apart else None
    sizes = sorted(marks, key=lambda mark: -mark[1])
    lowest = max(mark[0][1] for mark in marks)
    grounded = sizes[0][0][1] >= lowest - 0.0125 * height if sizes[0][1] - sizes[1][1] > tiny else None
    edges = oblique(shapes, width, height)
    longest = max((length for length, _ in edges), default=0)
    ways = {rises for length, rises in edges if longest - length < 1e-3 * longest}
    slope = "none" if not edges else "balanced" if len(ways) > 1 else "rising" if ways == {True} else "falling"
    score = 50 + {"none": 8, "rising": 16, "balanced": 12, "falling": 4}[slope]
    score += sum({True: 18, False: -18, None: 4}[rule] for rule in (grows, grounded))
    return {"grows": grows, "grounded": grounded, "slope": slope, "score": score}


def signature(cut, width, height):
    """The same for a cut and its mirror images."""
    def key(flip_x, flip_y):
        shapes = []
        for shape in cut["shapes"].values():
            points = {(round((width - x if flip_x else x) / width, 3) + 0.0, round((height - y if flip_y else y) / height, 3) + 0.0) for x, y in shape}
            shapes.append(tuple(sorted(points)))
        return tuple(sorted(shapes))
    return min(key(x, y) for x in (False, True) for y in (False, True))


def choose(parts, width, height, families=FAMILIES, rules=False, top=3):
    chosen = []
    for family in families:
        best = {}
        for cut in solutions(parts, width, height, (family,)):
            cut.update(reading(cut, width, height))
            narrowest = min(area(shape) / max(math.dist(p, q) for p in shape for q in shape) for shape in cut["shapes"].values())
            if rules and (cut["grows"] is False or cut["grounded"] is False):
                continue
            cut["sort"] = (cut["score"], round(narrowest, 6))
            mark = signature(cut, width, height)
            if mark not in best or cut["sort"] > best[mark]["sort"]:
                best[mark] = cut
        chosen += sorted(best.values(), key=lambda cut: cut["sort"], reverse=True)[:top]
    return chosen


def css(cut, width, height):
    if cut["family"] in ("parallel", "perpendicular"):
        lines = [".frame { --gap: 1rem; display: grid; gap: var(--gap); }"]
        xs, ys = (sorted({round(point[i] / size, 6) for shape in cut["shapes"].values() for point in shape}) for i, size in ((0, width), (1, height)))
        for name, stops in (("columns", xs), ("rows", ys)):
            tracks = []
            for index, (low, high) in enumerate(zip(stops, stops[1:])):
                if index == len(stops) - 2:
                    tracks.append("minmax(0, 1fr)")
                else:
                    tracks.append(f"calc({(high - low) * 100:.3f}% - var(--gap){' / 2' if index == 0 else ''})")
            if len(tracks) > 1:
                lines.append(f".frame {{ grid-template-{name}: {' '.join(tracks)}; }}")
        for letter, shape in sorted(cut["shapes"].items()):
            x, y = ([stops.index(min(stops, key=lambda stop: abs(stop - edge / size))) + 1 for edge in (min(p[i] for p in shape), max(p[i] for p in shape))]
                    for i, size, stops in ((0, width, xs), (1, height, ys)))
            lines.append(f".{letter.lower()} {{ grid-area: {y[0]} / {x[0]} / {y[1]} / {x[1]}; }}")
        return "\n".join(lines)
    lines = [f".frame {{ position: relative; aspect-ratio: {width:g} / {height:g}; }}", ".frame > * { position: absolute; inset: 0; }"]
    for letter, shape in sorted(cut["shapes"].items()):
        lines.append(f".{letter.lower()} {{ clip-path: polygon({', '.join(f'{x / width * 100:.3f}% {y / height * 100:.3f}%' for x, y in shape)}); }}")
    return "\n".join(lines)


def svg(cuts, width, height, top):
    cell, gap = 220, 26
    scale = cell / max(width, height)
    tall = height * scale + 40
    rows = {family: [cut for cut in cuts if cut["family"] == family] for family in FAMILIES}
    rows = [row for row in rows.values() if row]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{top * (cell + gap) + gap}" height="{len(rows) * (tall + gap) + gap}" font-family="system-ui" font-size="11">', '<rect width="100%" height="100%" fill="#fff"/>']
    for y, row in enumerate(rows):
        for x, cut in enumerate(row):
            out.append(f'<g transform="translate({gap + x * (cell + gap)} {gap + y * (tall + gap)})">')
            for letter, shape in cut["shapes"].items():
                points = " ".join(f"{px * scale:.2f},{py * scale:.2f}" for px, py in shape)
                cx, cy = centre(shape)
                fill = {"A": "#e8e3d6", "B": "#c96f4a", "C": "#27435c"}[letter]
                out.append(f'<polygon points="{points}" fill="{fill}" stroke="#fff" stroke-width="2"/><text x="{cx * scale:.1f}" y="{cy * scale + 4:.1f}" text-anchor="middle" fill="{"#222" if letter == "A" else "#fff"}">{letter}</text>')
            out.append(f'<text y="{height * scale + 16:.1f}" fill="#222">{cut["family"]}: {cut["note"]}</text></g>')
    return "\n".join(out + ["</svg>"])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ratio")
    parser.add_argument("--frame", default="100x100", help="width x height, any unit (default 100x100)")
    parser.add_argument("--family", choices=FAMILIES, action="append")
    parser.add_argument("--rules", action="store_true")
    parser.add_argument("--top", type=int, default=3, help="how many per family (default 3)")
    parser.add_argument("--svg", help="write a contact sheet to look at")
    parser.add_argument("--css", action="store_true", help="print CSS for each cut")
    options = parser.parse_args()
    try:
        parts = parse(options.ratio)
        width, height = (float(size) for size in options.frame.lower().split("x"))
        if len(parts) != 3 or not (0 < width < math.inf and 0 < height < math.inf) or options.top < 1:
            raise ValueError("cuts need a ratio of three parts, a positive frame, and --top of at least 1")
    except ValueError as error:
        parser.error(str(error))
    cuts = choose(parts, width, height, options.family or FAMILIES, options.rules, options.top)
    if not cuts:
        print("no cut passes the rules in this family: try another family, or drop --rules")
    for cut in cuts:
        habits = ", ".join(text for text in (
            "areas grow left to right" if cut["grows"] else "", "largest at the bottom" if cut["grounded"] else "",
            f"{cut['slope']} diagonal" if cut["slope"] != "none" else "") if text)
        print(f"{cut['family']}: {cut['note']}" + (f" ({habits})" if habits else ""))
        for letter, shape in sorted(cut["shapes"].items()):
            print(f"  {letter} {area(shape) / width / height:6.1%}  " + " ".join(f"{x:.4g},{y:.4g}" for x, y in shape))
        if options.css:
            print(css(cut, width, height))
    if options.svg:
        with open(options.svg, "w", encoding="utf-8") as handle:
            handle.write(svg(cuts, width, height, options.top))


if __name__ == "__main__":
    main()
