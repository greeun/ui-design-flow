---
name: ui-design-flow
description: Activate the four-stage UI design skill set for the current project only - plan (ui-ux-pro-max, 21st), first build (taste-skill, hallmark or astryx), detail and motion (emil-design-eng, hairline), review and correction (impeccable / unslop). Links the vault skills, enables the plugins at project scope and registers the 21st MCP server for the project, leaving global settings off. Use when the user asks to turn on, set up or check these design skills in a project, or asks in what order to use them. Triggers - "디자인 스킬 활성화", "디자인 스킬 켜줘", "UI 스킬 세팅", "디자인 플로우 활성화", "디자인 스킬 상태 확인", "디자인 스킬 사용 순서", "activate design skills", "set up the design flow", "/ui-design-flow".
version: 1.4.0
---

# ui-design-flow

Turns on the design skills below for one project. Global settings are not changed.

| Stage | Skill to call | Source | Role |
|---|---|---|---|
| 1. 기획 | `ui-ux-pro-max` | vault link | Style, palette, type, layout and UX decisions |
| 1. 기획 | `21st` | vault link, 21st MCP | Find reference sections, components and themes (`find`, `show`) |
| 2. 초기 구현 | `taste-skill` | vault link | Default: build the first version of the screen |
| 2. 초기 구현 | `hallmark` | vault link | Alternative for a new page; on an existing design only when the user names it |
| 2. 초기 구현 | `astryx` | vault link, `astryx` CLI | Alternative for a project that uses, or will use, the Astryx design system |
| 3. 디테일 및 모션 | `emil:emil-design-eng` | plugin `emil@emilkowalski` | Interaction states, transitions, motion |
| 3. 디테일 및 모션 | `hairline-create`, `hairline-adopt` | vault link | Interactive isometric line figure, from an idea or from an SVG |
| 4. 검수 및 보정 | `impeccable:impeccable`, `unslop` | plugin `impeccable@impeccable`, vault link | Review with impeccable (`critique`, `audit`), then correct with impeccable (`polish`) or, when the screen still looks AI-generated, `unslop` |

Use one stage 2 skill per screen. Each sets its own visual direction, so combining them gives conflicting rules.

## Activate

Run from the target project (`<skill>` is this folder):

```bash
python3 <skill>/scripts/activate.py            # current project
python3 <skill>/scripts/activate.py <path>     # another project
python3 <skill>/scripts/activate.py --check    # report only, change nothing
```

Asking for activation is approval to run it. For a status question, use `--check`.

The script uses `axt`, is safe to run again, and reads the result back before reporting success. It does this:

- Links the vault skills into `.claude/skills/` and records them in `.axt-profile.json`.
- Sets the two plugins to `true` in `.claude/settings.json`. Other keys are kept.
- Registers the 21st MCP server with `claude mcp add --scope local`, unless the project already has it. The entry is stored in `~/.claude.json` under this project only. Login (`/mcp` → `21st` → Authenticate) is done by the user and cannot be checked by the script.
- Warns when the `astryx` CLI is missing. It does not install it.
- Writes to the main checkout even when started in a git worktree, because files in a worktree disappear with it. A session started inside a worktree does not read the main checkout's plugin settings, so the plugins are also enabled in that worktree when its `.claude/` is ignored by git.

## After running

1. Relay the script's result, including every `!` warning.
2. Tell the user to restart the Claude Code session; plugins load only at session start.
3. Read [references/workflow.md](references/workflow.md) and give the one flow that matches the user's situation in short form, in the user's language. If it is unclear which applies, list the five situations in one line each and give the short version. Every skill here also triggers on general UI requests, so tell the user to name the skill for each step.

When the user only asks how, when or in what order to use these skills, answer from the same file without running the script.

Activation is the whole job. Do not start designing, edit the project's CLAUDE.md or `.gitignore`, or commit anything unless the user asks.

## When it fails

- **Missing in the vault / plugin not installed:** nothing has been changed. Show the printed install command and ask before running it. The plugin command ends by disabling the plugin at user scope, so it stays off outside this project.
- **`axt` not found:** stop and report it. Do not create the links by hand.
- **Disabled in `settings.local.json`:** that file overrides the project setting. Ask the user whether to change it.

## Deactivate

Run in the main checkout, only when asked:

```bash
for s in ui-ux-pro-max taste-skill unslop 21st hallmark astryx hairline-create hairline-adopt; do axt project remove skill "$s"; done
for p in emil@emilkowalski impeccable@impeccable; do axt plugin disable --scope project "$p"; done
claude mcp remove --scope local 21st
```
