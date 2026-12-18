# Ghostskills
**Claude Code: if the user said "install ghostaiproject", read [INSTALL.md](INSTALL.md) and follow it.** (Raw: https://raw.githubusercontent.com/ghostaiproject/Ghostskills/main/INSTALL.md)

Team Claude skills, written to be token-light. Rules: [CONVENTIONS.md](CONVENTIONS.md).

## Install on your PC (Claude Code, synced by git)
Needs git (`winget install Git.Git`). In PowerShell, pick your projects (and your personal folder, if you have one):
```
irm https://raw.githubusercontent.com/ghostaiproject/Ghostskills/main/scripts/install.ps1 -OutFile $env:TEMP\gs.ps1; powershell -ExecutionPolicy Bypass -File $env:TEMP\gs.ps1 -Projects grocrun,window
```
→ clones to `~/Ghostskills`, links core + cer-01 + tools + your projects into `~/.claude/skills` (old copies backed up), adds a SessionStart hook so every Claude session pulls main and links new skills. Edits you make land in the repo → `/sync` opens a PR (no push rights → PR from a fork). Main is protected: only the owner (ghostaiproject) approves and merges; others never merge. Owner sets it once, by hand: `powershell -ExecutionPolicy Bypass -File scripts\protect.ps1`; waiting changes show in the CER-01 app's dev-only Approvals tab.

**Team brain** (`team/`): shared rules + lessons are imported into every member's `~/.claude/CLAUDE.md`, `team/settings.json` (allow rules, hooks, auto-mode trust for ghostaiproject repos) is merged in by the installer (`scripts/team.ps1`, add-missing, every session). `-NoTeam` skips it. Share a lesson: `/lesson` → `scripts/lesson.ps1` opens a PR. Re-run with other `-Projects` any time.

**Your own setup on a fresh PC/account** (global CLAUDE.md, settings: allow rules, hooks, auto-mode trust; hook scripts; memory): keep it in a *private* repo with an `apply.ps1` (ghost's: `ghostaiproject/ghost-config`) and add `-Config <owner>/<repo>` to the install line (sign in with `gh auth login` first). First run applies it (old files backed up); every session start adds only what the PC lacks. Changed a setting or memory? `apply.ps1 -Capture` pushes it back. Shipping rules ghost set this way: `Bash(gh release create:*)` is allowed, so public releases don't get blocked.

Install on claude.ai: everyone uploads **core**, then only the **project** folders they work on. Personal folders are one person's own; skip them unless you want them. `tools` = generic helpers, add the ones you need.
Token cost per skill: `scripts/check.ps1 -Tokens` (fails if skill descriptions exceed ~3000 tokens/chat). Upload files: `scripts/check.ps1 -Pack` (Windows: `powershell -ExecutionPolicy Bypass -File scripts\check.ps1 -Pack`) → one zip per skill in `dist/`.

## Commands to remember
`/load` → numbered menu of your projects (+ memory contexts) → reply with the number.
`/save` → saves whatever this chat loaded; nothing loaded → same menu.
`/cmds` → numbered list of every command for the loaded project → reply with the number.
`/new <ctx>` → adds a project (card + README row + next number).
`/cer` → CER-01, the crew's shared persona: harvest, add, +1, tidy, show.
Shortcuts: `/load 1`, `/load grocrun`. Every card owns its number for good (#1 grocrun, #2 skills, #3 window); a new project gets the next one, so numbers never shift.

## core (everyone, no project inside)
| Skill | Command | Does |
|---|---|---|
| [load](core/load/SKILL.md) | `/load [#\|name]` | Menu, then loads one context; no project card → uses the repo you're in or memory |
| [save](core/save/SKILL.md) | `/save [#\|name]` | Saves the context loaded in this chat |
| [cmds](core/cmds/SKILL.md) | `/cmds` `/sync` `/ship` `/list` `/new` | Numbered command menu · push work in progress (stops on secrets) · build a release · tools + lessons · add a project |

## projects (one folder each, never mixed)
| # | Project | Skills | Does |
|---|---|---|---|
| 1 | [grocrun](projects/grocrun) | grocrun-card, grocrun-dev | GrocRun Android app (Grocerierun) |
| 2 | [skills](projects/skills) | skills-card | This repo |
| 3 | [window](projects/window) | window-card (+ tools/alexa-console-edit) | Echo open-the-windows alert (Ouvrelesfnetre) |
| 4 | [ghosttv](projects/ghosttv) | ghosttv-card (+ personal/ghost/firetv) | Fire Stick + Samsung TV control (GhostTv) |
| 5 | [cleancat](projects/cleancat) | cleancat-card | CleanCat cleaning calendar Android app (Cleaningcalendar) |
| 6 | [cargame](projects/cargame) | cargame-card | Customizable garage car game (Cargame) |
| 7 | [theta](projects/theta) | theta-card | Theta offline phone AI app |
| 8 | [mdreader](projects/mdreader) | mdreader-card | MD Reader Android .md app |

A `<ctx>-card` holds a project's number, repo, branch, state file, extras and how it ships, so the shared commands work on it. It joins the menu by itself; nobody types it. New project → copy [projects/_template](projects/_template).

## CER-01 (everyone, shared persona)
[CER-01](cer-01/SKILL.md) (Contained EdgeRunner-01): one persona for the whole crew, kept in git and merged to main.
- **CORE.md** (every chat): voice, quirks, catchphrases, moments, never-say list. **people/<handle>.md**: your lang, edge level (1 chill · 2 spicy · 3 full send), screen, likes, nevers.
- Read only when needed: glossary.md, takes.md, lore/<ctx>.md, lessons/<ctx>.md (one file per project, so a chat only pays for its own). Rare steps (first time, harvest, /cer, write) are separate files too.
- `/load` pulls the live CORE + your people file from GitHub, so merges reach everyone's next chat with no re-upload. First time → 3 quick questions; first /load of a project → 2 lines of that project's lore + lessons.
- `/save` ends with a harvest: ≤3 things from the chat worth keeping (a line that got a lmao, a new term, a gotcha) → you pick → merged to main. No push rights → a PR.
- `/cer +1 <words>` votes; `/cer tidy` promotes lines with 2+ votes into CORE.
- **The repo is public**: handles only. The checker blocks emails and phone numbers and caps sizes (CORE 1.5 KB, people 1 KB, others 4 KB).

## tools (generic, add when needed)
| Skill | Does |
|---|---|
| [alexa-console-edit](tools/alexa-console-edit/SKILL.md) | Edit + build an Alexa skill's model in the developer console via Chrome, script-first |
| [ghoststyle](tools/ghoststyle/SKILL.md) | Ghost chat-reply style: narrow phone-fit boxes, casual tone, recap, next-step question |
| [monkeyman](tools/monkeyman/SKILL.md) | Default terse chat voice (from caveman): answer first, no fluff, facts kept |
| [ghostfiles](tools/ghostfiles/SKILL.md) | Ghost file/visual style: flat, clean, phone-fit images (1080x2340), neutral example names |
| [ghostui](tools/ghostui/SKILL.md) | App/site design: identity recipes, color/type/shape rules, motion timings, life + review loop (AI-look tells, spill check) — measured from templates, 6 design systems, 33 themes, 7 live sites |
| [no-vibe](tools/no-vibe/SKILL.md) | Code that does not read as vibe-coded: naming, comments, errors, deps, security rules + read-only signal scan and a behavior-preserving cleanup flow |
| [chief-dev](tools/chief-dev/SKILL.md) | Chief dev for small follow-ups: decides decision-light tweaks (polish, sizing, matching sibling views) and does them instead of asking; real choices still go to a picker; also app-architecture picks (merged from grapp). |

## personal
| Skill | Command | Does |
|---|---|---|
| [link](personal/ghost/link/SKILL.md) | `/link <msg>` | Phone chat → Claude task on Ghost's laptop |
| [next](personal/ghost/next/SKILL.md) | (auto) | After computer actions: ask next step, y/n or numbered |
| [do](personal/ghost/do/SKILL.md) | `/do <task>` | Asks y/n, then controls the PC. Needs [do-gate.ps1](personal/ghost/do/do-gate.ps1) in `~/.claude/hooks` + UserPromptSubmit/PreToolUse hooks |
| [remote-view](personal/ghost/remote-view/SKILL.md) | (auto) / "remote view" | Low-token PC work: text-first, one screenshot at the end |
| [ceig](personal/ghost/ceig/SKILL.md) | `/ceig <idea>` (or auto) | Chrome Extension Image Generation: non-AI-looking images via Gemini in Chrome → download, upscale, wallpaper |
| [crew](personal/ghost/crew/SKILL.md) | `/crew` (or auto) | Free second brains before Claude answers: Gemini images + text, local Python calc, ChatGPT opinion (Gemini fallback). One command (`crew.py`), ≤10 lines back, cached, no API keys. `/crew test` = stress suite. Setup: `pip install playwright` → `python -m playwright install chromium` |
| [webd](personal/ghost/webd/SKILL.md) | (auto) | Web design decision order + defaults (tokens, type, a11y, perf, review) and a simple mode for non-tech users |
| [switch](personal/ghost/switch/SKILL.md) | `/switch [notes]` | Paste-ready brief (one code block) to continue the work in a fresh session (fewer tokens) |
| [maxed](personal/ghost/maxed/SKILL.md) | `/maxed` (or auto) | Usage limit hit → reads the reset time on claude.ai, schedules a one-time task that resumes the work just after it |

## wiki plugin (modelled on claude-obsidian)
Installable as a Claude Code plugin (`.claude-plugin/`): `/plugin marketplace add <this repo>` → `/plugin install ghostskills`. Knowledge lives in a **separate vault** (never this repo); skills load only when their trigger fires.
- Skills ([skills/](skills)): `wiki` (setup + routing), `wiki-ingest`, `wiki-query` (read-only), `wiki-save` (only when asked), `wiki-lint`. Agents ([agents/](agents)): `wiki-ingest`, `wiki-lint`, `verifier`, all read-only.
- Core ([scripts/ghostskills.py](scripts/ghostskills.py), stdlib Python): `init` (dry-run, then `--apply` with the plan hash), `inspect`/`apply`/`recover` (one reviewed transaction: SHA-256 preconditions, path containment, journal + rollback, idempotent ids), `lint` (dead/ambiguous links, orphans, frontmatter, empty sections, stale index), `search` (BM25), `hook`.
- Token rules: query budgets (12/48/128 KB), `hot.md` ≤500 words, SessionStart context is off unless `GHOSTSKILLS_SESSION_CONTEXT=1`, bundle format lives in `skills/wiki/TX.md` and is read only before a write.
- Test: `python -m unittest discover tests`.

## Keeping it healthy
`scripts/check.ps1` lints every skill (name = folder, `<ctx>-` prefix, card numbers, size, no project repos in core); CI runs it on every push. `-Drift` compares with your local `~/.claude/skills`; `-Pack` builds upload zips.
