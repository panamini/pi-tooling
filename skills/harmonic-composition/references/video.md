# Video Reference

Film and video formats, and how to compose a moving picture: vector animation (SVG, canvas, code), motion design, storyboards, generated shots.

> **Status: to test and improve.** The format sizes and the safe areas were checked. The advice on movement, motion design, and vector video has not yet been tried on a finished video. Treat its numbers as starting points, and correct this file after real use.

## Contents

- 1. Formats
- 2. Safe areas
- 3. Compose the frame
- 4. Compose the movement
- 5. From one shot to the next
- 6. Vector video made with code
- 7. Check
- 8. Motion design

## 1. Formats

| Ratio | Name | Pixels | Close to |
| --: | --- | --- | --- |
| 1.33 | silent film, old television | 1440 × 1080 | 4:3, exact |
| 1.375 | Academy | 1486 × 1080 | 11:8, exact |
| 1.43 | IMAX film | 1544 × 1080 | √2, +1.1% |
| 1.66 | European widescreen | 1792 × 1080 | 5:3 |
| 1.78 | HD, UHD | 1920 × 1080, 3840 × 2160 | 16:9 = (4:3)², exact |
| 1.85 | cinema flat | 1998 × 1080, 3996 × 2160 (DCI) | no named ratio |
| 1.90 | full DCI container, digital IMAX | 2048 × 1080, 4096 × 2160 | no named ratio |
| 2.00 | Univisium, many series | 2160 × 1080 | 2:1, exact |
| 2.20 | 70 mm | 2376 × 1080 | √5, −1.6% |
| 2.39 | cinema scope | 2048 × 858, 4096 × 1716 (DCI) | silver 2.414, −1% |
| 2.76 | Ultra Panavision | 2980 × 1080 | no named ratio |
| 0.5625 | vertical video | 1080 × 1920 | 9:16, exact |
| 0.8, 1 | feed | 1080 × 1350, 1080 × 1080 | 4:5, 1:1, exact |

- Scope inside a 16:9 file: a picture of 1920 × 804, with bars of 138 px above and below. Flat inside 16:9: 1920 × 1038, bars of 21 px.
- Use even pixel sizes. Common encoders refuse odd ones.
- A film format is a delivery choice. "Close to" is not a reason to call 2.39 a silver frame.
- Compose inside the picture, not inside the file: bars do not count.

## 2. Safe areas

- Television and general delivery: keep action inside the central 93% and text inside the central 90% of width and height (SMPTE ST 2046-1).
- Vertical video: the app covers the bottom and the right side with its own buttons. The zone changes with each app, so check its current guide. Without one, keep text out of the bottom quarter and the right eighth (working rule).
- Picture edges can carry form. Only meaning has to stay inside.

## 3. Compose the frame

1. Fix the format, then choose one construction ([constructions.md](constructions.md)). `scripts/cuts.py 2:3:5 --frame 1920x804 --svg sheet.svg` works for any format.
2. Wide frames (2.20 and more): the two rabatment lines sit near 0.42 and 0.58 for 2.39. Use one to place the subject and let the rest be space, or balance two masses across them.
3. Vertical frames: stack. Rows work better than columns, and one diagonal gives depth.
4. Give a face or a moving object more room in front than behind, unless the scene wants it trapped.
5. Moving to another format means composing again: keep the construction and the shares, not the crop.

## 4. Compose the movement

- **First and last positions are compositions.** Both must hold as still pictures. The path between them follows a line of the construction: a diagonal, an arc, an axis.
- **One main movement at a time.** The rest is still, or slower and smaller.
- **Common fate:** what belongs together moves together. Offset the items of one group by a small constant delay.
- **Movement attracts more than size or colour.** Never move a secondary element while text must be read.
- **Durations** can share one set, like spacing: 3, 5, 8, 13, 21, 34, 55 frames, or multiples of 4. This is a way to stay consistent, not a law. Count in frames, then divide by the frame rate.
- **Hold.** Leave text on screen long enough to read it aloud twice at a normal pace (working rule). Let the final composition rest before the cut.
- Nothing flashes more than three times in one second (WCAG 2.3.1).

## 5. From one shot to the next

- Note where the eye is at the end of a shot. Start the next one with the subject near that point, or far from it on purpose.
- Change the size or the angle clearly. Two nearly equal framings look like a mistake.
- Keep the camera on one side of the line between two characters, so each keeps looking the same way.
- Repeat one construction across a sequence, and break it at the important moment.

## 6. Vector video made with code

- One `viewBox` with the picture's ratio. Write positions as shares of the frame, and compute the pixels in one place.
- Make each frame a function of time: `draw(t)` gives the same picture every time. No random value without a fixed seed, no dependence on real time. Then any frame can be rendered, checked, and corrected alone.
- Scale strokes on purpose: `vector-effect: non-scaling-stroke` keeps them constant during a zoom.
- Keep the construction lines as a layer that can be switched on for checks and is off in the export.
- Convert text to paths or embed the font, or it may change on another machine.
- Export numbered images, then encode, for example:

```
ffmpeg -framerate 24 -i frame-%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart out.mp4
```

## 7. Check

1. Render the first, middle, and last frame of each shot, and look at them with and without the construction lines.
2. Put them side by side as a sheet. Follow the subject from one frame to the next: jumps must be intended.
3. Shrink the sheet to a small size. The subject of each picture must still be clear.
4. Read the file's real size, frame rate, and duration with `ffprobe`.
5. Watch it once at normal speed. Still frames do not show rhythm. If you cannot watch video, look at one frame in every three around each movement, and say that the rhythm was not watched.

## 8. Motion design

For titles, logos, explainers, loops, and animated posters. Design the final still first, then decide how each part gets there.

**Order.** List the parts by importance. The main one arrives first or last, never in the middle. Give each part one reason to move: to appear, to explain, to link, or to leave.

**Easing.**

| Movement | Curve | Working rule |
| --- | --- | --- |
| Enters | fast, then slows down | 8 to 21 frames at 24 fps |
| Leaves | slow, then speeds up | shorter than the entrance |
| Moves inside the frame | slows at both ends | longer when the path is longer |
| Rotates or scrolls without end | constant | must loop with no jump |

- Use one curve family for the whole piece. An overshoot belongs to playful subjects, once, on the main part.
- Large areas move slower than small ones over the same distance, or they feel weightless.

**Cascade.** Delay the items of a group by 2 or 3 frames each, in reading order or outward from the centre of the construction. Keep the whole cascade under about 20 frames, whatever the number of items.

**Geometry that moves.**

- Move a cut from one share to another: the areas change while the frame stays full. With `scripts/cuts.py`, choose two layouts with the same letters and interpolate between them. Interpolate the positions of the lines, then rebuild the shapes, so no gap opens.
- Rotate around a crossing of the construction, not around the centre of the object by default.
- Scale by the ratio of the system (×1.5, ×√2, ×φ), so each step belongs to the same series.
- Reveal with a mask whose edge follows a construction line.

**Type.** Animate words or lines before letters. Letter by letter suits a short title only. Keep the final letter spacing and baseline exact, and never distort letters by scaling one axis.

**Loop.** The last frame leads to the first without repeating it: for `N` frames, use `t = i / N`, with `i` from 0 to `N - 1`. Every period must fit a whole number of times in the loop.

**Rest.** Something must stay still for the movement to be seen. On the web, respect `prefers-reduced-motion`: show the final still.
