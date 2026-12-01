"""Runs Box.hack on a tiny Hack CPU simulator. K=0 -> 20 rows x 1 word at SCREEN."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
prog = [int(l, 2) for l in open(os.path.join(HERE, "..", "Box.hack")).read().split()]
OPS = lambda D, y: {42:0,63:1,58:-1,12:D,48:y,13:~D,49:~y,15:-D,51:-y,31:D+1,55:y+1,
                    14:D-1,50:y-1,2:D+y,19:D-y,7:y-D,0:D&y,21:D|y}

def run(ram, steps=4000):
    A = D = pc = 0
    for _ in range(steps):
        i = prog[pc]
        if not i >> 15:
            A = i; pc += 1; continue
        y = ram[A] if i >> 12 & 1 else A
        t = OPS(D, y)[i >> 6 & 63]; t = ((t + 32768) & 65535) - 32768
        d, j, oldA = i >> 3 & 7, i & 7, A
        if d & 1: ram[oldA] = t
        if d & 2: D = t
        if d & 4: A = t & 65535
        jmp = j == 7 or (j & 1 and t > 0) or (j & 2 and t == 0) or (j & 4 and t < 0)
        pc = A if jmp else pc + 1
    return ram

ram = run([0] * 24577)
assert not any(ram[16384:24576]), "screen must be empty with no key"
ram = [0] * 24577; ram[24576] = 75; ram = run(ram)
black = [a for a in range(16384, 24576) if ram[a]]
assert black == [16384 + 32 * r for r in range(20)] and all(ram[a] == -1 for a in black)
print("PASS: key pressed -> 20 black words (rows 0-19, 16 px wide); no key -> blank screen")
