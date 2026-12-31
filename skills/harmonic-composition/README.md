# Harmonic Composition

A portable Agent Skill by Norma for composing interfaces, pages, HUDs, and frames with measurable proportions.

It gives Codex, Claude Code, and other Agent Skills-compatible tools a practical workflow for:

- choosing a frame and one governing proportional family;
- choosing a construction: parallel, perpendicular, crossed, V or radiant cuts, reciprocals, armatures;
- grouping content with Gestalt principles before refining proportions;
- deriving positions, grids, type scales, and spacing tokens;
- separating exact, strong, approximate, and speculative readings;
- building web pages on any ratio, and measuring in the browser that they follow it;
- film and video formats, motion design, and vector video (new, to test and improve);
- reading or correcting a photo or a painting without false matches;
- verifying the rendered result for legibility and platform constraints.

## Install

Copy the `skills/harmonic-composition` directory into the skill directory used by your agent.

### Codex

~~~bash
mkdir -p ~/.codex/skills
git clone --depth 1 https://github.com/panamini/pi-tooling.git /tmp/pi-tooling
cp -R /tmp/pi-tooling/skills/harmonic-composition ~/.codex/skills/
~~~

### Claude Code

~~~bash
mkdir -p .claude/skills
git clone --depth 1 https://github.com/panamini/pi-tooling.git /tmp/pi-tooling
cp -R /tmp/pi-tooling/skills/harmonic-composition .claude/skills/
~~~

The folder follows the open Agent Skills shape: one `SKILL.md` plus optional `references/` and `scripts/` files. Read the source before enabling it in a project.

## Scripts

They need Python 3 and nothing else. Run them from the skill directory.

~~~bash
# Every exact way to cut a frame in three areas, as a sheet to look at and as CSS
python3 scripts/cuts.py 2:3:5 --frame 1440x900 --svg sheet.svg --css

# Check a page: evaluate scripts/collect.js in the browser, save its result, then
python3 scripts/audit.py measurements.json --ratio 1:φ:φ²
~~~

## Example prompts

- “Use harmonic composition to audit this landing page’s proportions.”
- “Build this dashboard with one rational grid and verify the rendered spacing.”
- “Cut this poster in three areas that follow 2:3:5 and show me the options.”
- “Derive a type scale and spacing tokens for this editorial interface.”
- “Show which ratios are exact, approximate, or speculative in this layout.”

## Scope

This skill provides design reasoning and implementation guidance. It does not claim that a ratio guarantees beauty, and it never overrides legibility, safe areas, accessibility, content hierarchy, or platform rules.

## Sources

The construction list uses names and categories from the [Grid Maker Pro](https://gridmakerpro.com/) catalogue by Sujith Puthran ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), adapted. Details in `references/constructions.md`, section 8.

## License

The files in this directory are available under the [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0), except the catalogue names credited above, which keep their own license.

Noncommercial study, teaching, research, and personal use are permitted under that license. Any commercial use requires a separate written license from the rights holder.

This license applies only to this skill directory; other resources in `pi-tooling` retain their own licenses.
