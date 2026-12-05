---
name: as-prose
description: Use when writing comments to explain the purpose, behavior, and key mechanisms of code.
---

Read the implementation, declarations, relevant callers, and tests. Preserve existing behavior and public interfaces.

## Writing comments

For declarations beyond modules and public APIs, add a comment when the declaration leaves a reader’s question about purpose or behavior unanswered. For example, a global flag may need a comment explaining when it is cleared.

### Choose the right comment form

Choose a plain comment, docstring, or documentation comment according to the context and the language or project’s conventions. Use sections or tags when they fit those conventions and help readers find what they need.

### Match depth to the reader's question

If one sentence answers the reader's question, stop there. Add detail when the reader needs it to use or change the code correctly. A simple limit check may need a sentence explaining which file format imposes the limit. A longer workflow may need several sentences connecting a decision in one stage to its effect in another.

For a routine transformation, summarize its overall effect in a phrase. This import also overwrites a file and reports a count, both of which matter to the caller.

> Write the normalized, supported records from `source` to `destination`.
> Replaces the destination and reports the number imported.

For a representation change, state what the output preserves as a whole. “Encodes a normalized subset of the input” tells readers that some values change or disappear. Give this outcome once. Use the rest of the comment to cover the interface or a distinct effect such as a write or a report. State exact rules for a documented guarantee, such as a wire format that producers and consumers must share.

For an algorithm, handoff, or stateful interaction that needs more explanation, identify the stages and explain what passes between them, what changes state, or why a key decision produces the result. For example, an upload queue may need to explain how saving enqueues work, how a worker batches it, and why a retry can send a batch again. Use a flow diagram to show the handoff or a worked example to show what happens on retry. Separate the contract, principle, and any example into distinct paragraphs when each needs explanation.

At a handoff, name what one stage produces and how the next uses it. When an algorithm builds a structure and then reads it, explain how the finished structure gives the result before discussing how construction choices affect that result. Explain edge cases by applying the same rule when possible.

### Organize comments for readability

Introduce each concept before relying on it. When explaining a sequence, describe the stages in the order they occur. Use paragraphs for distinct ideas, lists for parallel items, and backticks for identifiers in prose, including parameters, variables, functions, and types. Label the steps and handoffs in diagrams.

Put literal samples on separate indented, preserving meaningful whitespace and line breaks. Say what a sample represents before explaining its notation. Verify samples against the producer or consumer.

## Document modules and public APIs

- **Module overview.** Use the language's module documentation convention. Explain what problem the module solves and name its public entry points. One sentence can suffice when it establishes the module's role and how callers enter it. Introduce a shared format in its module overview.
- **Public API.** Put the comment beside the declaration. Lead with what the operation accomplishes. Cover every parameter, including unused ones, and explain any return value and side effects callers need to know. Explain the governing principle when the interface and result alone leave a question about why that result follows.
