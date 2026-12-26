# Reviewing AI-generated content on English Wikipedia

An editor has been blocked for using a large language model (LLM). Can you revert all their edits? **A block alone doesn't justify a blanket revert.** Check whether the editor has had time to appeal and whether an appeal or discussion is underway. Then compare each edit with the timing and pattern of the documented AI use.

These two agent skills help editors apply English Wikipedia's guideline on presumptive removal.

| Task | Skill |
| --- | --- |
| Check whether to revert specific edits or propose an article for deletion under LLMPROD. | [wikipedia-llmprv](skills/wikipedia-llmprv/SKILL.md) |
| Identify what needs work before reinstating content or removing an LLMPROD tag. | [wikipedia-llmprvobj](skills/wikipedia-llmprvobj/SKILL.md) |

Both skills are read-only. Editors make the final decision. To keep AI-generated material, an editor must rewrite the affected passages in their own words without using AI or chatbot tools.

These procedures apply only to **English Wikipedia**. For other projects, including Indonesian Wikipedia, check the local community's rules.

## Install in OpenCode

Extract the [ZIP containing both skills](dist/presumptive-removal-skill.zip) **directly into your project root**. Avoid an extra enclosing folder. [OpenCode](https://opencode.ai/docs/skills/) looks for these files:

```text
.agents/skills/wikipedia-llmprv/SKILL.md
.agents/skills/wikipedia-llmprvobj/SKILL.md
```

To install just one skill, extract [wikipedia-llmprv.zip](dist/wikipedia-llmprv.zip) or [wikipedia-llmprvobj.zip](dist/wikipedia-llmprvobj.zip) into your project's `.agents/skills/` directory. Each ZIP includes the skill's reference material and test cases.

In OpenCode, mention `@wikipedia-llmprv` or `@wikipedia-llmprvobj` in your prompt.

### Install from the terminal

If you have `npx`, you can install both skills from a local copy of this repository with the [Skills CLI](https://github.com/vercel-labs/skills). The `-y` flag skips confirmation. Back up any local changes to skills with the same names first.

For all projects, run this from the root of this repository:

```sh
npx skills add . -a opencode -g --copy -y
```

For one project, run this from the target project's root. Adjust the path to this repository as needed:

```sh
npx skills add ../presumptive-removal-skill -a opencode -p --copy -y
```

Run `npx skills list -a opencode` in the target project to check the installation. Add `-g` to check globally installed skills.

## Install in other agents

Both skills also work in Claude Code, Codex, Cursor, GitHub Copilot, and Antigravity. The [other agents guide](docs/agents.md) lists each agent's skills directory, invocation syntax, and manual installation steps.

From the target project's root, install both skills for one agent. Replace `claude-code` with the agent ID from the guide:

```sh
npx skills add ../presumptive-removal-skill -a claude-code -p --copy -y
```

Use `-g` instead of `-p` to install for all projects. Repeat `-a` with each agent ID to install for several agents in one command.

For an agent not covered in the guide, run `npx skills add ../presumptive-removal-skill` from the target project and select your agent when prompted. You can also copy either folder from [`skills/`](skills/) into your agent's skills directory.

## Try a simulated case

> @wikipedia-llmprv English Wikipedia simulation: The editor who created the article is its only significant contributor. They are appealing an active partial block for LLM use. The first revision matches the timing and pattern of other edits that reviewers found very likely to be AI-generated. Does the article qualify for LLMPROD?

Expected answer: **Not eligible.** The pending appeal rules out LLMPROD for now, even though the creator is the only significant contributor.

For a real case, include links to the revisions, page history, and relevant public discussions. For a restoration review, also include the disputed claims, their sources, and any LLMPROD notice.

## Further reading

- [Worked examples](docs/examples.md) show how to assess multiple revisions and check claims before restoring content.
- [Other agents](docs/agents.md) shows how to install and invoke the skills in Claude Code, Codex, Cursor, GitHub Copilot, and Antigravity.
- See [Sources and scope](docs/sources.md) for the guideline and policy revisions behind each check.
- See [Contributing and testing](CONTRIBUTING.md) for instructions on validating the skills, rebuilding ZIP files, and evaluating responses.

Adapted from [Wikipedia:Presumptive removal of AI-generated content](https://en.wikipedia.org/wiki/Wikipedia:Presumptive_removal_of_AI-generated_content) by English Wikipedia contributors, under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
