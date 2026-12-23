# Bram Stoker's Dracula (Europe), CRC32 1B10A951, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - $0004-$0037 are zero bytes that no code reaches; RST $08 is free and is the io vector.
#   No code reads them either; the only store there is the delay store into $0007 (below).
#   The game has no RST of its own: the RST $08 at $030A and the RST $38 at $00EB that the scan
#   lists are operand bytes of the instructions at $0308 and $00EA.
# - LD ($0007),A, between the VDP writes of many routines, is a delay: a store into ROM that a
#   Master System ignores. On the Next it changes cart byte $0007, which no code runs or reads.
# - $00B0-$02FF is a development monitor, entered from the demo recorder at $07C5 when its
#   buffer is full. The recorder runs only with $C5B0 = 1, and the game stores only 0 and 2 there
#   ($1BF5, $1CC2, $530B). Its VDP and mapper sites are patched as code. Its store
#   LD ($8000),A at $02C2 writes the development hardware, not a Codemasters mapper: no line.
# - The table at $0FAF, read by $1017 with bank 6 in slot 2, points to sound calls in bank 6
#   ($A146-$A34A) that only load DE and call the sound driver at $8000. They have no I/O.
# - Code that no call, jump or table in the cart names, patched as code: the VDP routines at
#   $0C41 (read address), $1058 (VRAM write) and $1721-$1749 (one CRAM write); and in bank 6,
#   after the sound driver, a sound test's VDP and joypad routines ($84F2-$86F0).
# - $0F77 is a CPU delay loop: B units of 69,800 T-states. It times the intro screens, the
#   title, the stage screens, the fades and the pauses between them, and on the Next it ran
#   several times too fast. On the reference a unit takes 21.0-21.6 ms with the frame
#   handler's time in it while music plays ($C650 = 1), 19.6-20.4 ms otherwise. Page 0 dly
#   waits that long in the Next's video lines (330 or 305 a unit), counted from the call, so a
#   one-unit wait in a fade step takes a whole unit and not the rest of a frame. It keeps A, BC, DE and HL and returns with Z set, as the loop does.
# - Stores into ROM: a Master System drops them, but on the Next the cart is in RAM.
#   - The stage set-up clears $C5B5-$C69D at $5173, so the sprite list pointer $C64E is 0
#     when the first play step builds the list ($11E1: $1449 and $5082 store through it).
#     That wrote $0000-$002A, over the io vector, and the game crashed at its next I/O trap.
#     The cave at $0026, called in place of CALL $2F94 at $5180, points $C64E at $C300
#     first, so that step's list goes where no code reads it, as it goes into ROM on a
#     Master System, and the sprite table shows what $C200 held before. $C300-$C37F has no
#     reads or writes in reference runs of play and of each scene started with $C53A set
#     (scenes 1, 3-6, 8 and 9); in scenes 2 and 7 started that way the name table column
#     and row loops read the map past its edges, in a stride that reaches every part of
#     memory, cart ROM included. The low byte 0 keeps the list builders' checks against
#     $BD as at $0000. The first step's list is 25-43 bytes in those runs.
#   - The sound driver in bank 6 stores into $BF80-$BF87 with IX at $C000-$C003
#     (LD (IX-$7C),A at $8031 and $809A, LD (IX-$80),A at $8280) and reads them back
#     (CP (IX-$7C) at $8094, LD A,(IX-$80) at $832D). On a Master System those reads
#     give the ROM's 0. The three stores become NOPs, so they give 0 on the Next too.
#   - The delay stores into $0007 (above) are the only other stores into ROM in the
#     10-minute reference log.
# - $6041 plays a speech sample with interrupts off: 4,080 bytes, two volume nibbles each,
#   timed by DJNZ loops (LD B,$20 at $607E, LD B,$25 at $6094), about 1,110 T-states a byte:
#   1.28 s on a 50 Hz Master System. On the Next it took 1.04 s, so the voice was high. With
#   $3F and $44 it takes 1.278 s.
# - $0C73 uploads tiles: B blocks of 128 bytes, each byte sent to the VDP as the byte at
#   $7C00 + itself, one OUT ($BE),A a byte in an unrolled loop. Through the runtime the passes
#   of one frame cost up to 457,000 cycles and took play frames over 100%. Page 0 tup translates each
#   block into a buffer and writes it with one jt_vwrite call.
# - The frame work at $0837 writes the new name table column ($09AF, 25 cells) and row
#   ($0A29, 32 cells) with interrupts off, and only then the scroll registers ($0864). Through
#   the runtime the two loops took the scroll write into the next picture (beam line 60-133),
#   and the picture tore at a line that changed from frame to frame. Page 0 col and row write
#   each with at most two jt_vwrite calls.
# - $052E uploads the sprite table with interrupts off: every Y byte first, then the X and
#   tile pairs. When a frame's work ran late, the runtime's once-a-frame work came at a trap
#   between the two loops, and the Next showed the new Y bytes with the old pairs for a frame:
#   the status bar sprites jumped around the screen. The work can also run at the exit of a
#   jt_vwrite call, so page 0 spr keeps a copy of the table and writes both parts with one
#   jt_vwrite call.
# - The I/O byte patterns in banks 1, 2, 4, 5 and 7-14 are graphics and data: no code runs there.
name Bram Stoker's Dracula
cart 1B10A951
hz 50		; No-Intro region Europe
vector 08 io
asm 003A6 2   ; IM 1 -> IM 2
    im 2
endasm
asm 00F77 5    ; the delay loop $0F77 (B units of 16 x 256 NOP; DJNZ passes, 69,800 T-states each), through page 0 (dly)
    rst $08
    db far_io, pg_dly, ent_dly
    ret
endasm
asm 05180 3    ; CALL $2F94 in the stage set-up, after the RAM clear at $5173
    call $0026
endasm
asm 00026 9    ; points the sprite list at $C300, then the call the set-up had
    ld hl,$C300
    ld ($C64E),hl
    jp $2F94
endasm
asm 18031 3    ; LD (IX-$7C),A in the sound driver: a store into ROM ($BF84-$BF87)
    nop
    nop
    nop
endasm
asm 1809A 3    ; LD (IX-$7C),A: a store into ROM ($BF84-$BF87)
    nop
    nop
    nop
endasm
asm 18280 3    ; LD (IX-$80),A: a store into ROM ($BF80-$BF83)
    nop
    nop
    nop
endasm
asm 0607E 2    ; LD B,$20: the delay of the speech sample's first nibble
    ld b,$3F
endasm
asm 06094 2    ; LD B,$25: the delay of its second nibble
    ld b,$44
endasm
asm 0052E 7    ; DI; then the sprite table upload of $051D, through page 0 (spr)
    rst $08
    db far_io, pg_spr, ent_spr
    jp $0572
endasm
asm 009FD 5    ; the column loop of $09AF from LD B,$1A: 25 cells, through page 0 (col)
    rst $08
    db far_io, pg_col, ent_col
    ret
endasm
asm 00A71 5    ; the row loop of $0A29 from SLA C: 32 cells, through page 0 (row)
    rst $08
    db far_io, pg_row, ent_row
    ret
endasm
asm 00C81 7    ; DI; then the unrolled tile upload of $0C73, through page 0 (tup)
    rst $08
    db far_io, pg_tup, ent_tup
    jp $0DD5
endasm
site 00197   ; OUT ($BE),A
site 0024B   ; IN A,($BE)
site 002E0   ; OUT ($BF),A
site 002E8   ; OUT ($BF),A
site 002EC   ; OUT ($BF),A
site 002F4   ; OUT ($BF),A
site 002F8   ; OUT ($BF),A
site 002FE   ; OUT ($BF),A
site 0035F   ; OTIR
site 00372   ; OUT ($3E),A
site 00376   ; OUT ($3F),A
site 003B2   ; OUT ($BF),A
site 003BA   ; OUT ($BF),A
site 003C5   ; OUT ($BF),A
site 003CD   ; OUT ($BF),A
site 003DB   ; OUT (C),E
site 003E1   ; OUT (C),D
site 003E8   ; OUT (C),A
site 00426   ; OUT ($BF),A
site 0042E   ; OUT ($BF),A
site 00438   ; OUT ($BF),A
site 00440   ; OUT ($BF),A
site 0044A   ; OUT ($BF),A
site 00452   ; OUT ($BF),A
site 0045C   ; OUT ($BF),A
site 00464   ; OUT ($BF),A
site 0046E   ; OUT ($BF),A
site 00476   ; OUT ($BF),A
site 00480   ; OUT ($BF),A
site 00488   ; OUT ($BF),A
site 00492   ; OUT ($BF),A
site 0049A   ; OUT ($BF),A
site 004A4   ; OUT ($BF),A
site 004AC   ; OUT ($BF),A
site 004B6   ; OUT ($BF),A
site 004BE   ; OUT ($BF),A
site 004C8   ; OUT ($BF),A
site 004D0   ; OUT ($BF),A
site 004DA   ; OUT ($BF),A
site 004E2   ; OUT ($BF),A
site 004F2   ; OUT ($BF),A
site 004F9   ; OUT ($BF),A
site 00500   ; OUT ($BE),A
site 00503   ; OUT ($BF),A
site 0050A   ; OUT ($BF),A
site 00513   ; OUT ($BE),A
site 0053B   ; OUT ($BF),A
site 00547   ; OUT (C),A
site 00557   ; OUT ($BF),A
site 0055F   ; OUT ($BF),A
site 00568   ; OUT (C),A
site 0056E   ; OUT (C),A
site 00583   ; IN A,($BF)
site 0058C   ; IN A,($DD)
site 005D1   ; OUT ($BF),A
site 005D9   ; OUT ($BF),A
site 005E3   ; OUT ($BF),A
site 005EB   ; OUT ($BF),A
site 005F8   ; OUT (C),L
site 005FE   ; OUT (C),H
site 00605   ; OUT (C),A
site 00610   ; OUT (C),L
site 00616   ; OUT (C),H
site 0061F   ; OUT (C),E
site 0062C   ; OUT ($BF),A
site 00633   ; OUT ($BF),A
site 006BE   ; OUT (C),L
site 006C4   ; OUT (C),H
site 006CB   ; OUT (C),E
site 006D1   ; OUT (C),D
site 006DA   ; OUT (C),L
site 006E0   ; OUT (C),H
site 006E5   ; OUT (C),E
site 006EB   ; OUT (C),D
site 00732   ; IN A,($DC)
site 0073A   ; IN A,($DC)
site 00742   ; IN A,($DC)
site 0074A   ; IN A,($DC)
site 00752   ; IN A,($DC)
site 0075A   ; IN A,($DC)
site 00813   ; OUT (C),E
site 0081A   ; OUT (C),D
site 00820   ; OUTI
site 0086B   ; OUT (C),A
site 00873   ; OUT (C),B
site 0087C   ; OUT (C),A
site 00884   ; OUT (C),B
site 00A03   ; OUT ($BF),A
site 00A0B   ; OUT ($BF),A
site 00A11   ; OUT ($BE),A
site 00A16   ; OUT ($BE),A
site 00A84   ; OUT (C),A
site 00A89   ; OUT (C),A
site 00A95   ; OUT (C),L
site 00A9C   ; OUT (C),A
site 00AA2   ; OUT (C),A
site 00AA7   ; OUT (C),A
site 00C36   ; OUT ($BF),A
site 00C3E   ; OUT ($BF),A
site 00C42   ; OUT ($BF),A
site 00C48   ; OUT ($BF),A
site 00C5C   ; OUT (C),E
site 00C62   ; OUT (C),D
site 00C69   ; OUTI
site 00C8A   ; OUT (C),D
site 00C93   ; OUT ($BE),A
site 00C98   ; OUT ($BE),A
site 00C9D   ; OUT ($BE),A
site 00CA2   ; OUT ($BE),A
site 00CA7   ; OUT ($BE),A
site 00CAC   ; OUT ($BE),A
site 00CB1   ; OUT ($BE),A
site 00CB6   ; OUT ($BE),A
site 00CBB   ; OUT ($BE),A
site 00CC0   ; OUT ($BE),A
site 00CC5   ; OUT ($BE),A
site 00CCA   ; OUT ($BE),A
site 00CCF   ; OUT ($BE),A
site 00CD4   ; OUT ($BE),A
site 00CD9   ; OUT ($BE),A
site 00CDE   ; OUT ($BE),A
site 00CE3   ; OUT ($BE),A
site 00CE8   ; OUT ($BE),A
site 00CED   ; OUT ($BE),A
site 00CF2   ; OUT ($BE),A
site 00CF7   ; OUT ($BE),A
site 00CFC   ; OUT ($BE),A
site 00D01   ; OUT ($BE),A
site 00D06   ; OUT ($BE),A
site 00D0B   ; OUT ($BE),A
site 00D10   ; OUT ($BE),A
site 00D15   ; OUT ($BE),A
site 00D1A   ; OUT ($BE),A
site 00D1F   ; OUT ($BE),A
site 00D24   ; OUT ($BE),A
site 00D29   ; OUT ($BE),A
site 00D2E   ; OUT ($BE),A
site 00D33   ; OUT ($BE),A
site 00D38   ; OUT ($BE),A
site 00D3D   ; OUT ($BE),A
site 00D42   ; OUT ($BE),A
site 00D47   ; OUT ($BE),A
site 00D4C   ; OUT ($BE),A
site 00D51   ; OUT ($BE),A
site 00D56   ; OUT ($BE),A
site 00D5B   ; OUT ($BE),A
site 00D60   ; OUT ($BE),A
site 00D65   ; OUT ($BE),A
site 00D6A   ; OUT ($BE),A
site 00D6F   ; OUT ($BE),A
site 00D74   ; OUT ($BE),A
site 00D79   ; OUT ($BE),A
site 00D7E   ; OUT ($BE),A
site 00D83   ; OUT ($BE),A
site 00D88   ; OUT ($BE),A
site 00D8D   ; OUT ($BE),A
site 00D92   ; OUT ($BE),A
site 00D97   ; OUT ($BE),A
site 00D9C   ; OUT ($BE),A
site 00DA1   ; OUT ($BE),A
site 00DA6   ; OUT ($BE),A
site 00DAB   ; OUT ($BE),A
site 00DB0   ; OUT ($BE),A
site 00DB5   ; OUT ($BE),A
site 00DBA   ; OUT ($BE),A
site 00DBF   ; OUT ($BE),A
site 00DC4   ; OUT ($BE),A
site 00DC9   ; OUT ($BE),A
site 00DCE   ; OUT ($BE),A
site 0102A   ; OUT ($BF),A
site 01032   ; OUT ($BF),A
site 0103F   ; OUT (C),A
site 01046   ; OUT (C),A
site 0105E   ; OUT (C),E
site 01065   ; OUT (C),D
site 0106A   ; OUT (C),A
site 01071   ; OUT (C),A
site 010B2   ; OUT (C),L
site 010B9   ; OUT (C),H
site 010C4   ; OUTI
site 010CE   ; OUTI
site 0111C   ; IN A,($DC)
site 01123   ; IN A,($DC)
site 01736   ; OUT ($BF),A
site 01740   ; OUT ($BF),A
site 01749   ; OUT ($BE),A
site 01D30   ; OUT ($BF),A
site 01D38   ; OUT ($BF),A
site 01DE3   ; IN A,($DC)
site 02006   ; OUT (C),L
site 0200D   ; OUT (C),H
site 02014   ; IN A,($BE)
site 0201D   ; OUT (C),L
site 02024   ; OUT (C),H
site 0202B   ; OUT ($BE),A
site 03C8F   ; OUT ($BF),A
site 03C98   ; OUT ($BF),A
site 03CB7   ; OUT ($BE),A
site 040F5   ; IN A,($DC)
site 0411F   ; IN A,($DC)
site 0412F   ; IN A,($DC)
site 04139   ; IN A,($DC)
site 04149   ; IN A,($DC)
site 04153   ; IN A,($DC)
site 04163   ; IN A,($DC)
site 0416D   ; IN A,($DC)
site 0417D   ; IN A,($DC)
site 05FAF   ; OUT (C),L
site 05FB6   ; OUT (C),H
site 06003   ; OUT (C),E
site 0604F   ; OUT ($7F),A
site 06053   ; OUT ($7F),A
site 06057   ; OUT ($7F),A
site 0605A   ; OUT ($7F),A
site 0605E   ; OUT ($7F),A
site 06061   ; OUT ($7F),A
site 06065   ; OUT ($7F),A
site 06067   ; OUT ($7F),A
site 0606B   ; OUT ($7F),A
site 0606F   ; OUT ($7F),A
site 06073   ; OUT ($7F),A
site 06084   ; OUT ($7F),A
site 06088   ; OUT ($7F),A
site 0608E   ; OUT ($7F),A
site 0609A   ; OUT ($7F),A
site 0609E   ; OUT ($7F),A
site 060A4   ; OUT ($7F),A
site 060AD   ; OUT ($7F),A
site 06FD9   ; OUT (C),L
site 06FDF   ; OUT (C),H
site 06FE6   ; OUT (C),E
site 06FEC   ; OUT (C),D
site 1805F   ; OUT ($7F),A
site 18075   ; OUT ($7F),A
site 1808C   ; OUT ($7F),A
site 1809F   ; OUT ($7F),A
site 18508   ; OUT ($BE),A
site 18521   ; OUT ($BF),A
site 18527   ; OUT ($BF),A
site 1852E   ; IN A,($DC)
site 1855B   ; IN A,($DC)
site 1856B   ; IN A,($DD)
site 185DE   ; OUT ($BE),A
site 185E4   ; OUT ($BE),A
site 185F6   ; OUT ($BE),A
site 186DF   ; OUT ($BE),A
site 186E5   ; OUT ($BE),A
mapst 000E7   ; LD ($FFFC),A
mapst 00106   ; LD ($FFFC),A
mapst 001FD   ; LD ($FFFC),A
mapst 00219   ; LD ($FFFC),A
mapst 00222   ; LD ($FFFC),A
mapst 0023B   ; LD ($FFFC),A
mapst 0029A   ; LD ($FFFC),A
mapst 002B4   ; LD ($FFFC),A
mapst 002BE   ; LD ($FFFC),A
mapst 002D8   ; LD ($FFFC),A
mapst 00379   ; LD ($FFFC),A
mapst 0037C   ; LD ($FFFD),A
mapst 00381   ; LD ($FFFE),A
mapst 00386   ; LD ($FFFF),A
mapst 0059F   ; LD ($FFFF),A
mapst 005BB   ; LD ($FFFF),A
mapst 00778   ; LD ($FFFF),A
mapst 0083E   ; LD ($FFFF),A
mapst 00848   ; LD ($FFFF),A
mapst 00AB0   ; LD ($FFFF),A
mapst 00C4C   ; LD ($FFFF),A
mapst 00C74   ; LD ($FFFF),A
mapst 00F33   ; LD ($FFFF),A
mapst 0147A   ; LD ($FFFF),A
mapst 0149F   ; LD ($FFFF),A
mapst 01500   ; LD ($FFFF),A
mapst 015AE   ; LD ($FFFF),A
mapst 01B9A   ; LD ($FFFF),A
mapst 01C2E   ; LD ($FFFF),A
mapst 01C3D   ; LD ($FFFF),A
mapst 01CE2   ; LD ($FFFF),A
mapst 01D70   ; LD ($FFFF),A
mapst 01E3E   ; LD ($FFFF),A
mapst 01E67   ; LD ($FFFF),A
mapst 01E8F   ; LD ($FFFF),A
mapst 0270E   ; LD ($FFFF),A
mapst 02CAB   ; LD ($FFFF),A
mapst 02DAF   ; LD ($FFFF),A
mapst 02E1D   ; LD ($FFFF),A
mapst 03028   ; LD ($FFFF),A
mapst 03CA0   ; LD ($FFFF),A
mapst 03CB0   ; LD ($FFFF),A
mapst 03D44   ; LD ($FFFF),A
mapst 03E68   ; LD ($FFFF),A
mapst 03E73   ; LD ($FFFF),A
mapst 040B3   ; LD ($FFFF),A
mapst 040BB   ; LD ($FFFF),A
mapst 05B7E   ; LD ($FFFF),A
mapst 05B90   ; LD ($FFFF),A
mapst 05BAF   ; LD ($FFFF),A
mapst 05BBE   ; LD ($FFFF),A
mapst 05E5A   ; LD ($FFFF),A
mapst 0600F   ; LD ($FFFF),A
mapst 06022   ; LD ($FFFF),A
mapst 06049   ; LD ($FFFF),A
mapst 06CF2   ; LD ($FFFF),A
mapst 06DC5   ; LD ($FFFF),A
mapst 06DD5   ; LD ($FFFF),A
mapst 00693   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 040C8   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 040D4   # LD ($FFFF),A; after POP AF; 32 bytes of valid code before it
mapst 060B3   # LD ($FFFF),A; after LD A,$0D; 32 bytes of valid code before it

# Bram Stoker's Dracula (Europe, Brazil).cht, "Infinite Lives" (also in the Action Replay
# file): RAM $C53D is the lives count; held at 3 the count never falls
poke "Infinite lives"
ar 00C5-3D03
endpoke

# Bram Stoker's Dracula (Europe, Brazil).cht, "Infinite Health" (also in the Action Replay
# file): RAM $C53E is the health, 4 at full; held at 4 a hit costs nothing
poke "Infinite health"
ar 00C5-3E04
endpoke

# Bram Stoker's Dracula (Europe, Brazil).cht, "Developer's Invincibility": the code at
# $18E8 returns at once when RAM $C522 is non-zero; held at 1 no hit takes health
poke "Invincibility"
ar 00C5-2201
endpoke

# Bram Stoker's Dracula (Europe, Brazil).cht, "Stage Select and Invincibility": RAM $C520
# non-zero shows the CHEAT MODE screen at the start of a game, where the pad picks the day
# and button 1 plays (the invincibility part of the name does not happen)
poke "Stage select"
ar 00C5-2001
endpoke

page 0 tup col row spr dly
; spr: the sprite table upload at $052E. The Y bytes from $C200, every third byte, go to $3F00
; up to and with the first $D0; then, if any Y came before it, the X and tile pairs from $C201,
; every third pair, to $3F80, one for each such Y. The runtime's once-a-frame work can run at
; the exit of a jt_vwrite call, so two calls could show new Y bytes with old pairs. The entry
; keeps a copy of $3F00-$3FFF (sat), puts both parts into it, and writes $3F00 to the last pair
; with one jt_vwrite call; the bytes between them are what the game wrote there last. The
; game writes the table only here in play ($04F0 writes $D0 to $3F00 at a screen clear, and
; every upload writes $3F00 again). Returns as the loops end, before their EI (the site jumps
; to $0572): C = $BE, E = the number of sprites, A = the last byte written or 0 with no
; sprites. Interrupts stay off, as from the DI it replaces.
spr:    di
        ld (gsp),sp
        ld sp,stk
        push ix
        push iy
        ld hl,$C200
        ld de,sat
        ld c,0
.scan:  ld a,(hl)
        ld (de),a
        inc de
        cp $D0
        jr z,.found
        inc c
        inc l
        inc l
        inc l
        ld a,c
        cp 64
        jr c,.scan
.found: ld a,c
        ld (left),a
        or a
        jr z,.one
        ld b,a
        ld hl,$C201
        ld de,sat+$80
.pair:  ld a,(hl)
        ld (de),a
        inc l
        inc de
        ld a,(hl)
        ld (de),a
        inc l
        inc l
        inc de
        djnz .pair
        ld (lastout),a
.one:   ld a,(left)
        add a,a
        add a,$80               ; $3F00 to the end of the last pair: 0 is 256
        ld b,a
        ld c,1
        ld hl,sat
        ld de,$3F00
        ld ix,256
        ld iy,256
        ld a,1
        call jt_vwrite
        pop iy
        pop ix
        ld sp,(gsp)
        ld a,(left)
        ld e,a
        or a
        jr z,.ret
        ld a,(lastout)
.ret:   ld c,$BE
        ret
; col: the column loop at $09FD. HL = the VRAM address of the column's first cell ($3800-$3EFF),
; DE = 25 cells of 2 bytes. Each cell is $40 below the one before; an address that reaches
; $3F00 goes on at $3800 + (address - $3F00), as the loop's SUB 7 does. Two jt_vwrite calls at
; most: the cells before $3F00, then the rest. Returns as the loop's RET Z: B = 0 and Z, C kept,
; HL the address after the last cell, DE after the buffer, A = H.
col:    ld (gsp),sp
        ld sp,stk
        push ix
        push iy
        push bc
        ld (vad),hl
        ld (src),de
        ld a,25
        ld (left),a
        ld de,$3F00+$3F
        ex de,hl
        or a
        sbc hl,de               ; ($3F00 - address + $3F)
        add hl,hl
        add hl,hl               ; H = cells before $3F00
        ld a,h
        cp 26
        jr c,.k
        ld a,25
.k:     or a
        call nz,.run
        ld a,(left)
        or a
        jr z,.end
        ld hl,(vad)
        ld de,-$700
        add hl,de
        ld (vad),hl
        call .run
.end:   ld hl,(vad)
        ld de,(src)
        pop bc
        pop iy
        pop ix
        ld sp,(gsp)
        ld b,1
        dec b
        ld a,h
        ret
.run:   ld c,a                  ; A cells from (src) to (vad)
        ld a,(left)
        sub c
        ld (left),a
        ld hl,(src)
        ld de,(vad)
        ld b,2
        ld ix,2
        ld iy,$40
        xor a
        call jt_vwrite
        ld a,c                  ; vad += $40 * cells, src += 2 * cells
        ld l,a
        ld h,0
        add hl,hl
        ld de,(src)
        add hl,de
        ld (src),hl
        ld l,c
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,(vad)
        add hl,de
        ld (vad),hl
        ret
; row: the row loop at $0A71. HL = the row's offset in the name table, C = the first column
; (0-31), DE = 32 cells of 2 bytes. The cells go from column C to 31, then from column 0 of the
; same row. Two jt_vwrite calls at most. When the row ends at column 31 the loop writes the
; control port with the row's start once more ($0A91), so the page does too. Returns as the
; loop's RET Z: B = 0 and Z, C = $BE, DE after the buffer, HL = ($C5DE) with H OR $40 + $38.
row:    ld (gsp),sp
        ld sp,stk
        push ix
        push iy
        ld (src),de
        ld a,c
        ld (first),a
        add a,a
        ld e,a
        ld d,$38
        add hl,de
        ld (vad),hl             ; $3800 + offset + 2C
        ld a,(first)
        neg
        add a,32                ; cells to the row's end
        ld c,a
        ld hl,(src)
        ld de,(vad)
        ld b,2
        ld ix,2
        ld iy,2
        xor a
        call jt_vwrite
        ld a,c
        add a,a
        ld e,a
        ld d,0
        ld hl,(src)
        add hl,de
        ld (src),hl
        ld hl,($C5DE)
        ld a,h
        or $40
        add a,$38
        ld h,a
        ld (vad),hl             ; the row's start, as the loop writes it at $0A91
        ld a,(first)
        or a
        jr z,.ctl
        ld c,a                  ; columns 0 to C-1
        ld hl,(src)
        ld de,(vad)
        ld b,2
        ld ix,2
        ld iy,2
        xor a
        call jt_vwrite
        ld a,c
        add a,a
        ld e,a
        ld d,0
        ld hl,(src)
        add hl,de
        ld (src),hl
        jr .end
.ctl:   ld a,(vad)              ; the control write the loop ends with
        rst $08
        db $05                  ; OUT ($BF),A
        ld a,(vad+1)
        rst $08
        db $05                  ; OUT ($BF),A
.end:   pop iy
        pop ix
        ld sp,(gsp)
        ld hl,(vad)
        ld de,(src)
        ld bc,$01BE
        dec b
        ret
; tup: the tile upload of $0C73 from $0C81 on. HL is at the block count (1 to 256, 0 is 256),
; then come the blocks of 128 bytes; DE is the VRAM address. Each byte goes to the VDP as the
; byte at $7C00 + itself. Each block is translated into tbuf and written with one jt_vwrite
; call. Returns as the loop ends, before its EI (the site jumps to $0DD5): B = 0 and Z, C = $BE,
; D = $7C, E = the last source byte, A = the last byte written, HL after the last block; the
; VDP address after the last byte. Interrupts stay off, as from the DI it replaces.
tup:    di
        ld (gsp),sp
        ld sp,stk
        push ix
        push iy
        ld b,(hl)
        inc hl
        ld (vad),de
.blk:   push bc
        ld de,tbuf
        ld b,128
.byte:  ld a,h
        cp $40
        jr nc,.direct
        call jt_peek            ; A = the byte the game sees at HL ($2000-$3FFF)
        jr .tr
.direct: ld a,(hl)
.tr:    ld (lastsrc),a
        push hl
        ld l,a
        ld h,$7C
        ld a,(hl)               ; bank 1: slot 1 is always the game's
        ld (de),a
        pop hl
        inc hl
        inc de
        djnz .byte
        ld (lastout),a
        push hl
        ld hl,tbuf
        ld de,(vad)
        ld b,128
        ld c,1
        ld ix,128
        ld iy,128
        ld a,1
        call jt_vwrite
        ld hl,(vad)
        ld de,128
        add hl,de
        ld (vad),hl
        pop hl
        pop bc
        djnz .blk
        pop iy
        pop ix
        ld sp,(gsp)
        ld bc,$01BE
        dec b                   ; B = 0 and Z, as the loop's DEC B
        ld d,$7C
        ld a,(lastsrc)
        ld e,a
        ld a,(lastout)
        ret
; RDLINE: HL = the beam's line, read until the high part reads the same twice. Changes A, BC.
        MACRO RDLINE
        ld bc,$243B
7:      ld a,$1E
        out (c),a
        inc b
        in h,(c)
        dec b
        ld a,$1F
        out (c),a
        inc b
        in l,(c)
        dec b
        ld a,$1E
        out (c),a
        inc b
        in a,(c)
        dec b
        cp h
        jr nz,7B
        ld a,h
        and 1
        ld h,a
        ENDM
; dly: the delay loop at $0F77, B units (0 is 256). On the reference a unit takes the loop's
; 69,800 T-states plus the game's frame handler's time in it: 21.0-21.6 ms with $C650 = 1 (the
; handler plays music), 19.6-20.4 ms with other values. The entry owes 330 of the Next's video
; lines a unit (21.5 ms at 50 Hz: 311 lines a frame, 49.36 frames a second) with $C650 = 1 and
; 305 (19.9 ms) otherwise, and takes off the lines that pass on the beam (NextRegs $1E and
; $1F), so the wait counts from the call, and interrupts taken in it count, as in the loop. It
; waits on the game's stack with no stack use of its own, and lets interrupts in only if they
; were on at the call. Returns as the loop does: A, BC, DE and HL kept, Z set.
dly:    ld (d_hl),hl
        ld (d_bc),bc
        ld (d_de),de
        ld (d_a),a
        ld a,i                  ; P/V = IFF2; read twice, as an interrupt in LD A,I clears it
        jp pe,.ie
        ld a,i
.ie:    di
        ld a,0
        jp po,.io
        inc a
.io:    ld (d_ien),a
        ld hl,0
        ld (d_owed),hl
        RDLINE
        ld (d_prev),hl
        ld a,(d_bc+1)           ; B units
        ld (d_left),a
.unit:  ld hl,(d_owed)
        ld bc,330
        ld a,($C650)            ; 1: the frame handler runs the sound driver's music
        dec a
        jr z,.add
        ld bc,305
.add:   add hl,bc
        ld (d_owed),hl
.wait:  ld a,(d_ien)
        or a
        jr z,.rd
        ei
        nop
        di
.rd:    RDLINE
        ld bc,(d_prev)
        ld (d_prev),hl
        or a
        sbc hl,bc               ; the lines since the last read
        jr nc,.pass
        ld bc,311
        add hl,bc
.pass:  ex de,hl
        ld hl,(d_owed)
        or a
        sbc hl,de
        ld (d_owed),hl
        jr z,.next
        bit 7,h
        jr z,.wait              ; still owed
.next:  ld hl,d_left
        dec (hl)
        jr nz,.unit
        ld de,(d_de)
        ld hl,(d_hl)
        ld bc,(d_bc)
        ld a,(d_ien)
        or a
        ld a,(d_a)
        jr z,.off
        cp a
        ei
        ret
.off:   cp a
        ret
d_hl:   dw 0
d_bc:   dw 0
d_de:   dw 0
d_owed: dw 0
d_prev: dw 0
d_a:    db 0
d_ien:  db 0
d_left: db 0
vad:    dw 0
gsp:    dw 0
src:    dw 0
left:   db 0
first:  db 0
lastsrc: db 0
lastout: db 0
        ds 64
stk:
tbuf:   ds 128
sat:    ds 256
endpage
