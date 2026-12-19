# Visual Design Vocabulary

"Make it look better" is the most common and least useful design instruction. People can react strongly to a design without being able to say why. The job is to turn the reaction into specific, adjustable properties.

## Contents
- Decoding the complaint
- Core concepts
- Color
- Typography
- Spacing and layout
- Style directions
- Questions that pin down taste

## Decoding the complaint

| They say | Often means | Levers |
|---|---|---|
| "looks cheap" / "amateur" | Inconsistent spacing, default fonts, too many colors, weak hierarchy | **Design system** (consistent tokens), refined **typography**, restrained **color palette**, generous **whitespace** |
| "looks messy" / "cluttered" | Too much competing for attention | **Visual hierarchy**, **grouping** (proximity), **whitespace**, **progressive disclosure** |
| "boring" / "flat" | No contrast or depth | **Contrast** (size/weight/color), **depth** (shadow, layering), accent color, imagery, motion |
| "too busy" | Too many elements or colors | Reduce to one primary action per screen, limit palette |
| "feels old / outdated" | Dated styles | Updated type, rounded shapes, softer shadows, current spacing norms; ask for references |
| "doesn't feel premium" | Lack of polish and restraint | Fewer colors, high-quality type, consistent alignment, subtle motion, careful details |
| "hard to read" | Low contrast, small or tight text | **Color contrast**, **font size**, **line height**, **line length** |
| "doesn't pop" | Weak emphasis | **Visual hierarchy**, **accent color** for the key action, larger scale difference |
| "I want it to feel like [Apple / Notion / Stripe / a game]" | A reference style | Extract concrete traits: type, spacing density, corner radius, color, motion; don't copy branding or assets |

## Core concepts

- **Visual hierarchy**: guiding the eye so the most important thing is noticed first, through size, weight, color, position, and space.
- **Contrast**: differences that make things stand out or be readable.
- **Alignment and grid**: consistent edges and columns; the main source of "looks organized".
- **Proximity / grouping**: related things sit close together; unrelated things sit apart.
- **Whitespace (negative space)**: empty space that gives breathing room; usually what makes designs look expensive.
- **Consistency**: same thing looks and behaves the same everywhere.
- **Design tokens / design system**: a small fixed set of colors, font sizes, spacing, and component styles reused everywhere.
- **Affordance**: how clearly something looks like what it does (a button looks pressable).

## Color

- **Palette structure**: one **primary** color, a neutral scale (greys), and a few **semantic colors** (success, warning, error). Fewer is better.
- **60-30-10 rule**: rough balance of dominant, secondary, and accent color.
- **Accent color**: reserved for the main action and key highlights.
- **Dark mode**: a second palette, not just inverted colors; check contrast again.
- **Contrast ratio**: aim for readable text (WCAG AA: 4.5:1 for normal text).
- **Color mood**: warm (friendly, energetic), cool (calm, trustworthy), high-saturation (playful), muted (sophisticated).

## Typography

- **Typeface pairing**: usually one or two families; one for headings, one for body, or just one well-chosen family.
- **Type scale**: a consistent set of sizes (e.g., 14/16/20/24/32) instead of arbitrary ones.
- **Weight and size contrast** to create hierarchy.
- **Line height (leading)**: roughly 1.4 to 1.6 for body text.
- **Line length (measure)**: about 50 to 75 characters per line is comfortable.
- **Avoid**: more than two typefaces, tiny text, all-caps paragraphs.

## Spacing and layout

- **Spacing scale**: consistent steps (e.g., multiples of 4 or 8 px) instead of ad hoc gaps.
- **Padding vs margin**: space inside vs outside elements.
- **Density**: compact (power users, data-heavy) vs spacious (marketing, consumer).
- **Corner radius, borders, shadows (elevation)**: small choices that set the personality; keep them consistent.
- **Responsive behavior**: see ui-interaction.md.

## Style directions

When people name a style, translate it into traits:

- **Minimal**: lots of whitespace, few colors, restrained type, little decoration.
- **Glassmorphism**: translucent blurred panels over colorful backgrounds.
- **Neumorphism**: soft extruded shapes (poor accessibility; use sparingly).
- **Brutalist**: raw, bold type, high contrast, unconventional layout.
- **Playful**: rounded shapes, saturated color, friendly illustration, bouncy motion.
- **Corporate / trustworthy**: conservative palette, clear hierarchy, plenty of structure.
- **Retro / pixel / skeuomorphic**: nostalgic or real-material imitation.

## Questions that pin down taste

People react better than they describe. Use references and choices.

- "Can you name one app or site whose look you love, and one you hate?"
- "Which of these three directions feels closest: calm and minimal, bold and colorful, or sleek and dark?"
- "Is it more that it's *hard to use*, or that it doesn't *look* the way you picture?"
- "Who is this for, and what should they feel when they open it?"

## Questions a professional asks

- Who is this for, and what should they feel when they open it?
- What is the one thing the viewer should notice first on each screen?
- Is there one product or site whose look you love, and one you dislike?
- Is the problem that it's hard to use, or that it doesn't look the way you picture?

## How to verify

Mechanical: text contrast ratios (about 4.5:1 for body text), consistent spacing and type scales, no clipped text at small widths. Human: taste is the person's call; show two or three directions and let them react.
