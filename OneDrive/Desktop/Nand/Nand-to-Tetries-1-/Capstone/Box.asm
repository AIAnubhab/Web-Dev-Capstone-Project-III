// Box.asm
// Student : Anubhab Bhattacharjee | Roll: 2501010100 | K = 00
// Box: starts at row K=0, 20 rows tall, 16*((0 mod 4)+1) = 16 pixels wide (1 word)
// Start address = SCREEN + 32*K = 16384 + 0 = 16384
// While any key is pressed -> black box. Key released -> box disappears.

(MAIN)
    @KBD
    D=M
    @BLACK
    D;JNE           // key pressed -> go set colour to black
    @color
    M=0             // no key -> colour = white (0)
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1            // colour = black (all 16 bits = 1)

(DRAW)
    @SCREEN         // K = 0, so first row address is SCREEN + 32*0
    D=A
    @addr
    M=D             // addr = first word of the box
    @20
    D=A
    @count
    M=D             // count = 20 rows

(LOOP)
    @color
    D=M
    @addr
    A=M
    M=D             // RAM[addr] = colour (one word = 16 pixels)
    @32
    D=A
    @addr
    M=D+M           // move down one row (+32 words)
    @count
    MD=M-1          // count--
    @LOOP
    D;JGT           // repeat while count > 0
    @MAIN
    0;JMP           // go back and check keyboard again
