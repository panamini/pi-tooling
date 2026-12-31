# Web Reference

How to build a page on a chosen proportion and check that the browser really follows it.

## Contents

- 1. Choose, then follow
- 2. Columns that land on the proportion
- 3. When the proportion gives way
- 4. Images on a grid point
- 5. Type and spacing
- 6. Check in the browser

## 1. Choose, then follow

On a page you design, a proportion is a decision, not a discovery. It needs no proof: pick one, use it everywhere it helps, and measure that it is followed. The chance test is only for reading a page or picture made by someone else.

| Proportion | Good for |
| --- | --- |
| Thirds (1 : 2) | text beside an image, sidebar and content, simple and robust |
| Golden (0.382 : 0.618) | a calmer lead column, editorial and portfolio pages |
| √2 (0.293 : 0.707) | a narrow rail beside a dominant work area |
| Halves and quarters | comparisons, cards, dashboards |
| 1:2:3, 2:3:4, 3:4:5 | three areas with a gentle, regular growth |
| 2:3:5, 3:5:8, 5:8:13 (Fibonacci) | three areas where the last one clearly leads |
| 1:φ:φ² | the same movement as Fibonacci, exact; the largest is half of the whole |
| 1:√2:2, 1:δ:δ² | stronger contrast, posters and covers |
| 1:2:4, 1:3:9 | one dominant area, two small supports |

The full list is in [ratios.md](ratios.md), section 8. For three areas, `scripts/cuts.py` gives the possible layouts and their CSS ([constructions.md](constructions.md), section 2).

One proportion for the main columns of a page. Repeat it at another level (hero, image crop) before you add a second one.

## 2. Columns that land on the proportion

With `1fr 2fr`, the gap is removed before the split, so the middle of the gap misses the third by one sixth of the gap. Take half the gap from the fixed column instead, and the middle lands exactly:

```css
:root { --p: calc(1 / 3); } /* golden: 0.382, root two: 0.293 */

.page {
  container-type: inline-size;
  width: min(100% - 2 * var(--s-3), 72rem);
  margin-inline: auto;
}
.split { --gap: var(--s-4); display: grid; gap: var(--gap); }

@container (min-width: 48rem) {
  .split { grid-template-columns: calc(100% * var(--p) - var(--gap) / 2) minmax(0, 1fr); }
  .split.flip { grid-template-columns: minmax(0, 1fr) calc(100% * var(--p) - var(--gap) / 2); }
}
```

- Measure against the container, not the window, so the proportion survives a maximum width.
- `minmax(0, 1fr)` stops a long word or a wide image from pushing the cut away.
- The same `--p` can set a hero: `grid-template-rows: calc(100% * var(--p) - var(--gap) / 2) minmax(0, 1fr)` with a definite height.

## 3. When the proportion gives way

- Stack the columns as soon as the narrow one falls under about 16 to 20rem. On a phone, the proportion moves to image shapes, type steps, and spacing.
- Keep running text between about 45 and 75 characters. If the wide column is longer, limit the text, not the column.
- Never fix the height of a block that holds text. Use `min-height`, so larger text can grow.

## 4. Images on a grid point

Give the image a shape from the system (`aspect-ratio: 3 / 2`, `1.618`, `4 / 5`) with `object-fit: cover`. The shape also reserves its space, so nothing jumps while it loads.

`object-position: 33%` does not put the subject on the third. It aligns the 33% point of the image with the 33% point of the box. To place a subject at share `s` of the image on share `p` of a box of width `B`, with a displayed image width `W`:

```
position = (p × B − s × W) / (B − W)     when W > B; keep the result between 0% and 100%
```

A result outside that range means the image has too little room on that side: choose another point or a wider image. The same formula works for heights.

## 5. Type and spacing

```css
:root {
  --s-1: .5rem; --s-2: 1rem; --s-3: 1.5rem; --s-4: 2rem; --s-6: 4rem; /* one set, everywhere */
  --t-body: 1.0625rem;
  --t-lead: 1.3125rem;                              /* ≈ 5:4 */
  --t-title: clamp(1.75rem, 1.2rem + 2.2vw, 2.75rem);
  --t-hero: clamp(2.25rem, 1.3rem + 4vw, 4.5rem);
}
```

- Use `rem` for type and spacing so the reader's text size is respected. A `clamp()` needs a `rem` part in the middle value, or zoom stops working well.
- A fluid size passes through values between two steps. Check the ratio at the two ends, not at every width.
- Components keep touch targets of 44 px or more even when the spacing set suggests less.

## 6. Check in the browser

1. Evaluate `scripts/collect.js` in the page at 1440, 1024, and 390 px wide. Save each result.
2. Run `python3 scripts/audit.py measurements.json --family thirds` (or `golden`, `root two`, `root three`, `silver`, `quarters`), or give any ratio: `--ratio 2:3:5`, `--ratio 1:φ:φ²`, `--ratio 1:√2:2`.
3. Each cut shows its target and its error in pixels. Fix those marked `OFF`, or write down why they differ: a card grid or a form may have a good reason.
4. The GROUPING part lists groups that are not clearly apart and edges that nearly line up ([gestalt.md](gestalt.md)).
5. No cuts at 390 px is normal when the columns are stacked. Check spacing, type, and overflow there.

The script reads grids and flex rows wider than half the page. It does not read margins, canvas, or SVG, and it cannot tell whether the page is good: look at it as well.
