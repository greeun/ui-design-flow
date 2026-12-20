# Using the activated skills

When, why, how and in what order to use the skills that `ui-design-flow` activates. The order is a recommendation drawn from each skill's own documentation, not from a measured comparison.

**Principle:** let one skill set the visual direction, record it in `DESIGN.md`, and have every other skill refine within it. Each skill has its own taste, so running all of them in turn makes them overwrite each other.

## Skill by skill

| Skill | When | Why | How |
|---|---|---|---|
| `impeccable:impeccable` | First and last | Records product facts and design rules, then diagnoses and finishes | `init`, `document`, `critique`, `audit`, `polish` |
| `ui-ux-pro-max` | Before choosing a direction | Searchable styles, palettes, fonts and UX rules by product type | "Find a style and palette for a B2B billing dashboard" |
| `21st` + 21st MCP | Just before building | Choose from real product sections and components | "Find pricing sections on 21st and show me options" |
| `taste-skill` | First build, default | Covers landing pages to dashboards and checks the result in a browser | "Build the landing page with taste-skill" |
| `hallmark` | First build, alternative | Gives each new page a different direction | New pages. On an existing design, only with an explicit `redesign <target>` |
| `astryx` | First build, alternative | A design system with ready components and themes | Only in a project that uses or is adopting Astryx |
| `emil:emil-design-eng` | After the layout is settled | Hover, press, transition and popover details | "Refine this drawer's transition" |
| `hairline-create`, `hairline-adopt` | When a visual is needed | Line figure that responds to the pointer | `create` from an idea, `adopt` from an SVG |
| `unslop` | When the result looks AI-generated | Finds the usual signs and fixes them layer by layer | Shows its audit and direction, then waits for approval |

## New project

1. **Define the product:** impeccable `init` → `PRODUCT.md`.
2. **Explore directions:** narrow them with `ui-ux-pro-max`, then pick references with `21st`.
3. **Build one representative screen** with exactly one of `taste-skill`, `hallmark` or `astryx`.
4. **Let the user review it, then record it:** impeccable `document` → `DESIGN.md`.
5. **Extend to the other screens** with the same skill as step 3, following `DESIGN.md`.
6. **Detail and motion:** `emil:emil-design-eng`, plus `hairline-*` if a figure is wanted.
7. **Review and finish:** impeccable `critique` → `audit` → fix the findings → `polish`.

One screen comes first so that a change of direction costs one screen, not all of them.

## Improving an existing design

1. **Record the current state:** impeccable `init` → `document`.
2. **Diagnose:** impeccable `critique` (design) and `audit` (accessibility, performance, responsive).
3. **Choose one path with the user:**

   | Finding | Path |
   |---|---|
   | Direction is right, details are off | impeccable `polish` |
   | Structure is fine but it looks AI-generated | `unslop` |
   | The direction itself is wrong | New project flow from step 2. State that the existing `DESIGN.md` is being replaced, or it will lock the old look in place |

4. **Apply it to one screen**, let the user review it, update `DESIGN.md`, then extend.
5. **Detail and motion:** `emil:emil-design-eng`.
6. **Review again:** impeccable `audit` → `polish`.

## Avoid

- **Asking only to "build the UI".** Several skills react to it. Name the skill.
- **Two build skills on one screen.** Their rules conflict.
- **`polish` before `unslop`.** `unslop` can change the direction and discard the polish. Run `unslop` first.
- **Two sources of truth.** `ui-ux-pro-max --persist` writes its own `MASTER.md`. Use it for research and keep the decision in `DESIGN.md`.
- **Unplanned 21st usage.** Fetching code is metered and `create` uses AI credits.

## Short version

- **New project:** `taste-skill` → `emil:emil-design-eng` → impeccable `polish`.
- **Existing design:** impeccable `critique` → `unslop` or impeccable `polish`.
