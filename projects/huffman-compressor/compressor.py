"""Encode text as a stream of Huffman bits using an existing codebook.

Run this script and answer its prompts with a source text path, an existing
codebook path, and a compressed output path. For the second prompt, give
the codebook already saved by huffman.cpp. The prompts also run on import.
Supply the same codebook and the resulting bit stream to decompressor.py.
Compression strips whitespace from both ends and keeps only letters and
whitespace with a code after uppercasing. Decoding recovers those retained
symbols in uppercase.

`compress` writes the bit stream and calls `entropy` to print the difference
in empirical entropy between the trimmed source and the emitted bits.
"""

import math
def compress(ifile, codes, ofile):
    """Overwrite `ofile` with literal `0` and `1` characters.

    `ifile` is the source text path. `codes` is the existing codebook path.
    The final space in each table row separates the symbol from its code.
    For example, each ␠ below stands for one literal space.

        A␠1
        ␠␠0

    The second row gives the space character the code 0. Input from `ifile`
    is stripped at both ends. Only letters and whitespace with an uppercase
    form in the table contribute bits.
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
    """Print the entropy of sequence `a` minus that of `b`, in bits per symbol."""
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
