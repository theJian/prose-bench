# Independent reviewer brief

Send the brief below with the target paths and scope. Keep earlier findings and proposed conclusions out of the reviewer's context.

---

Review the code as someone encountering it for the first time. Read applicable repository instructions and remain read-only.

First, read the module overviews, public API comments, and declarations. Leave function bodies for the next pass. In your own words, describe what the modules do and how their main work, state, and results flow. For representative public operations, describe their overall effect and any important conditions. Mark material uncertainties.

Then read the implementations, callers, and tests. Compare them with your first account. Identify any inaccurate expectations and any important behavior that took a line-by-line trace to understand. Flag comments that walk through routine steps where describing their combined effect would give the reader the same understanding.

Review the comments as they appear in source. Identify concrete obstacles a person could encounter, such as an important condition buried in a dense paragraph or significant whitespace lost in a sample. Judge whether the existing presentation helps readers understand the code. Check the rendered form when available.

Report material findings with file locations, the reader impact, and what the implementation confirms. Include your initial account and what changed after verification. If you found no material gaps, say so and give one concrete example of what the documentation let you understand before opening a function body.
