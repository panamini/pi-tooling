# Reading and Making Reference

How to look for proportions in an existing image or object, how to generate compositions from one ratio, and how to hand the result to a painter, a printer, or a textile maker.

## Contents

- 1. Reading without fooling yourself
- 2. One ratio, several systems
- 3. Turning a composition into work
- 4. Seamless repeats
- 5. Making a proportion tangible
- 6. Correcting a picture

## 1. Reading without fooling yourself

With ten named positions and a 1% tolerance, about 22% of random cuts land on one of them. A match alone proves nothing, so always compare it with chance.

1. Measure first: list the strong straight edges as shares of the width and height, before you think of any ratio.
2. Fix the candidates and the tolerance before comparing. Adding a ratio afterwards makes a match easier.
3. Take the best match over all candidates.
4. Repeat steps 2 and 3 on the same edges moved at random, at least 300 times. Count how often chance does as well.
5. At 5% or less, name the proportion and show where it sits. Up to 10%, call it possible. Above that, say that no ratio stands out.

Test the reader on images whose answer you know: a golden cut, thirds, a clear structure with no harmony, and noise. It must find the first two and stay silent on the last two. A reader that never answers wrongly but misses the first two is not finished. Do not print an error rate that you have not measured on fresh images.

Proposing a crop is weaker evidence still. When the frame may move and change size, a rule can nearly always be satisfied: in one test of our own crop rules, 93 to 100% of random scenes had a "successful" crop. Offer a crop as another possibility, never as proof that it is better.

A drawn overlay is not evidence: a spiral or armature with enough lines touches something in every picture. A match also says nothing about what the author intended; that needs a source.

## 2. One ratio, several systems

A single ratio `r` can drive systems that look unrelated, which is the fastest way to explore:

- **Division:** cut a side at `r / (1 + r)`, then cut the larger part again, turning each time.
- **Whirl:** in a frame of ratio `r`, remove the reciprocal rectangle again and again.
- **Rays:** diagonals and their perpendiculars from the corners; crossings become new anchors.
- **Rings or steps:** sizes `1, r, r², r³`.

Keep `r` continuous and mark the known values along the way (3:2, √2, φ and others). People then find a harmony by moving, instead of choosing a name in a list. State the family once it is reached, not before.

Implementation notes:

- Store shares of the frame, not pixels, and compute every size from them.
- Stop cutting before the pieces fall under a visible minimum; slivers read as mistakes.
- If two parts of a program replay the same cuts at different scales, use tolerances relative to the size of the shape. Fixed tolerances accept a cut at one scale and refuse it at the other.

## 3. Turning a composition into work

- **Painter:** give the width once, then each line as the distance of both ends from the left and the top edges, rounded to 1 mm. The sheet must be enough without the screen.
- **Architect:** give the module, the counts, and the leftover. Openings and joints take real thickness, so say whether a line is an axis or an edge.
- **Web or product:** give tokens (`fr`, `cqw`, `rem`), then the breakpoint where the system gives way to reading.
- **Photographer:** give the guide as a share of the frame, so it survives a crop.

Check any sheet by recomputing a few numbers from the drawing itself, not from the code that printed them.

## 4. Seamless repeats

- A mirrored tile (`there and back` on both axes) has continuous edges by construction. A plain repeat has them only if opposite edges match.
- A half-drop shifts every second column by half a tile. Its left and right edges must match after that shift.
- For SVG, draw the neighbouring copies explicitly and clip. Pattern fills often show hairlines at tile borders.
- Verify on the exported file: tile it 3 × 3, then compare the pixel columns and rows on each side of every join.

## 5. Making a proportion tangible

A proportion is learned faster through a physical action than through a number:

- **Fold:** an edge brought onto another gives a half, a corner brought onto an edge gives a square (the rabatment), and further folds give thirds or φ.
- **Tune:** two lengths in ratio 3:2 sound a fifth, 4:3 a fourth. φ and √2 are not simple intervals; do not present them as consonances.
- **Travel:** put the ratio of one axis on `x`, the other on `y`, and move through all the versions.

Give the name after the discovery, next to the place where it happened.

## 6. Correcting a picture

For a painting, a photo, or a shot that already has a subject, work in this order. Proportion comes last, because it places well what is already clear.

1. **Ask what bothers the author and what must not move.** Lock those elements.
2. **Contacts:** find outlines that just touch, or that line up by accident (an umbrella edge on a lamp post). They flatten depth. Separate them or overlap them clearly.
3. **Separation:** see what divides the frame and what each side holds. A post in the middle can be right when it separates an empty side from a full one.
4. **Balance:** weigh masses like a steelyard. A small, isolated element far from the centre can balance a large one near it (Henry Rankin Poore, *Pictorial Composition*, 1903, chapter III).
5. **Proportion:** only now move lines to a grid or a named position, by the smallest useful distance.

Give at most three corrections. For each: what moves, by how many centimetres, why, and a before and after. Drop any correction too small to see. "Change nothing" is a valid answer.

Limits to state when they matter:

- The rule of thirds is a useful placement to choose, not proof that a picture is good. Amirshahi and others (*Art & Perception* 2, 2014, 163-182) conclude that it "seems to play only a minor, if any, role" in large sets of good photographs and paintings.
- Do not turn a few works into "the rule of" an artist. Write "after this painting", name it, and separate what was measured from what is your reading.
- Say what is visible ("the head is on a crossing"), not that the picture is harmonious.

In a tool, the line stays under the finger, a placed line can be moved, tilted, or removed, and the picture stays visible during the gesture.
