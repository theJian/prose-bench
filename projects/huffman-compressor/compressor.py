"""Encode text with the codebook saved by huffman.cpp.

Running or importing this module prompts for the source text, the codebook
and an output path, then calls ``compress``. Enter the path of an existing
codebook at the prompt about saving codes.
The stream encodes the text after trimming, uppercasing and omitting
unsupported characters. See ``compress`` for the exact rules.
Keep the codebook for ``decompressor.py``, which reads the output bit stream.
``entropy`` can also report the difference in empirical Shannon entropy
between two strings.
"""

import math


def compress(ifile, codes, ofile):
    """Write the text in ``ifile`` as an unpacked stream of ``0`` and ``1``.

    Read the existing codebook at ``codes``. Each row holds a literal symbol,
    one space separator and its code. Strip leading and trailing whitespace
    from the input text. For each letter or whitespace character, look up its
    uppercase form and append its code. Skip characters outside those groups
    and those whose uppercase form is absent from the codebook.

    After reading both inputs, replace ``ofile`` with the stream without a
    terminator. Use a separate output path to retain the input files. Then
    print the entropy difference between the stripped text and the stream.
    """
    symbol_codes = {}
    with open(codes, 'r') as f:
        for line in f:
            last_space_index = line.rfind(' ')
            if last_space_index != -1:
                symbol = line[:last_space_index]
                code = line[last_space_index + 1:].strip()
                symbol_codes[symbol] = code

    with open(ifile, 'r') as f:
        input_text = f.read().strip()
    compressed = ''
    for character in input_text:
        if character.isalpha() or character.isspace():
            symbol = character.upper()
            if symbol in symbol_codes:
                compressed += symbol_codes[symbol]
    with open(ofile, 'w') as f:
        f.write(compressed)
    entropy(input_text, compressed)


def entropy(a, b):
    """Print the empirical Shannon entropy of ``a`` minus that of ``b``.

    Each entropy is measured in bits per character of its own string. An
    empty string contributes zero. The function returns ``None``.
    """
    counts_a = {}
    counts_b = {}
    for character in a:
        if character not in counts_a:
            counts_a[character] = 1
        else:
            counts_a[character] += 1
    for character in b:
        if character not in counts_b:
            counts_b[character] = 1
        else:
            counts_b[character] += 1
    entropy_a = 0
    for count in counts_a.values():
        entropy_a += (count / len(a)) * math.log2(len(a) / count)
    entropy_b = 0
    for count in counts_b.values():
        entropy_b += (count / len(b)) * math.log2(len(b) / count)
    print("The information gain from compression is: ", entropy_a - entropy_b)

ifile = input("Enter your input filename: ")
codes = input("Enter the filename where you want to save your codes: ")
ofile = input("Enter the filename where you want your compressed document saved: ")
compress(ifile, codes, ofile)
print("Compressed code has been written to:", ofile)
