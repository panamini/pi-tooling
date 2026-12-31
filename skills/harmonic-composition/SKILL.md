---
name: harmonic-composition
description: Compose interfaces, pages, HUDs, and frames with harmonic proportions — formats, modular and Lucas/Fibonacci grids, position tokens, type scales, and spacing derived from φ, root rectangles, musical intervals, Poussin and Bosshard formats, classical page canons, geometric constructions (parallel, perpendicular, crossed, V and radiant cuts, reciprocals, armatures) and Gestalt grouping. Use for frontend or native UI layout (HTML/CSS, SwiftUI, UIKit), typographic scales, grid systems, poster, editorial, film or video formats, composing motion design, vector animation and shots, auditing an existing layout's proportions, reading or correcting the composition of a photo, painting, shot or object, generating compositions or repeats from one ratio, or documenting why a layout is built the way it is. Do not use for pure color or brand-voice work, for imposing a ratio against legibility or platform rules, or for numerology claims about beauty.
---

# Harmonic Composition

Build layouts whose proportions are chosen, named, and verifiable — never decorative numerology. A harmonic system is a small set of related ratios that governs frame, position, type, and spacing, so every measurement has a reason and the whole reads as one instrument.

Respond in the user's language. Keep ratio names, tokens, and code identifiers unchanged.

## Load only the reference needed

- Ratio families, constants, Poussin and Bosshard formats, surface presets, positions, angles, statuses: [references/ratios.md](references/ratios.md)
- Where the lines go: the five ways to cut a frame in three, crossings and angles, reciprocals, armatures, the 91 Norma constructions: [references/constructions.md](references/constructions.md)
- What the eye groups (proximity, similarity, continuation, figure and ground) and how to check it: [references/gestalt.md](references/gestalt.md)
- Grids and canons (Müller-Brockmann, Van de Graaf/Tschichold, root rectangles, dynamic symmetry, Modulor, Lucas/Fibonacci integer grids, screen grids): [references/grids-and-canons.md](references/grids-and-canons.md)
- Type scales and spacing (modular scales, double-stranded scales, platform text styles, baseline, figures): [references/type-and-spacing.md](references/type-and-spacing.md)
- Implementation and verification (CSS, SwiftUI, guides overlay, tolerance checks, worked SOLAR example): [references/recipes.md](references/recipes.md)
- Building and checking a web page on a chosen proportion (thirds, golden, √2): any ratio of two or three parts, columns, breakpoints, images, type: [references/web.md](references/web.md)
- Film and video formats, safe areas, composing movement, motion design (easing, cascades, moving cuts, loops), vector video made with code: [references/video.md](references/video.md)
- Reading a photo or artwork without false matches, correcting a painting or photo, one ratio driving several systems, sheets for painters, seamless repeats: [references/reading-and-making.md](references/reading-and-making.md)

Do not load every reference by default.

## Principles

1. **Legibility and platform rules win.** Safe areas, minimum hit targets (44 pt on iOS, 48 dp on Android), Dynamic Type, contrast, and readable line lengths are constraints, not inputs to negotiate with a ratio.
2. **One governing family, at most one secondary.** For example golden (positions) plus 5:4 (strong type steps). Mixing many families produces noise that only looks systematic.
3. **Separate levels.** A number means different things as a frame ratio, a surface split, a position, an angle, or a type step. Always state the level.
4. **Name the status and confidence of every ratio.** `exact`, `strong`, `approximate`, `speculative`. A `speculative` reading never becomes a constraint. Never force a ratio to make a layout look justified.
5. **Integers carry ratios.** Prefer module counts whose integer positions approximate the target (Lucas 4·7·11·18, Fibonacci 5·8·13·21) over fractional coordinates.
6. **Content decides placement.** A harmonic line that puts text over the essential image is wrong even if exact. Example: in SOLAR, the horizon sits near the middle so every HUD word rests on the sea and never covers the sky.
7. **Verify on the rendered artifact.** Overlay guides, measure positions and ratios against the target with a stated tolerance, then check legibility at the largest text size.
8. **Designing: follow. Reading: prove.** In a layout you design, thirds or any other proportion is a choice: apply it consistently and measure that the rendered page follows it. In a picture or page made by someone else, a match must beat chance: with ten named positions and a 1% tolerance, about one random cut in five lands on a named position. Report a proportion only when it does better than random cuts.
9. **Clear first, then proportion.** In a picture, resolve accidental contacts, separation, and balance before moving anything to a ratio. Changing nothing is a valid result.

10. **Group, construct, then refine.** Grouping is seen first, a construction places the groups, and the ratio only sets the exact sizes. Golden is one family among many: choose from the whole list in ratios.md, by need.

## Workflow

1. **Frame:** identify the real frame (device viewport and safe areas, card, poster, film or video format). Record its ratio and orientation.
2. **Family:** choose the governing family from the content's character (calm and classical → 3:2, √2, golden; bridging √2 and √3, or stepping by half fifths → α = √6/2; dense and rational → 4:3, 5:4 modules; instrument or scientific → golden positions on an integer grid).
3. **Construction:** choose how the frame is cut. For three areas, run `scripts/cuts.py <ratio> --frame <w>x<h> --svg sheet.svg`, look at the sheet, and keep one.
4. **Positions:** pick a module count and the few position tokens the layout needs (for example 2, 4, 7, 11 of 18). Assign each token a role.
5. **Type:** derive a short scale (5–9 sizes) from the body size with the family's ratios; map it to platform text styles so accessibility scaling keeps working.
6. **Spacing:** choose one spacing set (Fibonacci 2·3·5·8·13·21·34 or 4/8 multiples) and use it for every gap, with clearly more space around a group than inside it.
7. **Verify:** run `scripts/collect.js` on the rendered page and `scripts/audit.py --family <chosen>` or `--ratio 2:3:5` on its result, fix what is outside the system, and run it again. Then guides overlay, ratio deviation table, and legibility gates (contrast, largest text size, safe areas, hit targets). A system that exists only in the token file is not done.
8. **Document:** list every token with its value, level, ratio reading, status, and confidence, so the system survives later edits.

## Output

When proposing or auditing a system, give:

- a token table: token · value · level · ratio reading · status/confidence · role;
- the relations that justify the system (for example `7/18 ≈ φ⁻²`, `74:59 ≈ 5:4`), with deviations;
- what is deliberately not harmonic and why (platform minimums, safe areas, optical corrections);
- implementation tokens for the target stack and a verification method.

Stop at the system the user asked for; do not redesign unrelated screens.
