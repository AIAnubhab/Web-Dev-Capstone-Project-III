import os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
ASM = os.path.join(HERE, "..", "assembler.py")

def assemble(src):
    d = tempfile.mkdtemp()
    p = os.path.join(d, "T.asm")
    open(p, "w").write(src)
    subprocess.run([sys.executable, ASM, p], cwd=d, check=True, capture_output=True)
    return open(os.path.join(d, "T.hack")).read().split(), open(os.path.join(d, "symbols.txt")).read()

class T(unittest.TestCase):
    def test_add(self):
        out, _ = assemble("@2\nD=A\n@3\nD=D+A\n@0\nM=D\n")
        self.assertEqual(out, ["0000000000000010","1110110000010000","0000000000000011",
                               "1110000010010000","0000000000000000","1110001100001000"])
    def test_variables_start_at_16(self):
        out, sym = assemble("@i\nM=1\n@j\nM=1\n")
        self.assertEqual(out[0], format(16, "016b")); self.assertEqual(out[2], format(17, "016b"))
        self.assertIn("i = 16", sym); self.assertIn("j = 17", sym)
    def test_labels(self):
        out, sym = assemble("(LOOP)\n@LOOP\n0;JMP\n")
        self.assertEqual(out[0], "0" * 16); self.assertIn("LOOP = 0", sym)
    def test_jumps(self):
        out, _ = assemble("D;JNE\n0;JMP\n")
        self.assertEqual(out, ["1110001100000101", "1110101010000111"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
