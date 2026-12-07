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

- 55–60 s, 1080×1920, English, an original story. Never copy another creator's story or characters.
- **Voice:** a lively storyteller with a quick pace and no real pauses. Use
  `$T voice script.txt public/<name>/vo --voice $VOICE --speed $SPEED --gap $GAP --para-gap $PARA_GAP`
  (the Action sets these). Aim for 150–165 words in 60 s. The first sentence is the hook, with something strange
  in it. Then something doubts or laughs at the hero, the explanation comes about two-thirds in, and it ends on
  one simple line.
- **Camera:** it moves in at least 70% of frames, with no locked-off shots. 7 shots in 10 end closer than they
  start (slow push-in). Use slow orbits around the hero object, crane-ups to show scale, and parallax past
  foreground props. Often the camera's move makes a character seem to move.
- **Transitions:** almost no hard cuts. Shots blend in 3–6 frames with both shots still moving, or join through a
  camera move. Show time passing with a change of light, never a title card.
- **Sets:** real depth in 3 layers (foreground props, characters, far background), haze, and a blurred far
  background. Full of texture: wood, pebbles, grass tufts, awnings, flags, birds. Characters stay flat 2D with a
  thick dark outline and cast a shadow on the set. A held prop is drawn big, about the size of a head.
- **Light:** a warm low sun and blue-tinted shadows. Each shot is one deep colour with one bright spot. Never grey,
  muddy or pink-washed.
- **Acting:** characters turn, lean, crouch and gesture; they never stand to camera like statues. Faces change on
  the spoken word. Add a slow breath (about 3.5 s) and a small eased head tilt on each face change. No jitter: no
  idle shake and no outline flicker.
- **Captions:** 1–2 words at a time, about 0.33 s each, at 70% of the height, white with a dark outline and a soft
  shadow, each landing on its word.
- **Sound:** the skill's code-made music and effects, with a whoosh on every shot change, music ducked under the
  voice, and -14 LUFS. Write the final mix to `audio/<name>/mix.wav`.

## Quality bar (check before ready.json)

Make the stills (`$T stills`, one key frame per shot) and a contact sheet (`$T sheet project/out/sheet.jpg ...`).
**Open the sheet image and look at it.** Every shot must clearly and sharply show at least one character: not an
empty set, not a blurred close-up of props, not dark or grey. If a still fails, fix that shot's camera, cast or
light and make the stills again. Write one line per step you finish to `project/PROGRESS.md`.
