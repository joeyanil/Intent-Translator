# Game Mechanics Vocabulary and Judgment

For what a game *does*: movement, jumping, collision, physics, input, enemy behavior, level flow. How hits and motion *feel* lives in `motion-and-game-feel.md`; read both for "the combat feels bad". The common mistake is blaming the art or the numbers when the cause is input handling or collision.

## Contents
- Decoding the complaint
- Concept cards
- Questions a professional asks
- Common misdiagnoses
- How to verify

## Decoding the complaint

| They say | Often means | Term and plain explanation |
|---|---|---|
| "controls feel unresponsive" | Input delay or dropped inputs | **Input latency**, **input buffering** (remember a press made slightly early) |
| "I fell off but I pressed jump" | Strict timing | **Coyote time**: allow a jump for a split second after leaving a ledge |
| "jump feels floaty / heavy" | Gravity and curve | **Gravity tuning**, **variable jump height**, **faster fall than rise** |
| "I hit it but nothing happened" / "it hit me through the wall" | Collision mismatch | **Hitbox** (area that deals damage) vs **hurtbox** (area that takes it); shapes must match what players see |
| "movement feels slippery / stiff" | Acceleration and friction | **Acceleration, deceleration, friction**: instant is precise but stiff; ramped is natural but can feel slow |
| "enemies are dumb / unfair" | Behavior design | **State machine** (patrol, chase, attack), **telegraphing** (visible warning), **difficulty tuning** |
| "levels feel empty / confusing" | Level design | **Pacing**, **landmarks**, **signposting** (guiding the player), **teaching through play** |
| "it's too hard / too easy" | Difficulty curve | **Difficulty curve**, **checkpoints**, **adaptive aids** |
| "things pass through each other" | Fast objects skip collisions | **Tunneling**; use continuous collision detection |
| "it runs differently on fast and slow computers" | Frame-dependent logic | **Fixed timestep** vs variable: tie movement to time, not frame count |

## Concept cards

### Input buffering and coyote time
Phrases:     "didn't register my button", "unfair jumps"
What:        small timing leniencies in player favor: act on slightly-early or slightly-late presses
Use when:    platformers, action games, anything with precise timing
Avoid when:  deliberately punishing, precision-puzzle design (decide on purpose)
Needs:       buffer windows around 80 to 150 ms and coyote around 80 to 120 ms as *starting values*; tune by playtest
Cost:        slightly more state to track
Verify:      press jump a few frames early or late; it should still register
Related:     input latency, game feel

### Hitbox and hurtbox
Phrases:     "hits don't connect", "unfair damage", "feels off"
What:        invisible shapes that decide when attacks hit and when characters get hurt
Use when:    any combat
Avoid when:  using a single sprite-sized box for everything (usually too generous or too strict)
Needs:       attack boxes active only on the right frames; hurtboxes that follow animation; debug drawing
Cost:        tuning per animation
Verify:      enable a debug view and compare the shapes to what the player sees
Related:     collision, telegraphing

### Fixed timestep
Phrases:     "different speed on my laptop", "physics jitter"
What:        update game logic and physics at a constant rate, independent of rendering speed
Use when:    physics, networked play, anything that must behave identically across machines
Avoid when:  trivial games where small variation doesn't matter
Needs:       separate update and render loops; interpolation for smooth visuals
Cost:        a little architecture
Verify:      run at 30 and 144 fps; behavior matches
Related:     tunneling, performance

### Enemy state machine and telegraphing
Phrases:     "enemies are boring/unfair", "AI"
What:        enemies switch between clear states; attacks announce themselves before they land
Use when:    most action games
Avoid when:  deliberately unpredictable horror or emergent systems (still telegraph danger)
Needs:       readable windup (animation, sound), consistent timing, recovery after attacks (the player's opening)
Cost:        animation and tuning
Verify:      a new player can learn and avoid each attack by watching it
Related:     difficulty curve, game feel

### Difficulty curve and checkpoints
Phrases:     "too hard", "frustrating", "boring"
What:        how challenge rises over time, and how much progress is lost on failure
Use when:    always a design choice, not an accident
Avoid when:  using a single difficulty for very different audiences without options
Needs:       introduce a mechanic safely, test it, then combine; frequent checkpoints before hard spots
Cost:        playtest time
Verify:      watch real players; note where they stall, quit or are bored
Related:     level design, pacing

## Questions a professional asks

- What is the core action the player repeats, and why should it feel good?
- Who is the player (casual, hardcore, kids), and what frustrates them?
- On what device and with which controls (keyboard, gamepad, touch)?
- Single-player or online? (Online changes everything about timing and fairness.)
- What does the player learn first, and how?
- What happens on failure, and how much is lost?

## Common misdiagnoses

- **"Add more effects"** when the issue is input delay or a wrong hitbox.
- **Tuning numbers without watching players.** Playtests beat guesses.
- **Making it harder by raising enemy health** instead of changing patterns.
- **Frame-dependent movement** shipped and blamed on "slow computers".
- **Copying another game's numbers** without its camera, speed or scale.

## How to verify

Mechanical: debug views for hitboxes; behavior identical at different frame rates; buffered and late inputs register; values exposed in one configuration. Human: **playtest**. Whether it *feels* right is the person's call. Provide a short script (play this stretch ten times, then say what to change).
