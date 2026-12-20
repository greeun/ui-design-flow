---
name: ui-design-flow
description: Activate the four-stage UI design skill set for the current project only - plan (ui-ux-pro-max), first build (taste-skill), detail and motion (emil-design-eng), review and correction (impeccable / unslop). Links the vault skills and enables the plugins at project scope, leaving global settings off. Use when the user asks to turn on, set up or check these design skills in a project. Triggers - "디자인 스킬 활성화", "디자인 스킬 켜줘", "UI 스킬 세팅", "디자인 플로우 활성화", "디자인 스킬 상태 확인", "activate design skills", "set up the design flow", "/ui-design-flow".
version: 1.0.0
---

# ui-design-flow

Turns on the design skills below for one project. Global settings are not changed.

| Stage | Skill to call | Source | Role |
|---|---|---|---|
| 1. 기획 | `ui-ux-pro-max` | vault link | Style, palette, type, layout and UX decisions |
| 2. 초기 구현 | `taste-skill` | vault link | Build the first version of the screen |
| 3. 디테일 및 모션 | `emil:emil-design-eng` | plugin `emil@emilkowalski` | Interaction states, transitions, motion |
| 4. 검수 및 보정 | `impeccable:impeccable`, `unslop` | plugin `impeccable@impeccable`, vault link | Review with impeccable (`critique`, `audit`), then correct with impeccable (`polish`) or, when the screen still looks AI-generated, `unslop` |

## Activate

Run from the target project (`<skill>` is this folder):

```bash
python3 <skill>/scripts/activate.py            # current project
python3 <skill>/scripts/activate.py <path>     # another project
python3 <skill>/scripts/activate.py --check    # report only, change nothing
```

Asking for activation is approval to run it. For a status question, use `--check`.

The script uses `axt`, is safe to run again, and reads the result back before reporting success. It does this:

- Links the three vault skills into `.claude/skills/` and records them in `.axt-profile.json`.
- Sets the two plugins to `true` in `.claude/settings.json`. Other keys are kept.
- Writes to the main checkout even when started in a git worktree, because files in a worktree disappear with it. A session started inside a worktree does not read the main checkout's plugin settings, so the plugins are also enabled in that worktree when its `.claude/` is ignored by git.

## After running

1. Relay the script's result, including every `!` warning.
2. Tell the user to restart the Claude Code session; plugins load only at session start.
3. Give the stage order from the table. Every skill here also triggers on general UI requests, so name the skill for the stage when starting it.

Activation is the whole job. Do not start designing, edit the project's CLAUDE.md or `.gitignore`, or commit anything unless the user asks.

## When it fails

- **Missing in the vault / plugin not installed:** nothing has been changed. Show the printed install command and ask before running it. The plugin command ends by disabling the plugin at user scope, so it stays off outside this project.
- **`axt` not found:** stop and report it. Do not create the links by hand.
- **Disabled in `settings.local.json`:** that file overrides the project setting. Ask the user whether to change it.

## Deactivate

Run in the main checkout, only when asked:

```bash
for s in ui-ux-pro-max taste-skill unslop; do axt project remove skill "$s"; done
for p in emil@emilkowalski impeccable@impeccable; do axt plugin disable --scope project "$p"; done
```
