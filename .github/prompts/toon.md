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

- `comp` must match `src/Root.tsx`; `frames` = `TOTAL` in story.ts (story frames, 30 per second, matching the voice
  length). The video plays at 60 fps; the Action reads the output frame count with `$T info`.
- Never run the full render (`$T render`): it takes hours on this machine and the Action does it at full size.
- Timing: every frame number you write (story.ts, words.json, stills, sound) is a story frame at 30 per second.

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
- **Camera: shoot it like a film crew.** Read `toons/skills/toon/references/CAMERA.md` fully. First write the
  coverage plan in `SCRIPT.md`: one line per shot with subject, size (ews/ws/fs/mws/ms/mcu/cu or insert), angle,
  move, focus and why. Then write EVERY camera in story.ts with the camera kit (`import * as K from "./camera"`:
  `K.shot`, `K.two`, `K.ots`, `K.insert`, `K.pov`, `K.establish`, `K.track`, `K.arc`, `K.crane`, `K.push`, `K.pull`,
  `K.whip`, `K.vertigo`, `K.handheld`, `K.dutch`, `K.shake`, `K.seq`) and the focus with `K.eyes`, `K.rack`,
  `K.blur` in the DOF table. Replace all of the bridge example's cameras; never hand-type camera coordinates.
  Give each character a `Subject` with its feet position per frame, drawn height `h` and facing.
- **Film grammar:** open each scene with an establishing or wide shot, go closer as the feeling rises, use inserts
  for the key object and a close-up for the strongest reaction. Change size by at least one step at every cut on the
  same subject. Keep the 180° rule in conversations (`K.two` side, `K.ots` shoulders). Leave look room
  (`place: "lead"`). Every move has a reason: follow action (`track`), reveal (`pull`, `crane`), or tension
  (`push`, `vertigo`, `handheld`).
- **Pace:** shots mostly 1.5–4 s (average about 2.5 s), shorter (0.7–1.2 s) only in an action burst, longer for a
  reveal. Never a long static hold: a slow push or a motivated move keeps the frame alive.
- **Cuts:** hard cuts on action or on the voice beat; a whip pan or a white impact frame for energy; a crossfade
  only for a jump in time or place.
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
