"""Decode the continuous bit string written by `compressor.py`.

`decompress` reads the same table used for encoding, with one symbol and
its code per line separated by a space, and looks up each code by its bits.
"""


def decompress(ifile, codes,ofile):
    """Decode the first line of `ifile` using `codes` and replace `ofile`.

    Huffman codes end at leaves, so a complete match cannot be the prefix
    of a longer code. Emit the matched symbol and start a fresh code with
    the next bit. Any unmatched suffix is discarded.
    """
    symbol_codes = {}
    with open(codes, 'r') as f:
        for line in f:
            # Splitting at the last space preserves a literal space symbol.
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
