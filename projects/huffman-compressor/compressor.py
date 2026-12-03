"""Encode text as a string of Huffman digits using a saved codebook.

Running or importing this script prompts for the input text file, the
existing codebook from huffman.cpp, and the output path. The script writes
one continuous string of text digits and prints an entropy comparison.
Keep the same codebook for decompressor.py.
"""

import math


def compress(ifile, codes, ofile):
    """Encode the text in ifile with the codebook at codes and overwrite ofile.

    Trim the input at both ends, then look up the uppercase form of each
    letter or whitespace character. Skip characters without a matching entry
    and all other characters, including punctuation and digits. Print the
    entropy difference between the trimmed input and the encoded text.
    """
    symbol_codes = {}
    with open(codes, 'r') as f:
        for line in f:
            # A row for the space character starts with two spaces. Only the
            # last one separates the character from its code.
            last_space_index = line.rfind(' ')
            if last_space_index != -1:
                symbol = line[:last_space_index]
                code = line[last_space_index + 1:].strip()
                symbol_codes[symbol] = code

    with open(ifile, 'r') as f:
        itext = f.read().strip()
    compressed = ''
    for c in itext:
        if c.isalpha() or c.isspace():
            c=c.upper()
            if c in symbol_codes:
                compressed += symbol_codes[c]
    with open(ofile, 'w') as f:
        f.write(compressed)
    entropy(itext,compressed)


def entropy(a,b):
    """Print the Shannon entropy per character of a minus that of b.

    Use each string's own character frequencies. An empty string contributes
    zero. The printed difference compares the distributions, so it does not
    measure the number of bytes saved by compressing the input.
    """
    D = {}
    E = {}
    for i in a:
        if i not in D:
            D[i]=1
        else:
            D[i]+=1
    for i in b:
        if i not in E:
            E[i]=1
        else:
            E[i]+=1
    entropya=0
    for i in D:
        entropya+=(D[i]/len(a))*math.log2((len(a)/D[i]))
    entropyb=0
    for i in E:
        entropyb+=(E[i]/len(b))*math.log2((len(b)/E[i]))
    print("The information gain from compression is: ",entropya-entropyb)


ifile = input("Enter your input filename: ")
codes = input("Enter the filename where you want to save your codes: ")
ofile = input("Enter the filename where you want your compressed document saved: ")
compress(ifile, codes, ofile)
print("Compressed code has been written to:", ofile)
