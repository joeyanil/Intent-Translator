# Motion Graphics Vocabulary

For animated text, shapes, UI mockups, explainers, promos, kinetic typography, lyric videos, and 2D/3D animated graphics. For general easing, spring, and game-feel terms, also see `motion-and-game-feel.md`. This file adds the motion-design layer and the video-specific workflow.

## Contents
- Decoding the complaint
- The named moves
- Emotion to motion
- Timing numbers
- Choreography of multi-element scenes
- Looks and style directions
- Layout, safe areas, and text
- Animation styles and techniques
- Production concepts
- Questions that pin down a motion piece

## Decoding the complaint

| They say | Often means | Term and plain explanation |
|---|---|---|
| "it looks like a PowerPoint" | Linear motion, everything at once, no polish | **Easing** (never linear for UI and camera), **stagger**, **anticipation and follow-through**, **hold beats** |
| "everything moves at once, it's chaos" | No hierarchy of motion | **Choreography**: one hero element leads, others support; common direction; **staging** |
| "feels cheap / stiff" | No overshoot, no secondary motion, flat | **Spring physics**, **secondary action**, **depth**, **grain** |
| "too much going on" | Too many effects | **Restraint**: one primary action per beat; ambient motion only at the edges |
| "make it feel premium" | Slow, precise, restrained | Fewer colors, calm easing, **no bounce**, generous **whitespace**, subtle **parallax** |
| "make it energetic / hype" | Fast, punchy | Short durations, **overshoot**, **punch-ins**, **beat-synced** cuts, **screen shake**, bold type |
| "text is hard to read" | Too fast, too small, low contrast | One sentence per screen, hold long enough to read, **safe zone**, contrast |
| "doesn't match the music" | Not beat-synced | **Beat sync**: cut and hit points land on the beat or downbeat; need the track's tempo and beat times |
| "loops weirdly" | Start and end don't match | **Seamless loop**: last frame flows into the first; use **linear** motion for continuous rotation |

## The named moves

Name the move you want; people can then adjust one at a time.

- **Rise**: fade in while moving up slightly.
- **Pop**: scale up from small with overshoot.
- **Slide-in**: enter from the side or edge.
- **Blur-in**: sharpen from blurred.
- **Typewriter**: letters appear one by one.
- **Count-up**: a number rolls up to its value (good for stats; pair with a tick sound).
- **Checklist tick**: item appears and gets checked.
- **Bar fill / progress**: shape grows to represent a value.
- **Punch-in**: fast zoom of the whole frame to stress a line.
- **Reframe**: the video shrinks into a card while something new appears.
- **Slam**: text hits hard with overshoot and a shake; common in kinetic type.
- **Reveal / mask / wipe**: content uncovered by a moving shape.
- **Morph**: one shape smoothly becomes another.
- **Draw-on / stroke animation**: lines draw themselves (hand-drawn or logo feel).

## Emotion to motion

Decide the *feeling* of each beat first; it picks the timing and easing.

| Feeling | Character | Easing | Typical duration |
|---|---|---|---|
| Joy / playful | Bouncy, curved, overshoot | ease-out with back/overshoot | 200 to 400 ms |
| Calm | Smooth, flowing | gentle in-out (sine) | 500 to 1000 ms |
| Urgency | Sharp, direct | fast ease-out | 100 to 200 ms |
| Sadness / weight | Slow, drooping | cubic in-out | 600 to 1200 ms |
| Surprise / impact | Sudden, radiating | ease-out-expo | 150 to 300 ms |
| Confidence | Direct, decisive | ease-out | 200 to 400 ms |
| Premium / luxury | Slow, no bounce | soft in-out | 600 to 1000 ms |
| Deadpan comedy | Mostly **stillness**, then one decisive move | hold 0.3 to 0.6 s, then fast | n/a |

Path meaning: straight = direct, curved = friendly, angular = tense/mechanical, up = growth/win, down = settling/loss, radial out = burst, radial in = focus.

## Timing numbers

Starting points only; state them as defaults the person can change.

- **Frame budget**: at 30 fps one frame is about 33 ms; at 60 fps about 16.7 ms.
- **Anticipation**: a small opposite move before the main action, about 10 to 20 percent of it.
- **Settle / overshoot**: the main move overshoots 10 to 30 percent and settles back. None for premium; more for playful.
- **Hold**: pause 6 to 12 frames after a reveal so the eye can read it.
- **Entrances** run longer than exits (exit about two thirds of enter).
- **Stagger**: 3 to 5 frames (about 50 to 100 ms) between items; keep total stagger under about half a second.
- **Linear** easing only for rotation, progress, timers, and loops.
- **Squash and stretch**: deform on impact to convey weight; keep volume constant; avoid for luxury looks.

## Choreography of multi-element scenes

- **Hero first**: the most important element moves most boldly; others are subtler.
- **Same origin**: elements enter from a shared direction. Mixed directions look chaotic.
- **Counter-motion**: when the hero goes left, the background drifts right slowly.
- **Parallax / depth by speed**: foreground fastest, background slowest.
- **Dim the supporting cast** while the hero acts (lower opacity, slight blur).
- **Setup, action, resolution, rest**: give each beat room; stillness after resolution lets it land.

## Looks and style directions

| Look | Traits |
|---|---|
| **Kinetic typography** | Black or bold backgrounds, huge type, one accent color, words slamming in on the beat |
| **Liquid glass / frosted UI** | Translucent blurred cards, soft pastel gradients, calm motion, no bounce |
| **Editorial / paper grain** | Cream paper, serif type, ink colors, grain, slightly imperfect timing |
| **Pop / sticker bold** | Flat bright colors, thick outlines, hard shadows, bouncy motion |
| **Corporate explainer** | Clean flat vector, restrained palette, simple icons, smooth easing |
| **Whiteboard / chalk** | Hand-drawn lines drawing on, simple characters |
| **Cut-paper / collage** | Layered paper textures, stop-motion stepping |
| **Pixel / retro** | Low-res sprites, limited palette, chunky effects |
| **Anime impact** | Speed lines, impact bursts, flash frames, sound-word lettering |
| **Low-poly / 3D toon** | Simple 3D forms, outlines, stylized lighting |

Pick one look and keep it consistent through the whole piece.

## Layout, safe areas, and text

- **Safe area / safe zone**: keep text and key visuals away from platform UI (top, bottom, and sides on vertical video).
- **One idea per screen** for text; short lines; a few words at a time.
- **Hierarchy**: one clear primary element per moment.
- **Type**: bold, legible display face for impact, a plain face for details; limit to one or two families.
- **Don't cover faces**, captions, or the area where the platform places buttons.
- **Consistency**: same fonts, colors, and corner radii across scenes.

## Animation styles and techniques

- **Keyframes**: marked start and end values with the computer filling the gaps (**tweening**).
- **Graph editor / easing curves**: shaping how speed changes.
- **Rigging**: giving a character or shape joints so it can be posed.
- **Lip sync**: mouth shapes timed to speech.
- **Frame-by-frame / hand-drawn**: each frame drawn; **on twos** means a new drawing every two frames for a stylized, snappier look.
- **Motion tracking**: attaching graphics to a moving object in footage.
- **Rotoscoping / masking**: isolating a subject frame by frame.
- **Compositing and alpha channels**: layering images, including transparent ones.
- **Particles**: many small elements for smoke, sparks, confetti.
- **Procedural animation**: motion driven by rules or code rather than hand keyframes.
- **Motion blur**: smear on fast movement; makes it look natural. Use more for whip pans and slams.
- **Supersampling**: rendering larger then scaling down for crisp edges and fewer shimmering lines.

## Production concepts

- **Render**: turning the animation into actual video frames; can be slow for heavy scenes.
- **Deterministic rendering**: the same inputs always produce the same frames (required for reliable, repeatable renders).
- **Frame rate, resolution, bitrate**: see video-editing.md.
- **Transparent / overlay export**: for placing graphics over other footage in another editor.
- **Template / reusable components**: one set of styles used across many videos.
- **Storyboard**: a sketch of the key frames before building; cheap way to agree on the plan.
- **Animatic**: a rough timed version (stills plus audio) to check pacing before full production.
- **Style frame**: one finished-looking frame that locks the look before animating.

## Questions that pin down a motion piece

- "What should this feel like in one word: sleek, playful, intense, calm, funny?"
- "Should things bounce or glide?"
- "Is there anything you've seen that has the motion you like? Even a rough description helps."
- "Should the text land exactly on the spoken words or the music beat?"
- "Will this sit alone, or be placed over other footage?"

## How to verify

Mechanical: text stays inside the safe zone and is readable at the shown duration; timings match the spec; hits land on the beat or word (check with frame extraction); the export format fits the use (transparent overlay vs flattened). Human: whether the motion *feels* premium, playful or energetic is the person's judgment; show a short sample before building the whole piece.
