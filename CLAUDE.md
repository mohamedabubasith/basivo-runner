# basivo-runner

A public repo that only runs GitHub Actions for Abu's automations (n8n flows, Telegram bots and others). Public
repos get free Actions minutes. It has no app code: each flow is one workflow file that pulls its tools from their
own repos at run time.

## How a flow works

1. n8n (https://n8n.basivo.in) starts the flow's workflow with `workflow_dispatch` and a job id. It uses the n8n
   credential "GitHub render token".
2. The workflow does the work and publishes the result as a release named `<flow>-<job>` (files plus whatever is
   needed to continue the job later).
3. n8n polls the run (`GET /actions/runs/<id>`, from the dispatch reply) every few minutes. When it ends, n8n
   fetches the release files and tells the user (for example on Telegram). No webhook secrets are needed.

## Flows

| Workflow | What it does | n8n |
|---|---|---|
| `.github/workflows/toon.yml` | A ~60 s cartoon video part with the basivo-toons plugin and a free OpenCode model: new series, edit, next part. Rules for its agent: `.github/prompts/toon.md`. | "Toons Studio" (Telegram bot @toon_studio_bot) |
| `.github/workflows/tamil3d.yml` | Bilingual (Tamil + English) 3D mechanical cutaway Short via Antigravity CLI (`agy`), Maya 2 `Siddhant` voice, sharded render, and Verify Agent. Rules: `.github/prompts/tamil3d.md`. | Manual / `gh workflow run` |

## Rules for this repo

- It is public. Everything in it, its run logs and its releases can be seen by anyone. Never commit or print
  secrets, tokens, webhook URLs, chat ids or private data. Keep secrets in Actions secrets or n8n.
- Pass workflow inputs to shell steps through `env:`, never by writing `${{ inputs.x }}` inside a `run:` script.
- Top level holds only `CLAUDE.md`, `README.md`, and `videos/` (archived generated video folders). Workflows go in `.github/workflows/`, and a flow's agent prompt goes in `.github/prompts/<flow>.md`.
- Each new flow adds a row to the table above and to the README.
- Use the GitHub account `mohamedabubasith`. The commit author is `mohamedabu.basith@gmail.com`.
- Free runners are shared by all of the owner's repos (20 jobs at once). A flow that fans out keeps
  `max-parallel` at 12 or below, leaving 8 runners for the channel videos.
- AI agents in flows use free models, through OpenCode. Never put a Claude subscription token in this repo.
