# Gestalt Reference

How the eye groups shapes, and how to apply it to a page, a poster, or a picture. Grouping is seen before proportion: if two things that belong together look separate, no ratio repairs it.

Norma holds no Gestalt rules in its code. This file completes it. The principles come from the review by Wagemans and others, *Psychological Bulletin* 138(6), 2012, 1172-1217. The numbers marked "working rule" are practical defaults of this skill, not laws.

## 1. Order of work

1. **Group:** decide what belongs together, then make it visible.
2. **Construct:** place the groups with one construction ([constructions.md](constructions.md)).
3. **Proportion:** refine sizes and positions with the ratio ([ratios.md](ratios.md)).

## 2. The principles, applied

| Principle | The eye groups | On a page | Check |
| --- | --- | --- | --- |
| Proximity | what is close | space around a group at least 1.5 times the space inside; 2 is clearer (working rule) | `audit.py`, GROUPING |
| Similarity | same colour, size, shape | one look for one role; never the same look for two roles | list the roles, then the styles |
| Common region | what shares a background or a border | use a box only when spacing is not enough | remove the box: is the group still clear? |
| Connection | what a line joins | steps, trees, timelines | the line touches both ends |
| Continuation | what follows a line or a curve | few alignment axes, exactly held | `audit.py`, NEARLY ALIGNED |
| Closure | an unfinished shape as a whole | crop an image, let a row run off the edge to show there is more | hide the label: is it still understood? |
| Figure and ground | the smaller, enclosed, symmetrical, or lower area as the object | one clear subject; the empty area has a shape too | squint, or blur the screen |
| Symmetry, parallels | mirrored or parallel edges | pairs and comparisons | equal sizes, equal gaps |
| Common fate | what moves together | animate a group as one; never move an unrelated item with it | watch at quarter speed |

Proximity depends on relative distance: the same 24 px separates or joins according to the gaps next to it. Kubovy, Holcombe and Wagemans (*Cognitive Psychology* 35, 1998, 71-98) measured this on dot patterns. So set the ratio between two spacing levels, not one value alone.

## 3. With a harmonic system

- Take the spacing levels two steps apart in the set: 8 inside, 21 around (Fibonacci), or 8 and 16, 16 and 32 (rational). Neighbours such as 13 and 16 look like a mistake.
- A heading is closer to its text than to the text before it.
- Let the main cut of the page fall between two groups, never through one.
- Give the largest area to the main group. Two equal areas say that the two things are equal.
- Similar and near is strong. If you use closeness against similarity (a red button in a grey row), do it once per screen.

## 4. In a picture

- Two outlines that just touch join by accident. Separate or overlap them.
- A subject reads faster when its outline is closed and its tone differs from the ground.
- Three spots of one colour draw a triangle: check where it points.
- A line may stop and start again. The eye continues it, so one interruption adds depth.

## 5. Check

1. Run `scripts/collect.js`, then `scripts/audit.py`. It lists groups that are not clearly apart, headings too far from their text, and left edges that nearly line up.
2. It reads stacked blocks without background. It does not read rows, colours, images, or meaning.
3. Blur or shrink the screen until the text cannot be read. Count the groups. The number should match your list from step 1 of the order of work.
