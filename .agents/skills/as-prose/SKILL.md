---
name: as-prose
description: Make runtime code easier for people to understand and review one function at a time. Use when improving readability or documenting modules and public APIs.
---

Write for a person reading the source. After reading the module and API documentation and looking at the declarations, they should have a roughly accurate picture of how the code works. They can then open a function body to verify its implementation without first tracing the whole module line by line. Write comments about the code and its behavior. Use function-level review to test how well the comments explain it.

Read the implementation, declarations, relevant callers, and tests. Preserve behavior and public interfaces unless the task authorizes changes. Improve names or structure where that makes the code easier to understand within scope.

## Document the module and its public API

Give each runtime implementation module a leading overview using the language's documentation conventions. Explain its responsibility and how it works at module scale. Where relevant, show what triggers work, who owns state, what collaborators do, and how results reach their consumers. Make the public interface recognizable using its actual names. Include shared assumptions when they affect behavior. A simple module may need only one sentence. Tests, type-only declarations, re-exports, static configuration, and data-only files can document useful details where they occur.

Document each public function or method at its declaration, or in the language's customary location. Explain what the operation does and any consequential inputs, outputs, side effects, failures, or lifecycle rules that the declaration leaves unclear. Include the key mechanism when it explains the behavior. For example, saying that a function replaces the destination only after the temporary file has been written explains what readers can expect if writing fails. Simple operations can use a brief description. Apply the same principle to other public APIs, including types and callbacks, where their contracts need explanation.

Put reasons and constraints that matter inside a function beside the relevant code. Let names and structure carry ordinary mechanics. Keep shared explanations in one place and details close to the operations they describe.

## Make the source easy to read

Choose the form that makes the information easy to find and understand in the source or diff. Use short paragraphs for distinct ideas, lists for several named operations, or a small call example for a relationship that is easier to see in code. Use a literal block with representative lines when the exact data format matters. For example, a Huffman codebook can contain a row with two leading spaces, one for the symbol and one for the separator. Show the actual row, make its boundaries visible, and explain the significant spaces. Check examples against the actual interface, parser, or producer.

Look at the resulting comments in place. Check that a person scanning the source can find the main behavior and its important qualifications, and that indentation, wrapping, and significant whitespace support that reading. Check rendered documentation when available. Choose the amount of explanation and presentation to suit the code.

## Verify the result

Review the diff and check the documented behavior against the implementation and callers. For comment-only edits, verify that executable code is unchanged. For implementation changes, run the relevant checks.

When available, ask a fresh read-only reviewer subagent to use [the reviewer brief](references/reviewer.md). Give it the target paths and scope with no prior findings or proposed conclusions. Correct material problems and get a fresh review when the changes need another check. If delegation is unavailable, apply the brief yourself and report that limitation. Report material findings that remain open.

Treat the subagent's assessment as a preliminary check. Judge the skill's effectiveness from people reading the actual source or diff. Compare with the original where possible and look for correct understanding from comments and declarations, less rereading, and less line-by-line tracing to establish what a function does.
