"""Decode the plain text bit stream written by compressor.py.

Running or importing this module prompts for the bit stream, the same saved
codebook from ``huffman.cpp`` that the encoder used and an output path, then
calls ``decompress``. With nonempty, prefix-free codes, the output is the
encoder's uppercased and filtered text.
"""


def decompress(ifile, codes, ofile):
    """Decode the first line of ``ifile`` with the codebook at ``codes``.

    The codebook uses one literal symbol, one space separator and its code
    per row. Use nonempty codes, with no code a prefix of another. Emit a
    symbol as soon as the accumulated bits match a code. Discard any
    unmatched suffix without validating the stream.

    After reading both inputs, replace ``ofile`` with the decoded text.
    Use a separate output path to retain the input files.
    """
    symbols_by_code = {}
    with open(codes, 'r') as f:
        for line in f:
            last_space_index = line.rfind(' ')
            if last_space_index != -1:
                symbol = line[:last_space_index]
                code = line[last_space_index + 1:].strip()
                symbols_by_code[code] = symbol
    with open(ifile, 'r') as f:
        compressed = f.readline()
    decompressed = ''
    pending_code = ''
    for bit in compressed:
        pending_code += bit
        if pending_code in symbols_by_code.keys():
            decompressed += symbols_by_code[pending_code]
            pending_code = ''
    with open(ofile, 'w') as f:
        f.write(decompressed)

ifile = input("Enter your input (compressed) filename: ")
codes = input("Enter the filename where you have saved your codes: ")
ofile = input("Enter the filename where you want your decompressed document saved: ")
decompress(ifile, codes,ofile)
print("Decompressed code has been written to:", ofile)
