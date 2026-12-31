#!/usr/bin/env python3
"""Check a rendered layout against one harmonic system.

usage: audit.py measurements.json [--family thirds | --ratio 2:3:5] [--tolerance 0.01]

With --family or --ratio, check that the page follows the proportion you chose.
A ratio can be any one Norma knows: 1:2, 2:3:5, 1:phi:phi^2, 1:√2:2, 1:δ:δ².
Without them, look for a proportion in a page you did not design, and compare it with chance.

measurements.json: {"frame": {"width", "height"}, "gaps": [px], "sizes": [px],
                    "cuts": [{"axis": "x"|"y", "at": 0..1, "size": px, "where": str}],
                    "groups": [{"kind", "outer": px, "inner": px, "where"}], "edges": [px]}   (see collect.js)
"""
import argparse
import json
import math
import random
from collections import Counter

from ratio import parse

PHI = (1 + math.sqrt(5)) / 2
SPACING = {
    "4 px": lambda gap: abs(gap - 4 * round(gap / 4)) < 0.26 and gap > 2,
    "Fibonacci": lambda gap: any(abs(gap - step) < 0.26 for step in (2, 3, 5, 8, 13, 21, 34, 55, 89, 144)),
}
FAMILIES = {
    "golden": [1 / PHI, 1 / PHI**2],
    "root two": [1 / math.sqrt(2), 1 - 1 / math.sqrt(2)],
    "root three": [1 / math.sqrt(3), 1 - 1 / math.sqrt(3)],
    "silver": [math.sqrt(2) - 1, 2 - math.sqrt(2)],
    "thirds": [1 / 3, 2 / 3],
    "quarters": [1 / 4, 1 / 2, 3 / 4],
}
LETTERS = "ABC"
TRIALS = 5000


def places(parts):
    """Where a ratio may cut a container: one part against the rest, or two parts inside a nested container."""
    found = {}
    names = LETTERS[:len(parts)]
    for i, name in enumerate(names):
        others = names[:i] + names[i + 1:]
        share = parts[i] / sum(parts)
        for position, label in ((share, f"{name} | {'+'.join(others)}"), (1 - share, f"{'+'.join(others)} | {name}")):
            found.setdefault(round(position, 9), label)
        for j, other in enumerate(names):
            if i != j:
                found.setdefault(round(parts[i] / (parts[i] + parts[j]), 9), f"{name} | {other}")
    return found


def hits(cuts, positions, tolerance):
    return sum(any(abs(cut - position) <= tolerance for position in positions) for cut in cuts)


def best_family(cuts, tolerance):
    return max(((hits(cuts, positions, tolerance), name) for name, positions in FAMILIES.items()), key=lambda pair: pair[0])


def follow(cuts, name, positions, tolerance):
    """positions: {share of the container: label}"""
    on = 0
    for cut in cuts:
        target = min(positions, key=lambda position: abs(position - cut["at"]))
        gap = cut["at"] - target
        good = abs(gap) <= tolerance
        on += good
        pixels = f" ({gap * cut['size']:+.0f} px)" if "size" in cut else ""
        label = f" [{positions[target]}]" if positions[target] else ""
        print(f"  {'ok ' if good else 'OFF'} {cut['axis']} {cut['at']:.3f}, target {target:.3f}{label}{pixels}  {cut.get('where', '')}")
    print(f"  {on} of {len(cuts)} cuts follow {name}. Move the others, or note why they differ.")


def grouping(groups, edges):
    """Proximity and alignment: what belongs together must be closer, and lines must really line up."""
    print("GROUPING")
    weak = [group for group in groups if group["outer"] < 1.5 * group["inner"]]
    print(f"  {len(groups) - len(weak)} of {len(groups)} groups stand clearly apart (space around at least 1.5 times the space inside)")
    for group in weak[:12]:
        print(f"  WEAK {group['kind']}: {group['outer']:.0f} px around, {group['inner']:.0f} px inside  {group['where']}")
    counts = Counter(round(edge) for edge in edges)
    axes = [edge for edge, count in counts.items() if count >= 3]
    near = sorted({(edge, axis) for edge in counts for axis in axes if 1 < abs(edge - axis) <= 6 and counts[edge] < counts[axis]})
    for edge, axis in near[:12]:
        print(f"  NEARLY ALIGNED: {counts[edge]} left edge(s) at {edge} px, {counts[axis]} at {axis} px")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file")
    parser.add_argument("--tolerance", type=float, default=0.01, help="share of the frame (default 0.01)")
    chosen = parser.add_mutually_exclusive_group()
    chosen.add_argument("--family", choices=sorted(FAMILIES), help="the proportion this page is meant to follow")
    chosen.add_argument("--ratio", help="the ratio this page is meant to follow, for example 2:3:5")
    options = parser.parse_args()
    positions = dict.fromkeys(FAMILIES[options.family], "") if options.family else None
    if options.ratio:
        try:
            positions = places(parse(options.ratio))
        except ValueError as error:
            parser.error(str(error))
    with open(options.file, encoding="utf-8") as handle:
        data = json.load(handle)
    if isinstance(data, str):  # a browser tool may quote the JSON a second time
        data = json.loads(data)

    gaps = data.get("gaps", [])
    print("SPACING")
    if gaps:
        shares = {name: sum(map(test, gaps)) / len(gaps) for name, test in SPACING.items()}
        name = max(shares, key=shares.get)
        outside = sorted({round(gap, 2) for gap in gaps if not SPACING[name](gap)})
        print(f"  {shares[name]:.0%} of {len(gaps)} gaps are in the {name} set (aim for 95%)")
        if outside:
            print("  outside it:", ", ".join(f"{gap:g}" for gap in outside[:20]))
    else:
        print("  no gaps given")

    print("TYPE")
    sizes = sorted(set(data.get("sizes", [])))
    print(f"  {len(sizes)} sizes:", ", ".join(f"{size:g}" for size in sizes))
    for small, large in zip(sizes, sizes[1:]):
        if large / small < 1.12:
            print(f"  too close to tell apart: {small:g} and {large:g} (x{large / small:.3f})")

    if "groups" in data:
        grouping(data["groups"], data.get("edges", []))

    print("CUTS")
    cuts = [cut["at"] for cut in data.get("cuts", [])]
    if not cuts:
        print("  no cuts given")
        return
    if positions:
        follow(data["cuts"], options.family or options.ratio, positions, options.tolerance)
        return
    count, family = best_family(cuts, options.tolerance)
    dice = random.Random(1)
    lucky = sum(
        best_family([dice.uniform(0.05, 0.95) for _ in cuts], options.tolerance)[0] >= count for _ in range(TRIALS)
    )
    chance = (lucky + 1) / (TRIALS + 1)
    print(f"  best family: {family}, {count} of {len(cuts)} cuts within {options.tolerance:.1%}")
    print(f"  random cuts do as well {chance:.1%} of the time")
    print("  verdict:", "deliberate system" if chance <= 0.05 and count / len(cuts) >= 0.5 else "not shown: do not claim a ratio")


if __name__ == "__main__":
    main()
