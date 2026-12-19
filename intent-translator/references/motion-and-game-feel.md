# Motion and Game Feel Vocabulary

For animation, transitions, and the hard-to-describe quality of how something feels to control or watch. People usually describe these purely by feeling ("snappy", "weighty", "floaty"). Translate the feeling into the specific levers that produce it.

For video-specific motion (kinetic text, promos, explainers) also read `motion-graphics.md`.

## Contents
- Animation fundamentals
- Describing motion feel
- Game feel ("juice")
- Controls and input
- Camera and lighting
- Questions that pin down feel

## Animation fundamentals

| Term | Plain explanation |
|---|---|
| **Duration** | How long the animation takes. UI transitions are usually short (about 150 to 300 ms); longer feels sluggish |
| **Easing** | How speed changes over time. Ease-out starts fast and settles (good for things appearing); ease-in starts slow (good for leaving); linear feels robotic |
| **Spring physics** | Motion that overshoots and settles like a real spring; feels natural and alive |
| **Stagger** | Items animating one after another with a small delay instead of all at once |
| **Anticipation** | A small wind-up before the main action (crouch before jump); makes motion readable |
| **Follow-through / overshoot** | Motion that continues slightly past the target and settles back |
| **Squash and stretch** | Deforming an object during motion to convey weight and speed |
| **Transition** | Animating between two states or screens rather than cutting instantly |
| **Frame rate** | Frames per second; 60 is the usual smoothness target |
| **Reduced motion** | Respecting users who disable animations |

## Describing motion feel

| They say | Likely levers |
|---|---|
| "snappy" | Short duration, ease-out, immediate response to input |
| "smooth" | Consistent frame rate, easing instead of linear, no stutter (see performance.md) |
| "floaty" | Too little deceleration or gravity, long ease, no damping |
| "stiff", "robotic" | Linear timing, no anticipation or overshoot |
| "weighty" | Slower start (anticipation), strong impact feedback, heavier easing, screen shake on landing |
| "jittery", "janky" | Dropped frames, or competing animations; check performance first |
| "feels cheap" | Missing feedback layers (sound, particles, easing), inconsistent timing |
| "natural", "organic" | Spring physics, easing, slight randomness |

## Game feel ("juice")

Juice means the extra feedback that makes actions feel satisfying even when the rules don't change.

| They say | Term and plain explanation |
|---|---|
| "hits feel weak" / "no impact" | **Hit stop (hit pause)**: freezing the action for a few frames on impact so the hit registers. Combine with **screen shake**, **hit flash**, **knockback**, **impact sound**, **particles** |
| "attacks feel unresponsive" | **Input buffering** (remember a button press made slightly early) plus **animation cancel windows** and short **startup frames** |
| "jump feels bad" | **Coyote time** (can still jump a split second after leaving a ledge), **jump buffering**, **variable jump height** (hold longer to jump higher), **gravity tuning** (faster fall than rise) |
| "enemy reactions look dead" | **Hit reactions**, **stagger**, **death animation**, **ragdoll** |
| "I don't know if I hit them" | **Hit confirmation feedback**: sound, flash, numbers, controller **haptics (rumble)** |
| "dodge/roll feels off" | **Invincibility frames (i-frames)**, roll **distance and duration**, **recovery frames**, **cancel rules**, **stamina cost** |
| "feels unfair" | **Telegraphing** (visible warning before an attack), **fair hitboxes** (collision shapes that match what the player sees), **grace/leniency windows** |
| "satisfying to collect/click" | **Reward feedback**: pitch-rising sounds, pop animation, counter tick-up |
| "slow motion on big moment" | **Time dilation / slow-mo** |

Frames are the unit designers use: at 60 fps one frame is about 16.7 ms. "A few frames" of hit stop is roughly 50 to 100 ms.

## Controls and input

- **Responsiveness / input latency**: time from pressing a button to seeing a reaction. Lower feels tighter.
- **Acceleration and deceleration**: whether movement ramps up and slows down or is instant. Instant feels precise but stiff; ramped feels natural but can feel sluggish.
- **Dead zone**: small stick movements ignored to avoid drift.
- **Aim assist, snap-to-target**: soft help for imprecise input.
- **Input mapping / rebinding**: letting players change controls.

## Camera and lighting

| Term | Plain explanation |
|---|---|
| **Camera smoothing / lag** | Camera follows with a slight delay for fluid motion |
| **Camera shake** | Brief random camera motion for impact |
| **Field of view (FOV)** | How wide the view is; affects sense of speed |
| **Global illumination** | Light bouncing between surfaces so scenes look natural and soft instead of flat |
| **Ambient occlusion** | Subtle darkening in creases and corners that adds depth |
| **Bloom** | Glow around bright lights |
| **Post-processing** | Full-screen effects applied after rendering (color grading, vignette, blur) |
| **Color grading** | Adjusting overall color mood |

## Questions that pin down feel

Offer these as choices, not open questions. People can react to examples much better than they can describe.

- "Should it feel heavy and powerful, or light and fast?" (name a game or app they know as a reference)
- "Is the problem that it's too slow to start, too slow to finish, or that there's no *reaction* when it lands?"
- "Is it the movement itself that feels off, or the lack of effects around it?"
- "Can you name one thing that feels the way you want?"

## Concept cards

### Hit stop (hit pause)
Phrases:     "hits feel weak", "no impact", "enemies just take it"
What:        freeze the action for a few frames when a hit lands so it registers
Use when:    melee or heavy impacts in action games and animations
Avoid when:  rapid multi-hit attacks (stacked freezes feel sluggish), or slow deliberate games (use sparingly)
Needs:       a short duration (starting value 3 to 6 frames at 60 fps), paired with flash, shake or sound; scale by hit strength
Cost:        can feel laggy if overused
Verify:      play ten hits; each should land distinctly without slowing the combat flow
Related:     screen shake, hit flash, knockback, impact sound

### Screen shake
Phrases:     "needs more impact", "explosions feel flat"
What:        brief camera movement on impact
Use when:    big moments (heavy hits, explosions, landings)
Avoid when:  constant use, motion-sensitive players without a setting, tiny actions
Needs:       scale by event size; fast decay; a reduced-motion option
Cost:        can cause discomfort and hide the action
Verify:      big events shake more than small ones; shake can be turned down
Related:     hit stop, accessibility

### Easing choice
Phrases:     "feels robotic", "floaty", "snappy"
What:        how speed changes over an animation
Use when:    ease-out for things appearing (starts fast, settles); ease-in for leaving; ease-in-out for moves between places; linear only for continuous things (rotation, progress, loops)
Avoid when:  linear for UI and camera moves (looks mechanical)
Needs:       durations suited to the job (UI usually about 150 to 300 ms as a starting value)
Cost:        none; it's a choice
Verify:      compare options side by side at real speed
Related:     spring physics, duration

### Anticipation and follow-through
Phrases:     "stiff", "lifeless", "no weight"
What:        a small opposite move before an action, and a settle after
Use when:    characters, props and playful interfaces
Avoid when:  luxury or corporate looks that want restraint; very short UI moves
Needs:       a small share of the main move (starting value 10 to 20 percent) and a short settle
Cost:        extra animation frames
Verify:      freeze mid-action; the pose should tell the viewer what happens next
Related:     squash and stretch, staging

### Input buffering and coyote time
See `game-mechanics.md`.

## Questions a professional asks

- Is the issue that it starts late, finishes late, or has no *reaction* when it lands?
- Is this movement, or the lack of effects around the movement?
- Can you name one thing that feels the way you want?
- Heavy and powerful, or light and fast?
- Does everything need to be this intense, or only the key moments?

## Common misdiagnoses

- **"Add more effects"** when input delay or timing is the issue (`game-mechanics.md`).
- **"Jittery" blamed on easing** when frames are being dropped (`performance.md`).
- **Everything juiced equally**, so nothing stands out.
- **Copying numbers from another game** with a different speed and scale.

## How to verify

Mechanical: values match the spec and live in one configuration; frame rate is steady during the effect. Human: feel is a playtest; try ten actions and name what's too much or too little.
