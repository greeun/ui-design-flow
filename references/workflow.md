# Using the activated skills

Which skill to use in which situation, in what order and how. The combinations are recommendations drawn from each skill's own documentation, not from a measured comparison.

**Principle:** put one skill in charge of the overall design, then add build and review tools around it. The base flow is `direction → build → interaction → review`.

## Roles

| Skill | Role | Use it when | How |
|---|---|---|---|
| `ui-ux-pro-max` | Research | The product is known but the design criteria are not | Give users, core tasks and stack; get candidates for color, type, density, charts and UX patterns |
| `taste-skill` | **Lead** (default) | A site, landing page, portfolio or dashboard needs design and build | Give the brief, photos, product screens and reference sites |
| `hallmark` | **Lead** (alternative) | A new page needs its own character | It builds and reviews the hero first, then the page. On an existing page, name `redesign <target>` or `audit <target>` |
| `unslop` | **Lead** for improvement | Function and content are fine but the screen looks AI-generated | Keeps features, content and section order. Shows its audit and direction, then waits for approval |
| `astryx` | Build base | Forms, tables and settings must stay consistent across an app | A real React design system. Needs React 19+ and is in Beta, so decide the scope of adoption first |
| `21st` + 21st MCP | Parts | A UI pattern such as pricing or navigation is needed | Search, pick, then adapt the code to the project's tokens. Fetching code is metered and `create` uses AI credits |
| `hairline-create`, `hairline-adopt` | Parts | A visual that responds to the pointer is needed | `create` from an idea, `adopt` from an SVG. One figure, not page design |
| `emil:emil-design-eng` | Interaction | Buttons, menus or drawers feel wrong | Name the element; tune response, easing, touch, keyboard and reduced motion |
| `impeccable:impeccable` | Records and review | Before starting and after building | `init` → `PRODUCT.md`, `document` → `DESIGN.md`; `critique` and `audit` report; `polish` finishes |

`ui-ux-pro-max` gives criteria and recommendations. Astryx gives the components and themes the code runs on. They do not replace each other.

## Flows

Pick the flow that matches the situation. "Lead" means the one skill in charge.

### 1. New website or product landing page

1. impeccable `init` → `PRODUCT.md`.
2. Build **one representative screen** with the lead: `taste-skill` when copy, photos and product screens come together as one build, `hallmark` to explore a distinct character. Use `21st` where a section needs a pattern.
3. User reviews it. impeccable `document` → `DESIGN.md`.
4. Extend to the other pages with the same lead.
5. `emil:emil-design-eng` for interactions.
6. Both leads review their own work, so use impeccable only for problems that remain, then `polish`.

### 2. New SaaS, admin or work app

1. impeccable `init` → `PRODUCT.md`.
2. `ui-ux-pro-max`: settle density of tables, filters and forms, repeated tasks, error and empty states.
3. Choose the build base: the UI system the project already has, `astryx` if adopting it, otherwise `taste-skill` as lead.
4. Build **one representative screen**. User reviews it. impeccable `document` → `DESIGN.md`.
5. Extend to the other screens.
6. `emil:emil-design-eng` for menus, drawers and feedback.
7. impeccable `critique` → `audit` → fix → `polish`.

### 3. Existing screen: keep the function, improve the look

1. impeccable `document` if there is no `DESIGN.md`.
2. impeccable `critique` to set priorities.
3. `unslop` on one screen. If the problems are few and clear, skip it and use only the matching impeccable command (`layout`, `typeset`, `colorize`, `clarify`).
4. User reviews it. Update `DESIGN.md`, then extend.
5. `emil:emil-design-eng` where interactions need it.
6. impeccable `audit` → fix → `polish`.

### 4. Existing page: redesign the structure

1. Record what must survive: content, links, forms, integrations.
2. State that the existing `DESIGN.md` is being **replaced**. Otherwise it locks the old look in place.
3. Lead: `hallmark redesign <target>` or `taste-skill`. `unslop` does not fit, because it keeps the section order.
4. User reviews one page. impeccable `document` → new `DESIGN.md`, then extend.
5. Check in a browser that everything from step 1 still works, then impeccable `audit` → fix → `polish`.

### 5. One element only

1. UI component: `21st`. Line figure: `hairline-*`.
2. Fit it to the existing tokens and style.
3. Check that element only, with `emil:emil-design-eng` if it is interactive.

## Working rules

- **One lead per screen.** Running `taste-skill` and `hallmark` in turn re-decides color, type and structure each time.
- **One source of truth: `DESIGN.md`.** `ui-ux-pro-max --persist` writes a separate `MASTER.md`; use its output as research and record the decision in `DESIGN.md`.
- **Separate diagnosis from repair.** `critique` and `audit` do not fix anything. Ask for the fixes, then check again.
- **`unslop` before `polish`.** `unslop` can change the direction and discard the polish.
- **Motion after layout.** A structural change means redoing it.
- **Hallmark and Hairline conflict.** Hallmark avoids drawn illustrations and isometric scenes. To use both, say in the brief that the figure is intended, so it is recorded as a waiver.
- **Name the skill.** Several of them react to "build the UI".

## Example request

State the role, the scope and what to preserve:

```text
Improve the existing operations dashboard.

1. Diagnose hierarchy and usability with impeccable critique.
2. Improve it with unslop, keeping features, content and section order.
3. Keep the brand colors and shared tokens in DESIGN.md.
4. Use emil-design-eng only on the filter menu and the detail drawer.
5. Run impeccable audit, fix what it finds, check again, then polish.

The main users are operators who process dozens of items a day.
Check mobile and keyboard use in a real browser.
```

## Short version

- **New:** `taste-skill` → `emil:emil-design-eng` → impeccable `polish`.
- **Existing:** impeccable `critique` → `unslop` or the matching impeccable command → `polish`.
