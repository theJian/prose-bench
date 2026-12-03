"""Encode source text with the Huffman codebook built by huffman.cpp.

The script prompts at load time for source, codebook, and output paths.
At the prompt about where to save codes, enter the existing codebook path.
Keep it with the output file of literal 0 and 1 characters for decompressor.py,
which recovers the normalized characters that were encoded.

compress reads the source and codebook, writes the bit file, and calls
entropy to report the change in character entropy.
"""

import math


def compress(ifile, codes, ofile):
    """Overwrite ofile with the encoded text bits and print the entropy change.

    Use a separate file for ofile to preserve ifile and codes.
    Read symbol and code pairs from codes, using the last space in each row
    as the separator so a literal space can be a symbol. Strip leading and
    trailing whitespace from ifile's text, keep letters and whitespace, and
    look up each character in uppercase. Skip characters absent from the
    codebook. Report entropy using the stripped text before character filtering.
    File I/O errors propagate to the caller.
    """
    symbol_codes = {}
    with open(codes, 'r') as codebook_file:
        for line in codebook_file:
            last_space_index = line.rfind(' ')
            if last_space_index != -1:
                symbol = line[:last_space_index]
                code = line[last_space_index + 1:].strip()
                symbol_codes[symbol] = code

    with open(ifile, 'r') as source_file:
        source_text = source_file.read().strip()
    bit_text = ''
    for symbol in source_text:
        if symbol.isalpha() or symbol.isspace():
            symbol = symbol.upper()
            if symbol in symbol_codes:
                bit_text += symbol_codes[symbol]
    with open(ofile, 'w') as bit_file:
        bit_file.write(bit_text)
    entropy(source_text, bit_text)


def entropy(a, b):
    """Print Shannon entropy of a minus that of b in bits per character.

    Use each string's own character frequencies and treat empty strings as
    having zero entropy.
    """
    counts_a = {}
    counts_b = {}
    for character in a:
        counts_a[character] = counts_a.get(character, 0) + 1
    for character in b:
        counts_b[character] = counts_b.get(character, 0) + 1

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
