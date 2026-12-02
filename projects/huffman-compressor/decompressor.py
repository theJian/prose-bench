"""Decode the text bits written by compressor.py using the same code table.

The output contains only the symbols that compressor.py retained.

Call `decompress(ifile, codes, ofile)` with the compressed input, the table
from huffman.cpp used to encode it, and the output path. Each table row
separates the symbol and code at the last literal space, which allows a
space to be a symbol.

The script prompts for these three paths on startup, including on import.
"""


def decompress(ifile, codes, ofile):
    """Match codes in the first input line and overwrite the destination.

    Use a prefix code table with nonempty codes so each match ends a symbol.
    The decoder accumulates characters until a code matches. If the buffer
    ceases to be a prefix of any code, the decoder keeps accumulating without
    resynchronizing. It discards any unmatched buffer at end of line. The
    output reflects the trimming, uppercasing, and filtering applied by compress.
    """
    code_to_symbol = {}
    with open(codes, 'r') as f:
        for line in f:
            last_space_index = line.rfind(' ')
            if last_space_index != -1:
                symbol = line[:last_space_index]
                code = line[last_space_index + 1:].strip()
                code_to_symbol[code] = symbol
    with open(ifile, 'r') as f:
        compressed = f.readline()
    decompressed = ''
    pending_bits = ''
    for bit in compressed:
        pending_bits += bit
        if pending_bits in code_to_symbol.keys():
            decompressed += code_to_symbol[pending_bits]
            pending_bits = ''
    with open(ofile, 'w') as f:
        f.write(decompressed)


ifile = input("Enter your input (compressed) filename: ")
codes = input("Enter the filename where you have saved your codes: ")
ofile = input("Enter the filename where you want your decompressed document saved: ")
decompress(ifile, codes, ofile)
print("Decompressed code has been written to:", ofile)
