# Changelog

## 0.4.0 - 2026-12-29

- Make the skill independent of one agent tool, because people who use Codex or Gemini CLI want it too: `SKILL.md` says what to use when a tool has no question dialog, browser, scheduler or scratch folder, and the Claude Code steps stay as one case.
- READMEs: install and start in Claude Code, Codex and Gemini CLI, and say plainly that only Claude Code on Windows has been tested.
- `shots.sh` takes a missing picture again and fails if one is still missing; before, it could leave one out without saying so.

## 0.3.0 - 2026-12-29

- Add `scripts/test_sources.py`, which tests a list of candidate sources at once.
- Setup: a gate before round 3, where the full source list with links and funding must be in the chat; stress the source table before every source question, ask how a new brief divides the work with an existing one, and say when a first automatic run would prove nothing.
- `shots.sh` also pictures the main stories after the third, which a long issue pushed out of the picture.
- Issue format: limits for labels, key numbers and map labels near the bottom edge.

## 0.2.0 - 2026-12-29

- Add the skill: guided setup with clickable options, sources agreed topic by topic, three page looks, a daily issue with spare stories and past issues, and a password-locked or public website on Cloudflare Pages that can update by itself.

## 0.1.0 - 2026-12-29

- Repo set up with init-project: rules, project profile and validator. The skill itself is not written yet.
