"""Decode the text bits from compressor.py into the codebook's symbols.

Run this script and answer its prompts with the compressed file path, the
same codebook path used to encode it, and a path for the decoded text.
The prompts also run on import. The output recovers the retained uppercase
symbols. The compressor has already trimmed whitespace at both ends and
discarded punctuation and symbols absent from the codebook.

`decompress` reads the first line of bits, matches complete codes in order,
and writes the decoded text.
"""


def decompress(ifile, codes,ofile):
    """Decode the first line of `ifile` using `codes` and overwrite `ofile`.

    The final space in each codebook row separates the symbol from its code.
    A space symbol therefore begins its row with two spaces. A trailing
    sequence that never matches a complete code is silently dropped.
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
