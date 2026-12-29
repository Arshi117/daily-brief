# daily-brief — Rules for maintaining this skill

For agents that change this repo. Running the skill is `SKILL.md`; facts, commands and locations are in `docs/agents/project-profile.md`. Precedence: the owner's current request > this file > project profile > skill defaults.

## Red lines

- Ask the owner each time before: git push, adding or changing a remote, publishing or tagging a release, deleting files, rewriting history (rebase, reset --hard, force push), and global installs. A local commit authorizes none of these.
- Never commit secrets, or anything that names a real person, account, place or machine: no emails, user-profile paths or real run logs. Examples use placeholders. The owner's own settings and logs go in `local/`, which git ignores.
- Never overwrite or revert changes you did not make without asking.

## Where things go

| What | Where |
|---|---|
| What the skill does, step by step | `SKILL.md`: short, and it routes every file in `references/` |
| Detail for one step | `references/`, one level deep |
| Work that needs determinism an agent cannot give by hand | `scripts/`; the docstring says `Usage:` |
| Scenarios with the expected behavior, evidence of runs | `examples/` |
| Facts for maintainers | `docs/agents/` |
| What changed and why | `CHANGELOG.md` |

- A folder is made by the first real file written into it, never in advance.
- A new folder under `docs/` gets a row here first; the validator fails on one without a row.

## Before every commit

- Run `python3 -I tools/validate.py`; it must pass.
- A change to what the skill does updates `CHANGELOG.md` and `VERSION` together.
