"""Decode the one-line bit file written by compressor.py.

decompress needs the same code table from huffman.cpp that the compressor
used. It writes the retained symbols as uppercase letters and whitespace.
Loading this module runs the CLI prompts.
"""


def decompress(ifile, codes, ofile):
    """Decode the first line of ifile and write the matched symbols to ofile.

    All arguments are file paths. Pass the code table file written by main
    in huffman.cpp as codes.

    Writing replaces any existing contents of ofile. Use a separate output
    file to keep the bit file and table for future decodes.

    Generated codes are prefix-free. Each complete code is distinct from the
    beginning of any longer code, so the decoder emits a symbol as soon as
    its code matches.

    The decoder trusts the table, so a mismatched table can yield incorrect
    text. If the accumulated characters cannot begin any code, they and the
    rest of the line silently produce no output. An incomplete code at the
    end of the line also produces no output.
    """
    symbols_by_code = {}
    with open(codes, 'r') as table_file:
        for line in table_file:
            # The last literal space separates the symbol from its code.
            # A row such as "  10" uses its first space as the symbol.
            separator = line.rfind(' ')
            if separator != -1:
                symbol = line[:separator]
                code = line[separator + 1:].strip()
                symbols_by_code[code] = symbol

    with open(ifile, 'r') as bit_file:
        encoded_bits = bit_file.readline()
    decoded_text = ''
    pending_bits = ''
    for bit in encoded_bits:
        pending_bits += bit
        if pending_bits in symbols_by_code:
            decoded_text += symbols_by_code[pending_bits]
            pending_bits = ''
    with open(ofile, 'w') as output_file:
        output_file.write(decoded_text)


ifile = input("Enter your input (compressed) filename: ")
codes = input("Enter the filename where you have saved your codes: ")
ofile = input("Enter the filename where you want your decompressed document saved: ")
decompress(ifile, codes, ofile)
print("Decompressed code has been written to:", ofile)
