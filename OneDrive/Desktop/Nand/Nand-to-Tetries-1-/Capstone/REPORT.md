# ETCCNT301 - Nand to Tetris I: Capstone Project Report

**Project:** Make the Computer Draw a Box
**Name:** Anubhab Bhattacharjee
**Roll No.:** 2501010100
**Personal number K:** 00
**Programme:** BTech CSE Core [B], School of Engineering & Technology, K.R. Mangalam University

---

## 1. Personalised box specification

K is the last two digits of roll number 2501010100, so **K = 00**.

| Item | Formula | Value |
|---|---|---|
| Start row | K | 0 |
| Height | fixed | 20 rows (rows 0-19) |
| Width | 16 x ((K mod 4) + 1) | 16 x 1 = **16 pixels** (1 word) |
| First word address | 16384 + 32 x K | 16384 |
| Box words | 16384 + 32r, r = 0..19 | 16384, 16416, ... , 16992 |
| Assembler feature | K mod 3 | 0 -> save labels/variables to `symbols.txt` |

---

## 2. Part A - Building the computer (HDL)

`CPU.hdl`, `Memory.hdl` and `Computer.hdl` are in `hdl/`.

- **CPU.hdl** - `instruction[15]` separates A-instructions (0) from C-instructions (1). A Mux16 chooses what the A register loads (the instruction itself, or the ALU output). `instruction[5]`, `[4]`, `[3]` are the destination bits for A, D and M. `instruction[12]` selects A or M as the ALU's second input; `instruction[11..6]` are the ALU control bits. The jump bits `instruction[2..0]` are combined with the ALU flags `ng` and `zr` (and a derived "positive" flag) to load the PC; PC reset has priority over load, and load over increment.
- **Memory.hdl** - `address[13..14]` selects the device through DMux4Way / Mux4Way16: `00`,`01` -> RAM16K (0-16383), `10` -> Screen (16384-24575), `11` -> Keyboard (24576).
- **Computer.hdl** - ROM32K feeds instructions to the CPU, whose `outM`, `writeM`, `addressM` drive Memory, and Memory's output returns to `inM`.

### Hardware Simulator screenshots

The three chips were loaded in the Hardware Simulator (version 2.5):

![CPU.hdl loaded](evidence/CPU_loaded.png)
*Figure 1 - CPU.hdl loaded in the Hardware Simulator.*

![Memory.hdl loaded](evidence/Memory_loaded.png)
*Figure 2 - Memory.hdl loaded in the Hardware Simulator.*

![Computer.hdl loaded](evidence/Computer_loaded.png)
*Figure 3 - Computer.hdl loaded in the Hardware Simulator.*

### Official test results

Fill the Result column only after running each script (File -> Load Script -> Run) and seeing the status-bar message. Add the screenshot under `evidence/`.

| Test script | Result | Screenshot |
|---|---|---|
| CPU.tst | ________ | evidence/CPU_test.png |
| Memory.tst | ________ | evidence/Memory_test.png |
| ComputerAdd.tst | ________ | evidence/ComputerAdd_test.png |
| ComputerMax.tst | ________ | evidence/ComputerMax_test.png |
| ComputerRect.tst | ________ | evidence/ComputerRect_test.png |

Built-in chips used instead of my own lab chips: ________ (write "none" if none).

---

## 3. Part B - Assembler (`assembler.py`)

A two-pass Hack assembler written in Python.

- **Pass 1** removes comments, spaces and blank lines and records every label `(NAME)` with the ROM address of the next real instruction.
- **Pass 2** translates each line to 16 bits. An A-instruction becomes `0` + a 15-bit value (symbols are looked up; unseen names become variables from RAM 16, 17, 18, ...). A C-instruction becomes `111` + comp (7 bits) + dest (3 bits) + jump (3 bits) using lookup tables.
- **Extra feature (K mod 3 = 0):** all labels and variables with their addresses are written to `symbols.txt`.

For `Box.asm` the generated `symbols.txt` is:

| Name | Type | Address |
|---|---|---|
| MAIN | label | 0 |
| BLACK | label | 8 |
| DRAW | label | 10 |
| LOOP | label | 18 |
| color | variable | 16 |
| addr | variable | 17 |
| count | variable | 18 |

### Verification

- `python tests/test_assembler.py` runs 4 unit tests (Add.asm encoding, variables from 16, labels, jumps).
- The official Nand2Tetris assembler (version 2.5) was run on `Box.asm`:

![Official assembler on Box.asm](evidence/Assembler_official_Box.png)
*Figure 4 - Official assembler translating Box.asm. This is for comparison only; the submitted `Box.hack` is produced by my own `assembler.py`.*

Comparison of my output with the official output (identical = yes/no):

| Program | Identical to official? |
|---|---|
| Add.asm | ________ |
| Max.asm | ________ |
| Rect.asm | ________ |
| Pong.asm | ________ |

---

## 4. Part C - `Box.asm`

`Box.asm` polls the keyboard (`KBD`, RAM[24576]). If it is non-zero, `color` is set to -1 (all 16 bits = 1, black); otherwise 0 (white). `DRAW` sets `addr = SCREEN` (16384 + 32 x 0) and `count = 20`. `LOOP` writes `color` to RAM[addr], adds 32 to `addr` (one screen row = 32 words) and decrements `count` until it reaches 0, then jumps back to `MAIN`. The result is a 16-pixel-wide, 20-row-tall box at the top-left corner that is black while a key is held and disappears when released.

`tests/test_box_simulation.py` runs `Box.hack` on a small Hack CPU simulator and confirms exactly 20 black words at 16384 + 32r (r = 0..19) with a key pressed, and an empty screen otherwise.

Screenshot of the box in the CPU Emulator (key held), made with `Box.hack` from my own assembler:

![Box output](evidence/Box_output.png)
*Figure 5 - Box in the CPU Emulator.* (add `evidence/Box_output.png` before submitting)

---

## 5. One mistake I fixed

While [doing what: loading CPU.hdl / running Box.asm / testing the assembler], I got [the exact error or wrong behaviour you saw]. This happened because [the real cause, in your own words]. I found it by [what you checked: the error message, the line number, comparing with the official output]. I fixed it by [what you changed]. After the fix, [what now worked, such as the test passing or the box appearing].
---

## 6. Files submitted (GitHub `capstone/` folder)

`hdl/CPU.hdl`, `hdl/Memory.hdl`, `hdl/Computer.hdl`, `assembler.py`, `Box.asm`, `Box.hack`, `symbols.txt`, `tests/`, `evidence/`, `README.md`, `REPORT.md`.