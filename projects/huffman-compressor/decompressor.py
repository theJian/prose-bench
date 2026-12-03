"""Decode the text digits written by compressor.py using the same codebook.

Running or importing this script prompts for the encoded input, codebook,
and output path. The output contains only the uppercase letters and
whitespace that the compressor encoded.
"""


def decompress(ifile, codes,ofile):
    """Decode the first line of ifile and overwrite ofile with its symbols.

    Read codes as a map from codes to characters. Accumulate input characters
    until the buffer matches a code, emit that symbol, and clear the buffer.
    An unmatched tail is discarded. An empty code never matches because
    matching starts only after an input character has been read.
    """
    symbol_codes = {}
    with open(codes, 'r') as f:
        for line in f:
            # Split at the last literal space to preserve a space symbol.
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
