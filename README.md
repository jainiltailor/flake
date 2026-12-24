# Flake

**Find out why a test fails only sometimes, and prove it.**

Flake is an agent skill for Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI and
other agents that read `SKILL.md`, with a runner that also works on its own. It reruns a
flaky test under controlled conditions (alone, shuffled, in parallel, with other seeds,
time zones and load) until one of them makes it fail every time. Then it shows you the
cause, the line, and a command that reproduces it.

> Work in progress. Being built in public, one step a day.

## Licence

[MIT](LICENSE)
