
# Nand2Tetris I – Capstone Project
## Building a Hack Computer, Developing a Two-Pass Assembler & Drawing a Personalized Box

![Nand2Tetris](https://img.shields.io/badge/Nand2Tetris-Project%20I-blue)
![Language](https://img.shields.io/badge/Python-3.x-yellow)
![HDL](https://img.shields.io/badge/Hardware-HDL-orange)
![Architecture](https://img.shields.io/badge/Architecture-Hack-green)

---

## Student Information

| Field | Details |
|---|---|
| Student Name | Anubhab Bhattacharjee |
| Roll Number | 2501010100 |
| Programme | B.Tech CSE Core [B] |
| University | K.R. Mangalam University |
| Course | ETCCNT301 – NAND to Tetris I |
| K Value | 00 |

---

# 1. Project Overview

This capstone project is based on the Nand2Tetris computer architecture and Hack platform.

The project demonstrates the implementation and understanding of computer hardware, machine language, assembly programming, and software execution.

It is divided into three major parts:

**Part A – Hack Computer Architecture (HDL)**

Implementation of the CPU, Memory, and Computer chips using Hardware Description Language (HDL).

**Part B – Hack Assembler (Python)**

Development of a two-pass assembler that translates Hack assembly language instructions into 16-bit binary machine instructions.

**Part C – Personalized Box Drawing Program**

Development of a Hack assembly program that draws a personalized rectangular box on the Hack screen based on the student's roll number.

The project also includes automated Python tests, project documentation, and viva preparation notes.

---

# 2. Project Specifications

The personalized box is designed using the last two digits of the student's roll number.

| Specification | Value |
|---|---|
| Roll Number | 2501010100 |
| K | 00 |
| Starting Row | 0 |
| Box Height | 20 Rows |
| Box Width | 16 Pixels |
| Screen Memory Start | 16384 |
| Row Offset | 32 Words |
| Extra Assembler Feature | Symbol Table Generation |

### Box Dimensions

The width is calculated using:

Width = 16 × ((K mod 4) + 1)

For K = 00:

Width = 16 × ((0 mod 4) + 1)

Width = 16 pixels.

The height is 20 rows.

### Starting Memory Address

The Hack screen starts at memory address 16384.

Starting address = 16384 + (32 × K)

For K = 0:

Starting address = 16384.

Each screen row contains 512 pixels, represented by 32 memory words.

Therefore, the box occupies:

RAM[16384 + 32 × r], where r = 0 to 19.

---

# 3. Project Directory Structure

```text
capstone/
│
├── assembler.py
│
├── Box.asm
├── Box.hack
├── symbols.txt
│
├── hdl/
│   ├── CPU.hdl
│   ├── Memory.hdl
│   └── Computer.hdl
│
├── tests/
│   ├── test_assembler.py
│   └── test_box_simulation.py
│
├── evidence/
│   └── PUT_YOUR_SCREENSHOTS_HERE.txt
│
├── README.md
├── REPORT.md
├── RUN.md
└── VIVA_NOTES.md
```

---

# 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Developing the Hack assembler |
| Hack Assembly | Writing the box drawing program |
| HDL | Designing computer hardware components |
| Nand2Tetris Hardware Simulator | Testing HDL chips |
| Nand2Tetris CPU Emulator | Executing Hack machine code |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

---

# 5. Part A – Hack Computer Architecture

The first part focuses on implementing the basic components of the Hack computer.

Three HDL files are included in the `hdl/` directory.

## 5.1 CPU.hdl

The CPU is responsible for executing Hack machine instructions.

Its main responsibilities include:

- Reading and decoding instructions.
- Performing arithmetic and logical operations.
- Managing the A and D registers.
- Reading data from memory.
- Writing data to memory.
- Controlling program execution through jump instructions.

The CPU uses components such as:

- ARegister
- DRegister
- ALU
- PC
- Mux16
- Logic gates

## 5.2 Memory.hdl

The Memory chip connects the different memory components of the Hack computer.

It includes:

- RAM16K
- Screen
- Keyboard

The memory address determines which component is accessed.

| Address Range | Component |
|---|---|
| 0–16383 | RAM16K |
| 16384–24575 | Screen |
| 24576 | Keyboard |

## 5.3 Computer.hdl

The Computer chip combines the major hardware components.

It connects:

- CPU
- Memory
- ROM32K

The CPU fetches instructions from ROM32K, executes them, and communicates with Memory.

The reset input allows the computer to restart program execution.

## HDL Testing

The official Nand2Tetris Hardware Simulator can be used to test the HDL components.

Recommended test scripts:

1. CPU.tst
2. Memory.tst
3. ComputerAdd.tst
4. ComputerMax.tst
5. ComputerRect.tst

The official test scripts and their corresponding comparison files must be obtained from the Nand2Tetris distribution.

Place the HDL files and test files together in a suitable test directory before running the tests.

---

# 6. Part B – Hack Assembler Using Python

The second part implements a Hack assembler using Python.

The assembler converts Hack assembly language instructions into their corresponding 16-bit binary machine code.

File: `assembler.py`

## 6.1 Two-Pass Assembler

The assembler uses two passes.

### Pass 1 – Symbol Resolution

The first pass:

- Reads the assembly source file.
- Removes comments and blank lines.
- Identifies labels.
- Records label addresses.
- Stores predefined symbols.

Examples of predefined symbols:

| Symbol | Address |
|---|---:|
| SP | 0 |
| LCL | 1 |
| ARG | 2 |
| THIS | 3 |
| THAT | 4 |
| SCREEN | 16384 |
| KBD | 24576 |

The assembler also supports registers R0 to R15.

### Pass 2 – Instruction Translation

The second pass:

- Translates A-instructions.
- Translates C-instructions.
- Resolves labels.
- Allocates memory addresses to new variables.
- Generates 16-bit binary machine instructions.

Variables are allocated starting from RAM address 16.

For example:

```asm
@2
D=A
@3
D=D+A
@0
M=D
```

The assembler converts these instructions into 16-bit binary machine code.

## 6.2 Extra Feature – Symbol Table Generation

An additional feature is implemented based on:

K mod 3 = 0

Since K = 00:

0 mod 3 = 0

Therefore, the assembler generates an additional file named:

`symbols.txt`

It contains the labels and variables with their corresponding addresses.

Example:

```text
LABELS
MAIN = 0
BLACK = 8
DRAW = 10
LOOP = 18

VARIABLES
color = 16
addr = 17
count = 18
```

---

# 7. Part C – Personalized Box Drawing Program

File: `Box.asm`

The third part implements a personalized box drawing program using Hack Assembly Language.

The program continuously checks the keyboard input.

### Working Principle

1. The program checks the keyboard memory address (KBD).
2. If a key is pressed, the color variable is set to -1.
3. If no key is pressed, the color variable is set to 0.
4. The program initializes the screen memory address.
5. It writes the selected color to 20 screen rows.
6. The address increases by 32 words after each row.
7. The loop repeats continuously.

### Important Assembly Instructions

| Instruction | Purpose |
|---|---|
| @KBD | Access keyboard memory |
| D=M | Read keyboard input |
| M=-1 | Set black color |
| M=0 | Set white color |
| @SCREEN | Access screen memory |
| M=D | Write color to screen |
| M=D+M | Move to the next screen row |
| M=M-1 | Decrease row counter |
| D;JGT | Continue while counter is positive |

### Box Appearance

When a key is pressed:

- A black rectangular box appears.
- The box starts from row 0.
- The box is 20 rows tall.
- The box is 16 pixels wide.

When the key is released:

- The program changes the color to white.
- The previously drawn box disappears.

---

# 8. Installation and Setup

## Requirements

Before running the project, install:

1. Python 3
2. Visual Studio Code
3. Nand2Tetris Software Suite
4. Java Runtime Environment, if required by your Nand2Tetris distribution

Python can be downloaded from:

https://www.python.org/downloads/

Nand2Tetris software can be downloaded from:

https://www.nand2tetris.org/software

Verify Python installation:

```bash
python --version
```

---

# 9. How to Run the Project

Open the project folder in Visual Studio Code.

Open the integrated terminal:

```text
Ctrl + `
```

Make sure the terminal is inside the `capstone` directory.

## Step 1 – Run the Assembler

```bash
python assembler.py Box.asm
```

Expected generated files:

```text
Box.hack
symbols.txt
```

The assembler prints the number of generated machine instructions.

## Step 2 – Run Assembler Tests

```bash
python tests/test_assembler.py -v
```

The tests verify:

- Correct translation of assembly instructions.
- Variable allocation.
- Label resolution.
- Jump instruction encoding.

## Step 3 – Run Box Simulation Test

```bash
python tests/test_box_simulation.py
```

This test executes the generated Box.hack program using a small Python Hack CPU simulation.

It checks:

- Screen remains blank when no key is pressed.
- Twenty screen words become black when a key is pressed.
- The correct screen memory addresses are updated.
- Each row is separated by 32 memory words.

## Step 4 – Run HDL Tests

Open the Nand2Tetris Hardware Simulator.

Load the appropriate test scripts from the official Nand2Tetris Project 5 distribution.

Run:

```text
CPU.tst
Memory.tst
ComputerAdd.tst
ComputerMax.tst
ComputerRect.tst
```

Check the comparison output after each test.

## Step 5 – Run the Box Program in CPU Emulator

Open:

```text
CPUEmulator.bat
```

Follow these steps:

1. Load the `Box.hack` file.
2. Select No Animation.
3. Click Run.
4. Press and hold a keyboard key.
5. Observe the black rectangular box.
6. Release the key.
7. Observe the cleared screen.

---

# 10. Automated Testing

The project contains two Python test files.

### Test 1 – test_assembler.py

This test file checks the assembler implementation.

It contains four test cases:

| Test Case | Description |
|---|---|
| test_add | Checks A-instruction and C-instruction translation |
| test_variables_start_at_16 | Checks variable allocation |
| test_labels | Checks label resolution |
| test_jumps | Checks jump instruction encoding |

### Test 2 – test_box_simulation.py

This test executes the Box.hack program in a small Hack CPU simulation.

It checks the screen memory output under two conditions:

| Condition | Expected Result |
|---|---|
| No key pressed | Screen remains blank |
| Key pressed | 20 black words appear |

Run both test files using:

```bash
python tests/test_assembler.py -v
python tests/test_box_simulation.py
```

---

# 11. Project Output and Evidence

The `evidence/` directory is reserved for screenshots collected during testing.

Recommended screenshots:

| Screenshot | Description |
|---|---|
| CPU_test.png | CPU HDL test result |
| Memory_test.png | Memory HDL test result |
| ComputerAdd_test.png | Computer addition test |
| ComputerMax_test.png | Computer maximum test |
| ComputerRect_test.png | Computer rectangle test |
| Box_output.png | Personalized box in CPU Emulator |

Save actual screenshots in the `evidence/` directory.

Do not include placeholder images as test evidence.

---

# 12. Learning Outcomes

Through this capstone project, the following concepts are demonstrated:

- Understanding the Hack computer architecture.
- Understanding CPU and memory organization.
- Working with Hardware Description Language.
- Understanding machine instructions.
- Implementing a two-pass assembler.
- Understanding symbol tables and memory allocation.
- Working with assembly language.
- Understanding screen memory mapping.
- Executing machine code using the CPU Emulator.
- Writing automated Python tests.

---

# 13. Project Limitations and Verification Notes

- The official HDL test results must be recorded after running the corresponding Hardware Simulator scripts.
- The official `.tst` and `.cmp` files are not included in this project archive.
- Hardware Simulator and CPU Emulator screenshots must be added separately.
- The comparison of the custom assembler with the official assembler should be completed and documented separately.
- The project report should contain only tests and mistakes that were actually verified or experienced.

---

# 14. References

1. Nand2Tetris Official Website  
   https://www.nand2tetris.org/

2. Nand2Tetris Software Suite  
   https://www.nand2tetris.org/software

3. The Elements of Computing Systems – Nisan and Schocken

4. Hack Computer Platform and Assembly Language Documentation

---

# Author

**Anubhab Bhattacharjee**

B.Tech Computer Science and Engineering  
K.R. Mangalam University

Roll Number: 2501010100

**Course:** ETCCNT301 – NAND to Tetris I

---

*End of Project Documentation*
