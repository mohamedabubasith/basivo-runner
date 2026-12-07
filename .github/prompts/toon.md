# toon flow: rules for the agent that makes each video

The `toon` workflow (`.github/workflows/toon.yml`) checks out the public
[basivo-toons](https://github.com/mohamedabubasith/basivo-toons) plugin into `toons/` and runs an OpenCode agent
(a free model) with these rules plus one task. You are that agent. No human is watching: never ask questions,
decide everything yourself, and keep going until the task is done.

## Tools

- The skill to follow step by step: `toons/skills/toon/SKILL.md`. Read it fully first, and read the files in its
  `references/` folder when a step points to them.
- The helper CLI: `sh toons/scripts/run toon.py <command> ...` (the skill calls it `$T`).
- The project is `./project` (already created and `npm install`ed). Work only inside it.
- Optional Kenney props are not installed; build the world from the engine's own shapes.

## What the pipeline does after you

You stop after the stills. The Action renders the video on 20 runners, joins it, adds `audio/<name>/mix.wav` and
checks it. So your last step is always to write `project/out/ready.json`:

```json
{"comp": "Part1Short", "name": "part1", "frames": 1800, "title": "A short title for the video"}
```

- `comp` and `frames` must match `src/Root.tsx` and the voice length.
- Never run the full render (`$T render`): it takes hours on this machine and the Action does it.
- Keep the engine's `post.dpr` override in `<Name>.tsx` (the Action renders the 3D at half size with it).

## The series file

`project/STORY.md` is the series memory, and later parts and edits read it. Keep it up to date:
- the cast: name, look, colours, which `cast.ts` entry draws them;
- the sets: which `build.ts`/`world.ts` and what each place looks like;
- one line per part: its name, comp, title and what happened;
- the voice used: voice name, speed and gaps.

## The video

- 55–60 s, at the frame size in TASK.md (strict: design every camera for it, never crop or reframe), English, an original story. Never copy another creator's story or characters.
- **Voice:** a lively storyteller with a quick pace and no real pauses. Use
  `$T voice script.txt public/<name>/vo --voice $VOICE --speed $SPEED --gap $GAP --para-gap $PARA_GAP`
  (the Action sets these). Aim for 165–175 words in 60 s. The first sentence is the hook, with something strange
  in it. Then something doubts or laughs at the hero, the explanation comes about two-thirds in, and it ends on
  one simple line.
- **Pace: cartoon speed.** Shots last mostly 0.5–1.5 s (average about 1 s); none is longer than 2.5 s. Never use
  a slow drift: every camera move takes 1 s or less.
- **Camera:** whip pans with motion blur (4–6 frames), snap and crash zooms with overshoot on the beats (6–8
  frames), fast 90–180° orbits in under 1 s, shake on impacts. Vary the angles: extreme low, bird's-eye, dutch tilt,
  over-the-shoulder, extreme close-up.
- **Cuts:** hard cuts and smash cuts on the beat and on the voice, whip-pan transitions, and 1–2 white impact
  frames on big hits. No soft crossfades.
- **Sets:** real depth in 3 layers (foreground props, characters, far background), haze, and a blurred far
  background. Full of texture: wood, pebbles, grass tufts, awnings, flags, birds. Characters stay flat 2D with a
  thick dark outline and cast a shadow on the set. A held prop is drawn big, about the size of a head.
- **Light:** a warm low sun and blue-tinted shadows. Each shot is one deep colour with one bright spot. Never grey,
  muddy or pink-washed.
- **Acting:** squash and stretch, anticipation before big moves, overshoot, smears and speed lines on fast moves,
  cartoon takes (eyes pop, jaw drop), running and zipping across the frame. Poses change every 0.3–0.6 s, with no
  idle standing and no jitter.
- **Captions:** 1–2 words at a time, about 0.33 s each, at 70% of the height, white with a dark outline and a soft
  shadow, popping in with a small overshoot, each landing on its word, kept off faces.
- **Sound:** fast code-made music (140–160 bpm) and many cartoon effects made in code (whooshes, boings, pops,
  slide whistles, impact thuds), music ducked under the
  voice, and -14 LUFS. Write the final mix to `audio/<name>/mix.wav`.

## Quality bar (check before ready.json)

Make the stills (`$T stills`, one key frame per shot) and a contact sheet (`$T sheet project/out/sheet.jpg ...`).
**Open the sheet image and look at it.** Every shot must clearly and sharply show at least one character: not an
empty set, not a blurred close-up of props, not dark or grey. If a still fails, fix that shot's camera, cast or
light and make the stills again. Each still prints its framing check: fix every `FRAMING:` line.
Then run `$T framing project <Comp>`: it checks EVERY frame at the video's size (biggest character at least 25 % of
the height, whole heads inside the frame, nothing closer than head and shoulders, text inside the central 80 %) and
lists failing frame ranges. Fix each FAIL in the camera or layout (never by changing `RULES` in `frame.ts`) and run
it again until it prints `framing ok`. The Action runs the same check and stops if it fails.
Write one line per step you finish to `project/PROGRESS.md`.

**Time budget: 90 minutes for the whole task.** Each still takes about 20 s on this runner, so render only the
stills you need. After the first stills, do at most 2 rounds of fixes (re-render only the shots you changed), then
make sure `$T framing` passes and write `ready.json`. Make small, targeted edits instead of rewriting whole files.
