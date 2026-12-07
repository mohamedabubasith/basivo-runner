# basivo-runner

GitHub Actions that run Abu's automations. n8n starts a workflow here, the workflow does the work on free runners,
publishes the result as a release, and reports back to n8n.

| Flow | What it makes |
|---|---|
| [`toon`](.github/workflows/toon.yml) | A ~60 s animated cartoon video part: flat 2D characters in a 3D world, a moving camera, narration, music and sound. Made with [basivo-toons](https://github.com/mohamedabubasith/basivo-toons) and a free OpenCode model, then rendered on 20 runners. It can start a series, edit a part, or make the next part with the same characters. |

Finished videos are in [Releases](../../releases).
