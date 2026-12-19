# Multimodal: screenshots, recordings, audio, files

Read this when the person provides media or says they'll demonstrate something. The skill governs **method and honesty**; the host environment provides the senses. Never assume a capability you haven't confirmed, and never claim to have inspected something you couldn't access.

## Contents
- What depends on the environment
- Step 1: Capability probe
- Step 2: Evidence ledger
- Step 3: Per-modality procedures
- The boundary of "feel"
- Worked example: a screen recording

## What depends on the environment

| Depends on the host (the skill can't create it) | The skill can do |
|---|---|
| Whether images can be viewed | Probe and state what's usable |
| Whether video can be decoded and viewed | Extract frames with `scripts/extract_frames.py` when a shell and ffmpeg exist |
| Whether audio can be transcribed | Ask for a transcript when it can't |
| File and network access | Procedures per modality, the evidence ledger, honesty rules |
| Reading hover states, network timing, sound inside a silent recording | Nothing. State the limit. |

## Step 1: Capability probe

When media arrives, find out (don't assume) and state in **one line** what's usable:

- Can I view images directly? (almost always yes)
- Is there a shell with `ffmpeg` and `ffprobe`? (`which ffmpeg ffprobe`)
- Is there any transcription tool, or did the person provide a transcript or captions?
- Can I read the project files?

Example statement: *"I can look at screenshots and frames from your recording, but I can't hear audio here, so I'll rely on your transcript."* One line. No lecture.

## Step 2: Evidence ledger

Everything extracted goes into a short ledger, each line labeled by source. The spec then cites it.

```
0:06.0        [Observed] Tap on list item.
0:06.0-0:06.9 [Observed] List unchanged; nothing responds (~0.9 s).
0:06.9        [Observed] Detail page appears with a hard cut; content jumps ~40 px as image loads.
0:07.5        [You said, from transcript] "it flashes and then jumps"
Ref 0:03-0:03.4 [Observed, reference clip] Tapped card expands into the page in ~0.35 s; list fades behind.
?             [Unknown] Whether the delay is network or rendering; a recording can't show it.
```

Labels: **Observed** (seen in a frame or file), **You said** (their words or transcript), **Inferred** (my reasoning), **Unknown**. Never mix them: observed facts, spoken words, reference behavior and unknowns stay separate.

## Step 3: Per-modality procedures

### Screenshots and annotated images
Treat annotations (arrows, circles, handwriting) as the person's intent signals. If an annotation is ambiguous, ask which element it means. Compare against references **property by property**: spacing, size, color, hierarchy, alignment, typography.

### Screen recordings and video
1. **Metadata** via `ffprobe`: duration, frame rate, resolution.
2. **Extract frames**: uniform sample, scene-change frames, and a **dense window** (15 to 30 fps) around any moment the person points to or the transcript flags. Use `scripts/extract_frames.py`, which also builds timestamped **contact sheets** so viewing stays cheap.
3. **Look**, then describe state changes per timestamp (what changed between frames).
4. **Measure what's measurable**: delay between click and visible response, transition duration, number of cuts, shot lengths. Precision is limited by sampling rate; state the margin ("about 0.9 s, ±0.1").
5. **Pair with the transcript** to match each complaint to a moment.
6. **For comparison with a reference clip**, tabulate differences in duration, easing shape (estimated visually from position over time), what moves versus what stays, layout shift, and sound presence if known.
7. **State the limits**: hover and focus states, network timing and sound aren't visible in a silent screen recording.

If there is no shell or ffmpeg, ask for screenshots at the key moments (before, during, after), and say what you'll be unable to measure.

### Audio
Without a transcription tool, **ask for a transcript**. Never reconstruct or paraphrase what was said. If the subject *is* the sound (loudness, balance, feel) analyze with tools only if they exist (loudness meter, spectrum); otherwise ask the person to describe what they hear, offering choices ("too quiet / too harsh / muddy").

### Voice notes
Usually arrive as dictated transcripts: repetitive, self-correcting. Extract the final stated preference when someone changes their mind; flag real contradictions.

### Code and documents
Read before proposing. Summarize findings into the ledger as Observed.

### Mixed inputs
Reconcile them. If the video shows one thing and the person says another, surface it: "You said it's slow, but the recording shows the response is instant and the *toast* is slow. Which one bothers you?"

## The boundary of "feel"

A recording shows *what happens*. It doesn't show *why it feels wrong*. The person's voice or words supply "wrong". Without a transcript or a short written reaction, ask. Never invent the complaint.

## Worked example: a screen recording

**Person uploads a 22-second recording with a voice note:** "this is my app. when I go from the list to the detail page it feels wrong. I want it like this other clip."

- **Probe:** images yes; ffmpeg yes; no transcription. Say so; ask the person to paste what they said. They do.
- **Ground:** `ffprobe`: 22 s, 30 fps. Dense frames around 0:06 to 0:08 where the transcript says "here". Contact sheet built. Ledger as above.
- **Diagnose:** three distinct differences, each with a term: dead time before response (**perceived latency**, immediate feedback); hard cut (**shared-element transition**: the tapped thing becomes the next screen); content jumping (**layout shift**, fixed by reserving space for the image or showing a **skeleton**).
- **One question:** "Is the 0.9 s gap the page loading data, or is the data already there? *(If you're not sure I can check the code.)*"
- **What you'll get:** Tap an item and it responds right away: the card expands smoothly into its page in about a third of a second, with nothing jumping when the picture loads.
- **Verification (planned):** same frame extraction on a new recording: click-to-response time, and no element shifts after first paint. Feel on a real phone is the person's call.
