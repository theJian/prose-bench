"""Trim, uppercase, and filter source text before encoding it as text bits.

Call `compress(ifile, codes, ofile)` with the source, the table produced by
huffman.cpp, and the output path. Keep the table for decompressor.py. Each
table row separates the symbol and code at the last literal space, which
allows a space to be a symbol.

After writing the bits, compress calls `entropy(a, b)` with the trimmed input
as a and the encoded output as b. It prints the empirical Shannon entropy of
a minus that of b. Each entropy measures its string's character distribution
in bits per character. File sizes are outside the calculation.

The script prompts for these three paths on startup, including on import.
"""

import math


def compress(ifile, codes, ofile):
    """Strip leading and trailing whitespace, then encode the remaining text.

    Encode only letters and whitespace whose uppercase form is in the table.
    Overwrite the destination with the resulting 0 and 1 characters.
    """
    symbol_to_code = {}
    with open(codes, 'r') as f:
        for line in f:
            last_space_index = line.rfind(' ')
            if last_space_index != -1:
                symbol = line[:last_space_index]
                code = line[last_space_index + 1:].strip()
                symbol_to_code[symbol] = code

    with open(ifile, 'r') as f:
        source_text = f.read().strip()
    compressed = ''
    for character in source_text:
        if character.isalpha() or character.isspace():
            symbol = character.upper()
            if symbol in symbol_to_code:
                compressed += symbol_to_code[symbol]
    with open(ofile, 'w') as f:
        f.write(compressed)
    entropy(source_text, compressed)


def entropy(a, b):
    """Print the empirical Shannon entropy of a minus that of b in bits per character."""
    first_counts = {}
    second_counts = {}
    for character in a:
        if character not in first_counts:
            first_counts[character] = 1
        else:
            first_counts[character] += 1
    for character in b:
        if character not in second_counts:
            second_counts[character] = 1
        else:
            second_counts[character] += 1
    first_entropy = 0
    for count in first_counts.values():
        first_entropy += (count / len(a)) * math.log2(len(a) / count)
    second_entropy = 0
    for count in second_counts.values():
        second_entropy += (count / len(b)) * math.log2(len(b) / count)
    print("The information gain from compression is: ", first_entropy - second_entropy)


ifile = input("Enter your input filename: ")
codes = input("Enter the path to your existing code table: ")
ofile = input("Enter the filename where you want your compressed document saved: ")
compress(ifile, codes, ofile)
print("Compressed code has been written to:", ofile)
