# Project profile

verified: 2026-12-29 (project init, before the first commit)

Facts only, each with its source. Rules live in `AGENTS.md`.

## Identity
- Project name: daily-brief (source: owner, 2026-12-29)
- Kind: Agent Skill; no task IDs, history is `CHANGELOG.md` and git (source: owner's choice at init, 2026-12-29)

## Commands
- validate (the one entry): `python3 -I tools/validate.py` (source: tools/validate.py)

## Locations
- Skill entry: `SKILL.md` at the repo root, or `skills/<name>/SKILL.md` when the repo holds more than the skill; the validator accepts both (source: tools/validate.py)
- A reader's own briefs, addresses and passwords: `briefs/`, git-ignored and never shared (source: .gitignore)
- Version: `VERSION`, the same as the top entry in `CHANGELOG.md`

## Delivery
- remote: https://github.com/Arshi117/daily-brief, public (source: gh repo create 2026-12-29)
- Example site, linked from both READMEs: https://daily-brief-demo.pages.dev, public, made from the git-ignored `briefs/demo/`, not updated (source: deploy 2026-12-29)
- license: MIT (source: LICENSE; owner, 2026-12-29)
- CI, release: none yet (source: repo tree 2026-12-29)

## Unknowns
- The guided setup (`references/setup.md`) was run from start to finish once, with the owner as the reader; not yet with someone new to it (source: owner session 2026-12-29)
- Never run in Codex or Gemini CLI; their skill folder `~/.agents/skills` comes from their docs (source: developers.openai.com/codex/skills, geminicli.com/docs/cli/skills, read 2026-12-29)
