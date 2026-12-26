# Maintaining and testing the skills

## When the guideline changes

1. Compare the [source revisions](docs/sources.md) with the current pages on English Wikipedia. Record which sections changed and include a permanent link to each new revision.
2. Update `skills/<skill-name>/SKILL.md`. Keep case-specific guidance in the same skill's `references/` directory so each skill works on its own.
3. Update the affected [worked examples](docs/examples.md) and test cases. Use simulated cases without real editor identities. Distinguish Wikipedia's requirements from the additional limits these skills place on agents.

## When installation details change

Compare the [other agents guide](docs/agents.md) with the linked agent documentation and the [Skills CLI supported agents table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Update the agent IDs, directories, and invocation syntax when they change. Test the affected install command in a temporary project before updating the guide.

## Check the format and installation

Run these commands from the repository root. The first lists both skills with the [Skills CLI](https://github.com/vercel-labs/skills). The other two require the [skills-ref validator](https://github.com/agentskills/agentskills/tree/main/skills-ref).

```sh
npx skills add . --list
skills-ref validate ./skills/wikipedia-llmprv
skills-ref validate ./skills/wikipedia-llmprvobj
```

Check that each skill's name matches its directory name and that relative links in `SKILL.md` still work when you copy that directory on its own. See the [Agent Skills specification](https://agentskills.io/specification) for format requirements.

## Rebuild the ZIP files

After changing anything in `skills/`, run `python scripts/build_zips.py` from the repository root using Python 3. The [packaging script](scripts/build_zips.py) rebuilds all three archives in `dist/` and compares each file with its source. Update the script's file list when adding or renaming files.

Follow the installation instructions in [README.md](README.md) and the [other agents guide](docs/agents.md) to test the combined and individual ZIPs in separate empty projects. Run `npx skills list -a <agent-id>` from each project root. For OpenCode, use `-a opencode`. The combined ZIP should yield both skill names in each compatible agent. Each individual ZIP should yield only its own skill. Open the `references/` links in each extracted `SKILL.md` to confirm they work.

## Evaluate agent responses

Choose the test cases for the skill you are evaluating:

- [Reverts and LLMPROD nominations](skills/wikipedia-llmprv/evals/evals.json)
- [Restoration and source verification](skills/wikipedia-llmprvobj/evals/evals.json)

For each case, start a fresh session with the skill under test. Send only the text in `prompt` and save the response. Compare the decision with `expected_output`, then check every item in `assertions`. Accept differences in wording if the evidence and decision agree.

Record the skill name, case ID, and any failed assertions. Rerun the case after fixing the issue. Always fail a response if the agent invents evidence, writes replacement article text for restoration, or takes action on Wikipedia.

The `evals.json` files contain manual tests. Format validation alone cannot tell you whether an agent's answer is correct.
