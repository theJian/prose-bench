# Accepted lessons

For each lesson, describe what confused the reader and which guidance helped.
Give a concrete example showing what future output should preserve. Link to
the human feedback or accepted revision that supports the lesson.

Append new lessons. If a lesson changes, append a correction naming the
earlier lesson and explaining what changed.

## Show representative rows when the format matters

The Huffman codebook description made readers infer how a space could serve
as both a symbol and a separator. A short literal sample made the distinction
visible. In the accepted example, `"A 0"` is a letter row and `"  1"` is a
space-symbol row. The quotes mark row boundaries, and the two leading spaces
are the symbol and its separator. Check sample rows against the program that
writes or reads them.

[Review feedback](https://github.com/theJian/prose-bench/pull/1#discussion_r4624726032) ·
[Accepted revision](https://github.com/theJian/prose-bench/pull/2)
