# Constructions Reference

What Norma can draw, with the geometry needed to reproduce it. A ratio only gives a number. A construction says where the lines go, how areas meet, and where to put the subject, so choose the construction before you refine the ratio.

## Contents

- 1. Choose by need
- 2. The five ways to cut a frame in three
- 3. Crossings and angles
- 4. Sorting many solutions
- 5. Diagonals, reciprocals, armatures
- 6. Constructions that make a ratio
- 7. The full Norma list
- 8. Sources

## 1. Choose by need

| Need | Construction |
| --- | --- |
| Calm page, clear reading order | parallel bands, columns |
| One main area and two supports | perpendicular (T shape) |
| Movement, poster, cover | crossed at an angle, V |
| Everything leads to one point | radiant, one-point perspective |
| Place a subject in a given frame | reciprocals, armature, rabatment |
| Many equal items | modular grid |
| A figure that turns | radial symmetry, star, spiral |
| A repeat | triangular, hexagonal, diamond grid |

One construction per frame. A second one is allowed inside a part of the first.

## 2. The five ways to cut a frame in three

Areas follow `A:B:C`. With shares `a + b + c = 1`, all five can be exact, for any ratio and any frame:

| Family | Construction | Web |
| --- | --- | --- |
| parallel | cuts at `a` and `a + b` on one axis | grid columns or rows |
| perpendicular | cut at `a`, then the rest at `b / (b + c)` on the other axis | grid with one spanning area |
| crossed | a slanted line removes `a`, a second one at a chosen angle splits the rest and ends on the first | `clip-path` |
| v | two rays from a corner | `clip-path` |
| radiant | two rays from a named point of an edge | `clip-path` |

`scripts/cuts.py` computes them, removes mirror images, and draws a sheet to compare:

```
python3 scripts/cuts.py 2:3:5 --frame 1440x900 --svg sheet.svg
python3 scripts/cuts.py 1:φ:φ² --frame 1440x900 --family perpendicular --rules --css
```

It reads `2:3:5`, `1:φ:φ²`, `1:√2:2`, `1:δ:δ²`, `1:α:α²`. Look at the sheet before choosing: exact areas do not make a good picture.

Notes for the web:

- The CSS needs a definite height as soon as rows are cut.
- With a gap, the ratio is true from the middle of one gap to the middle of the next.
- `clip-path` hides content outside the shape. Put text in an inner box that fits, and on a phone switch to a parallel cut.
- An upright cross with two parts merged gives the same three areas as the perpendicular family.

## 3. Crossings and angles

Named crossings in Norma Studio. "Side" places the point as shares of the frame. "Segment" places it as shares along each of the two lines.

| Crossing | Point | Angle |
| --- | --- | --: |
| Tertian right angle | side 1/3, 1/3 | 90° |
| Golden cross | side φ⁻¹, φ⁻² | 90° |
| Root-two tilt, and its obtuse pair | side 1/√2, 1/2 | 45°, 135° |
| Pentagonal, and its obtuse pair | segment φ⁻¹, 1/2 | 36°, 144° |
| Musical, and its obtuse pair | segment 1/3, 1/2 | 60°, 120° |

If the point and the angle are both fixed, the areas can only come near a ratio. To keep the areas exact, fix the angle and let the point move: that is what `cuts.py` does.

| Angles | Where they come from |
| --- | --- |
| 30°, 60°, 120°, 150° | equilateral triangle, hexagon, √3 |
| 45°, 90°, 135° | square and octagon, √2 and silver |
| 36°, 54°, 72°, 108°, 126°, 144° | pentagon and decagon, φ |
| 137.5° (360° / φ²) | golden angle: spreads points around a centre without lining them up |

Studio also offers 73° and 107°, with no construction stated. Measure angles in real units: an angle drawn in a square changes when the square is stretched into another frame.

## 4. Sorting many solutions

Studio uses these habits to shorten the list. They are reading habits, not laws, and Studio leaves them off by default:

1. Areas grow from left to right.
2. The largest area sits at the bottom and carries the others.
3. The longest diagonal rises to the right.
4. Mirror images count once.

Drop a habit on purpose when the subject asks for it: a large area on top gives weight and threat, a falling diagonal gives descent. In right-to-left languages, reverse the first and the third.

## 5. Diagonals, reciprocals, armatures

For a frame of long side `L`, short side `S`, and ratio `r = L / S`:

| Construction | Geometry | Gives |
| --- | --- | --- |
| Diagonals | corner to corner | the main slope; a similar frame at any size |
| Reciprocal | perpendicular to a diagonal, from another corner | meets the long side at `1 / r²` of its length: 1/2 for √2, 1/3 for √3, 1/5 for √5, φ⁻² for φ |
| Eye of the frame | foot of that perpendicular on the diagonal | a strong point at `1 / (1 + r²)` and `r² / (1 + r²)` of the diagonal |
| Rabatment | the short side folded on the long side | lines at `1 / r` and `1 − 1 / r` |
| Harmonic armature | 2 diagonals, 8 lines from the corners to the middles of the far sides, 4 lines joining the middles | 14 lines whose crossings give 1/4, 1/3, 1/2, 2/3, 3/4 |
| Whirling squares | in a φ frame, remove a square, turn, repeat | a chain of φ frames around one point |

The armature works in any frame, because it depends on halves and thirds only. Quarter lines in place of the 8 corner lines are not an armature: they lose the thirds. The "golden triangle" of photographers is one diagonal and its two reciprocals: the right angle matters, not a fixed 0.382. The reciprocal depends on the format, so it is the best one when the format itself was chosen.

Use: main masses along one diagonal, a limit on a reciprocal or a rabatment line, the subject on a crossing. Two or three lines in use are enough.

## 6. Constructions that make a ratio

| Start | Move | Result |
| --- | --- | --- |
| Square | swing its diagonal onto the base | √2 |
| √2 frame | swing its diagonal | √3, then √4, √5 |
| Square | from the middle of a side, swing the line to the opposite corner | φ |
| Two circles, each through the other's centre | height against width of the shared shape | √3 |
| Regular pentagon | diagonal against side | φ |
| Regular octagon | width against side | 1 + √2 |
| Square with a √5 reciprocal | place side by side | 1 + 1/√5 |
| √3 excess | `(√3 + 1) / 2` | 1.366 |

## 7. The full Norma list

91 constructions. "Reference" entries help to look or to draw; they do not cut a frame.

- **Basic Drawing (3):** square, rectangular, custom grid.
- **Composition (8):** rule of thirds, golden ratio, golden spiral, golden triangle, diagonal method, centre cross, fifths, quadrant.
- **Dynamic & Harmonic (16):** armature, rabatment, rising and falling diagonal, reciprocal lines, √2, √3, √4, √5, φ, whirling φ, 3:2, √3 excess, square + √5 reciprocal, golden compound (φ²), freeform dynamic symmetry.
- **Symmetry (2):** bilateral, radial in 8.
- **Specialty grids (7):** triangular, hexagonal, radial, dot, diamond, polar spiral, cross-hair.
- **Typography & Layout (6):** column, modular, baseline, manuscript, hierarchical, 8/4 spacing.
- **Poster / Design Templates (10):** comic, storyboard, logo, icon, 12-column web, mobile app, poster and editorial, social safe area, 6 × 6, 96 × 96.
- **Architecture (3):** structural grid, Modulor, tartan grid.
- **Constructive geometry (20):** circle lattices (Seed, Egg, Flower of Life, nineteen circles, Metatron's Cube), vesica piscis, hexagram, pentagram, 8- and 12-point stars, enneagram, nested triangles, Merkaba, Tree of Life, three circles, Borromean rings, torus field, concentric circles, yin-yang, Platonic solids. Use the geometry; make no claim about the symbol's meaning or effect.
- **Perspective (8, reference):** 1, 2, 3 and 5 points, isometric, dimetric, trimetric, anamorphic.
- **Artist guides (8, reference):** fixed measure, proportional transfer, diagonal cell, cross-diagonal, face, Loomis head, figure, mural scaling.

## 8. Sources

- Names, order, and categories of 82 entries: [Grid Maker Pro](https://gridmakerpro.com/) by Sujith Puthran, [public catalogue](https://gridmakerpro.com/api/overlays.json), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Norma regrouped the categories, renamed three entries (nested triangles, nineteen circles, three circles), and added nine. This file shortens the names.
- Freeform dynamic symmetry and the 6 × 6 and 96 × 96 poster grids: described by [Rare Candy](https://rarecandy.nl/dynamic-symmetry-grid-generator/), Abel van Erkel.

Only the catalogue names come from these sources. The geometry in this skill is written independently.
