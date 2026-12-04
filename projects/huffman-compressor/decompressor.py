"""Recover the symbols in a Huffman digit stream written by compressor.py.

On load, this module prompts for the stream, the same codebook used for
compression, and the output path, then calls decompress(). That function
inverts the codebook to look up a symbol for each complete code and saves the
decoded text.
"""


def decompress(ifile, codes,ofile):
    """Decode the first line of ifile using codes and write the result to ofile.

    Emit a codebook symbol at each code match and discard any unmatched suffix.
    A one-symbol codebook with an empty code yields empty output.
    """
    symbol_codes = {}
    with open(codes, 'r') as f:
        for line in f:
            # Using the last space preserves a space symbol before the separator.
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
