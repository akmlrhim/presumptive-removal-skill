# Installing for other agents

Both skills follow the [Agent Skills specification](https://agentskills.io/specification). The [Skills CLI](https://github.com/vercel-labs/skills) installs them into the directory used by each agent below. The CLI requires Node.js 22.20 or newer.

The [README](../README.md#install-in-opencode) covers OpenCode. This guide covers Claude Code, Codex, Cursor, GitHub Copilot, and Antigravity. For another agent, use the [Skills CLI supported agents table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

## Install with the Skills CLI

Run these commands from the target project's root. Adjust the path to this repository as needed. Back up any existing skills with the same names first, because installation can replace them.

Install both skills for one agent:

```sh
npx skills add ../presumptive-removal-skill -a claude-code -p --copy -y
```

Replace `claude-code` with an agent ID from the table below. Use `-g` instead of `-p` to install for all projects on your machine. Omit `-y` to confirm the selection interactively.

Install both skills for all five agents in one project:

```sh
npx skills add ../presumptive-removal-skill -a claude-code -a codex -a cursor -a github-copilot -a antigravity -p --copy -y
```

Check the project installation with:

```sh
npx skills list -a claude-code
```

Replace `claude-code` with the agent ID you installed. Add `-g` to check a global installation.

## Agent directories

| Agent | `--agent` value | Project directory | Global directory |
| --- | --- | --- | --- |
| Claude Code | `claude-code` | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `codex` | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `cursor` | `.agents/skills/` | `~/.agents/skills/` |
| GitHub Copilot | `github-copilot` | `.agents/skills/` | `~/.agents/skills/` |
| Antigravity | `antigravity` | `.agents/skills/` | `~/.gemini/config/skills/` |

On Windows, `~` is your user profile directory, for example `C:\Users\you`.

## Claude Code

Claude Code reads `.claude/skills/` in a project and `~/.claude/skills/` globally. Type `/wikipedia-llmprv` or `/wikipedia-llmprvobj` to invoke a skill. Claude Code can also load a skill automatically when your request matches its description.

See the [Claude Code skills documentation](https://code.claude.com/docs/en/skills) for more details.

## Codex

Codex reads `.agents/skills/` in a project and `~/.agents/skills/` globally. Type `$wikipedia-llmprv` or `$wikipedia-llmprvobj` in a prompt, or run `/skills` to select a skill. Codex CLI can list only skill names without descriptions, so naming the skill explicitly is the reliable way to invoke it.

See the [Codex skills documentation](https://developers.openai.com/codex/skills/) for more details.

## Cursor

The Skills CLI installs to `.agents/skills/` in a project and `~/.agents/skills/` globally. Cursor also reads `.cursor/skills/` in a project and `~/.cursor/skills/` globally.

Type `/` in Agent chat and select `wikipedia-llmprv` or `wikipedia-llmprvobj`. The agent can also choose a skill from its description.

See the [Cursor skills documentation](https://cursor.com/docs/context/skills) for more details.

## GitHub Copilot

The Skills CLI installs to `.agents/skills/` in a project and `~/.agents/skills/` globally. Copilot also reads project skills in `.github/skills/` and `.claude/skills/`, and personal skills in `~/.copilot/skills/`.

Include `/wikipedia-llmprv` or `/wikipedia-llmprvobj` in your prompt, or let Copilot choose a skill from its description. In Copilot CLI, `/skills list` shows available skills and `/skills reload` loads skills added during a session.

See the [GitHub Copilot agent skills documentation](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) for more details.

## Antigravity

The Skills CLI installs to `.agents/skills/` in a project and `~/.gemini/config/skills/` globally. Antigravity also reads global skills from `~/.agents/skills/`.

Type `/wikipedia-llmprv` or `/wikipedia-llmprvobj` to invoke a skill. Antigravity can also load a skill automatically when your request matches its description.

See the [Antigravity skills documentation](https://antigravity.google/docs/skills) for more details.

## Manual installation

The [combined ZIP](../dist/presumptive-removal-skill.zip) extracts both skills into `.agents/skills/`. Extract it into a project root for a project installation, or into your home folder for a global installation. Codex, Cursor, GitHub Copilot, and Antigravity read this path.

Claude Code loads project skills from `.claude/skills/` and global skills from `~/.claude/skills/`. Copy `skills/wikipedia-llmprv/` and `skills/wikipedia-llmprvobj/` into one of those directories.

For one skill, extract [wikipedia-llmprv.zip](../dist/wikipedia-llmprv.zip) or [wikipedia-llmprvobj.zip](../dist/wikipedia-llmprvobj.zip) into the target skills directory. Each ZIP contains a single top-level skill folder with its `SKILL.md`, reference, and test cases.
