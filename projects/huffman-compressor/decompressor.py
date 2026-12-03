"""Recover the encoded characters from the text bits written by compressor.py.

The script prompts at load time for the bit file, the same huffman.cpp
codebook used to encode it, and an output path. decompress reads the codebook
into a code-to-symbol map and uses it to write the decoded text.
"""


def decompress(ifile, codes, ofile):
    """Overwrite ofile with the characters decoded from ifile's first line.

    Use a separate file for ofile to preserve ifile and codes.
    Read the codebook from codes, keeping the symbol as written before the
    last space in each row. Use nonempty codes with no code starting with
    another code. Emit a symbol as soon as the accumulated bits match a code,
    then start a new match. Discard any unmatched suffix at the end of the
    line. File I/O errors propagate to the caller.
    """
    symbols_by_code = {}
    with open(codes, 'r') as codebook_file:
        for line in codebook_file:
            last_space_index = line.rfind(' ')
            if last_space_index != -1:
                symbol = line[:last_space_index]
                code = line[last_space_index + 1:].strip()
                symbols_by_code[code] = symbol

    with open(ifile, 'r') as bit_file:
        bit_line = bit_file.readline()
    decoded_text = ''
    pending_code = ''
    for bit in bit_line:
        pending_code += bit
        if pending_code in symbols_by_code:
            decoded_text += symbols_by_code[pending_code]
            pending_code = ''
    with open(ofile, 'w') as output_file:
        output_file.write(decoded_text)

ifile = input("Enter your input (compressed) filename: ")
codes = input("Enter the filename where you have saved your codes: ")
ofile = input("Enter the filename where you want your decompressed document saved: ")
decompress(ifile, codes, ofile)
print("Decompressed code has been written to:", ofile)
