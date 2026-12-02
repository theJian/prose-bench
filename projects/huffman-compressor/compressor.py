"""Encode a text file as Huffman bits using a code table from huffman.cpp.

The file used to generate the table can differ from the file being encoded.
compress trims surrounding whitespace, silently omits symbols missing from
the table, and writes one line of bits without a newline. Give
decompressor.py the bit file and the same table to recover the retained
symbols, with letters uppercased.

After writing, compress calls entropy to compare the source and bit text.
Loading this module runs the CLI prompts.
"""

import math


def compress(ifile, codes, ofile):
    """Encode the text at ifile and write the bits to ofile.

    All arguments are file paths. Pass the code table file written by main
    in huffman.cpp as codes.

    Strip surrounding whitespace from the source, uppercase letters, and
    encode only letters and whitespace with entries in the table.
    Writing replaces any existing contents of ofile. The function then
    reports the entropy difference. Choose an output file separate from
    the code table so the decoder can still read it.
    """
    symbol_codes = {}
    with open(codes, 'r') as table_file:
        for line in table_file:
            # The last literal space separates the symbol from its code.
            # A row such as "  10" uses its first space as the symbol.
            separator = line.rfind(' ')
            if separator != -1:
                symbol = line[:separator]
                code = line[separator + 1:].strip()
                symbol_codes[symbol] = code

    with open(ifile, 'r') as source_file:
        source_text = source_file.read().strip()
    encoded_bits = ''
    for character in source_text:
        if character.isalpha() or character.isspace():
            symbol = character.upper()
            if symbol in symbol_codes:
                encoded_bits += symbol_codes[symbol]
    with open(ofile, 'w') as output_file:
        output_file.write(encoded_bits)
    entropy(source_text, encoded_bits)


def entropy(a, b):
    """Print the empirical Shannon entropy of a minus that of b.

    Each entropy is measured in bits per character of its own string. The
    compressor compares the stripped source before filtering or uppercasing
    with the written sequence of '0' and '1' characters.
    """
    first_counts = {}
    second_counts = {}
    for character in a:
        first_counts[character] = first_counts.get(character, 0) + 1
    for character in b:
        second_counts[character] = second_counts.get(character, 0) + 1
    first_entropy = 0
    for count in first_counts.values():
        first_entropy += (count / len(a)) * math.log2(len(a) / count)
    second_entropy = 0
    for count in second_counts.values():
        second_entropy += (count / len(b)) * math.log2(len(b) / count)
    print("The information gain from compression is: ", first_entropy - second_entropy)


ifile = input("Enter your input filename: ")
codes = input("Enter the filename where you have saved your codes: ")
ofile = input("Enter the filename where you want your compressed document saved: ")
compress(ifile, codes, ofile)
print("Compressed code has been written to:", ofile)
