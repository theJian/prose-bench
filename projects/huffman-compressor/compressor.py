"""Write text as a stream of Huffman digits using a saved codebook.

On load, this module prompts for the source, codebook from huffman.cpp, and
output paths, then calls compress(). That function writes the digit stream
and calls entropy() to report the difference in character entropy.
decompressor.py needs the same codebook to recover the encoded symbols.
"""

import math


def compress(ifile, codes, ofile):
    """Read ifile and write its Huffman codes to ofile as literal digits.

    Strip outer whitespace and keep letters and whitespace. Uppercase each
    retained character and skip it if the result has no entry in codes.
    Print the entropy difference between the stripped source and digit stream.
    """
    symbol_codes = {}
    with open(codes, 'r') as f:
        for line in f:
            # Using the last space preserves a space symbol before the separator.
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
    """Print the Shannon entropy of a minus that of b, in bits per character."""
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
