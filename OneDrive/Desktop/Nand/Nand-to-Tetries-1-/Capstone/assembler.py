"""
Hack Assembler (Nand to Tetris, Project 6)
Student : Anubhab Bhattacharjee | Roll: 2501010100 | K = 00
Extra feature (K mod 3 = 0): writes all labels and variables to symbols.txt

Usage: python assembler.py Prog.asm      -> creates Prog.hack and symbols.txt
"""
import sys

DEST = {"": "000", "M": "001", "D": "010", "MD": "011",
        "A": "100", "AM": "101", "AD": "110", "AMD": "111"}

JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}

# comp table: a-bit + 6 c-bits
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101", "!A": "0110001",
    "-D": "0001111", "-A": "0110011", "D+1": "0011111", "A+1": "0110111",
    "D-1": "0001110", "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}

PREDEFINED = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
              "SCREEN": 16384, "KBD": 24576}
for i in range(16):
    PREDEFINED["R%d" % i] = i


def clean(line):
    """Remove comments and all whitespace."""
    return line.split("//")[0].replace(" ", "").replace("\t", "").strip()


def first_pass(lines):
    """Pass 1: record label addresses, return list of real instructions."""
    symbols = dict(PREDEFINED)
    labels = {}
    instructions = []
    for raw in lines:
        line = clean(raw)
        if not line:
            continue
        if line.startswith("(") and line.endswith(")"):
            name = line[1:-1]
            symbols[name] = len(instructions)   # address of next instruction
            labels[name] = len(instructions)
        else:
            instructions.append(line)
    return symbols, labels, instructions


def encode_c(line):
    dest, comp, jump = "", line, ""
    if "=" in comp:
        dest, comp = comp.split("=", 1)
    if ";" in comp:
        comp, jump = comp.split(";", 1)
    return "111" + COMP[comp] + DEST[dest] + JUMP[jump]


def second_pass(instructions, symbols):
    """Pass 2: translate to 16-bit binary; allocate variables from 16."""
    out = []
    variables = {}
    next_var = 16
    for line in instructions:
        if line.startswith("@"):
            sym = line[1:]
            if sym.isdigit():
                value = int(sym)
            else:
                if sym not in symbols:
                    symbols[sym] = next_var
                    variables[sym] = next_var
                    next_var += 1
                value = symbols[sym]
            out.append(format(value, "016b"))
        else:
            out.append(encode_c(line))
    return out, variables


def write_symbols(labels, variables, path="symbols.txt"):
    """Extra feature (K mod 3 = 0)."""
    with open(path, "w") as f:
        f.write("LABELS\n")
        for name, addr in labels.items():
            f.write("%s = %d\n" % (name, addr))
        f.write("\nVARIABLES\n")
        for name, addr in variables.items():
            f.write("%s = %d\n" % (name, addr))


def main():
    if len(sys.argv) != 2 or not sys.argv[1].endswith(".asm"):
        print("Usage: python assembler.py Prog.asm")
        sys.exit(1)
    asm_path = sys.argv[1]
    with open(asm_path) as f:
        lines = f.readlines()

    symbols, labels, instructions = first_pass(lines)
    binary, variables = second_pass(instructions, symbols)

    hack_path = asm_path[:-4] + ".hack"
    with open(hack_path, "w") as f:
        f.write("\n".join(binary) + "\n")
    write_symbols(labels, variables)
    print("Wrote %s (%d instructions) and symbols.txt" % (hack_path, len(binary)))


if __name__ == "__main__":
    main()
