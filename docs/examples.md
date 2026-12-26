# Worked examples

These English Wikipedia cases are simulations. The letters and revision IDs are exercise labels. None of the examples evaluates a real account or article.

## Two edits by the same editor

**Prompt**

> @wikipedia-llmprv Discussion D reached consensus that WP:LLMPRV applies to this editor's contributions. There is no active block. The discussion documents a pattern of fabricated citations dating back to May. Reviewers found revision P very likely to be AI-generated. In February, R1 fixed a spelling mistake. In June, R2 added a paragraph with the same citation pattern as P. Both edits were on existing pages. Which can I revert?

**Sample response**

Simulation. **Consider reverting R2 only.** The consensus in discussion D satisfies requirement A. Requirement B does not apply because there is no active block.

| Revision | Timing and pattern (requirement C) | Decision |
| --- | --- | --- |
| R1 | The spelling fix predates the documented period and has no connection to the fabricated citations in P. | Not eligible. |
| R2 | The edit falls within the documented period and matches P's citation pattern. | Consider reverting. |

Before reverting R2, check whether the revert would undo anyone else's work. In your edit summary, link to `[[WP:LLMPRV]]` and discussion D. Invite other editors to take responsibility for reinstating the material under `[[WP:LLMPRVOBJ]]`.

## A second editor wrote the history section

**Prompt**

> @wikipedia-llmprv The article creator disclosed LLM misuse and agreed to a cleanup of their past edits. There is no active block. The article's creation matches the timing and pattern of other edits reviewers found very likely to be AI-generated. Another editor later wrote the entire history section using archival sources. Can I nominate the article for LLMPROD?

**Sample response**

Simulation. **Not eligible for LLMPROD.** The disclosure and consent satisfy A, B does not apply, and the timing and pattern satisfy C. The editor who wrote the history section also made a significant contribution. LLMPROD requires the creator to be the only significant contributor. Assess the disputed edits individually and preserve the history section.

## A source announces plans to open a library

**Prompt**

> @wikipedia-llmprvobj The article has an LLMPROD tag. I rewrote it myself without AI. The article says the library has opened, but my only source announces plans to open it. I don't have a copy of the notice. Can I remove the tag now?

**Sample response**

Simulation. **Needs work.** Leave the tag on the live article.

- The claim that the library opened is `Unsupported`. The announcement only establishes that an opening was planned. Look for a report confirming that it took place.
- You say you rewrote the material yourself. Copyright, the remaining sources, and the neutrality of the article as a whole still need review.
- The five-day LLMPROD period starts when an editor adds the tag. Check the revision that added it or the notice to find the deadline.

If you need more time, save an offline copy or move the article to your userspace sandbox or the `Draft:` namespace. Remove categories and tags from the working copy. An editor can remove the tag from the live article once all AI-related problems on the page are resolved.

[Back to the README](../README.md)
