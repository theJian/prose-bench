"""Decode the text bits written by `compressor.py`.

Run this script to supply paths to `decompress`, using the same code table
from `huffman.cpp` that the compressor used. Each table row holds a symbol
and its code. The final space on the row is the separator, so a space can
itself be the symbol.
"""


def decompress(ifile, codes,ofile):
    """Decode the first line of `ifile` with the table at `codes`.

    A Huffman code ends at a leaf of the coding tree, so a match identifies
    a complete symbol immediately. Accumulate bits until they match a code,
    emit its symbol, and start the next code. Replace `ofile` with the
    decoded symbols. Any unmatched suffix is discarded.
    """
    symbol_codes = {}
    with open(codes, 'r') as f:
        for line in f:
            last_space_index = line.rfind(' ')
            if last_space_index != -1:
                symbol = line[:last_space_index]
                code = line[last_space_index + 1:].strip()
                symbol_codes[code] = symbol
    with open(ifile, 'r') as f:
        compressed = f.readline()
    decompressed = ''
    current = ''
    for bit in compressed:
        current += bit
        if current in symbol_codes.keys():
            decompressed += symbol_codes[current]
            current = ''
    with open(ofile, 'w') as f:
        f.write(decompressed)

ifile = input("Enter your input (compressed) filename: ")
codes = input("Enter the filename where you have saved your codes: ")
ofile = input("Enter the filename where you want your decompressed document saved: ")
decompress(ifile, codes,ofile)
print("Decompressed code has been written to:", ofile)
