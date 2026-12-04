"""Decode the text bit stream written by `compressor.py`.

Run this script to call `decompress` with the encoded file, the same code
table used to encode it, and the output file path.
"""

def decompress(ifile, codes,ofile):
    """Decode the first line of `ifile` using `codes` and replace `ofile`.

    Each nonempty Huffman code ends at a leaf, so it cannot be the start of
    another code. Emit the corresponding symbol as soon as the accumulated
    bits match a code, then start collecting bits for the next symbol. An
    unmatched suffix produces no output.
    """
    symbol_codes = {}
    with open(codes, 'r') as f:
        for line in f:
            # Split at the last space so the symbol itself can be a space.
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
