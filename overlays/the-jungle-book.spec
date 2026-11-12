# Jungle Book, The (Europe, Brazil) (En), CRC32 695A9A15, 256K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output with the 60 s and a 600 s reference I/O log
# and these extra entry points: the sound driver's jump table in bank 6 ($8000 adds A to
# $800A and jumps through the word there): 6:8012 6:8135 6:8096 6:812C.
# Decisions:
# - The game uses no RST. Its sprite list writer ($1413-$1425) runs with a null list pointer
#   and writes $0000-$001E of the cart copy, so the vector is $30 ($0030-$0037 hold $00).
# - Code is only in banks 0, 1 and 6 (every call into slot 2 calls the sound driver at
#   bank 6 $8000).
# - LD ($0007),A is the game's delay between VDP port accesses; on the Next it writes byte 7
#   of the cart copy, which nothing reads.
# - $00B0-$02A6 is a development monitor (joypad port serial link) that $0765 and $6738
#   enter on an error; its I/O sites are patched.
# - The power-on delay $037D-$0389 (LD B,4 : LD HL,$FFFF : DEC HL ... DJNZ, interrupts off)
#   runs about 8 times faster than on a Master System; it only waits at power-on and stays.
# - Spec gaps (data/scan-verdicts.tsv): unused are the bank 0 routines $067E, $0BD3, $0F40 and
#   the debug border-colour routines $17F8-$180B; false are the byte patterns in data banks 3,
#   10, 11, 12, 13 and 15.
name The Jungle Book
cart 695A9A15
hz 50		; No-Intro regions Europe, Brazil
vector 30 io
# The elephant ride ($C89A set at $2590 for level 3) scrolls its bands from the line handler at
# $05AC, one register 8 write every 16 lines. On the Next the handler read the V counter 2 lines
# late and took the next band's value, and the map switch column stayed the frame's: the lower
# bands showed wrong map columns. The rastercode routine gives every line its band's H from the
# game's band table, at the lines a Master System shows them.
rastercode the-jungle-book-raster.asm
asm 003A1 2   ; IM 1 -> IM 2
    im 2
endasm
# The start-up clear at $55F8 (LD HL,$C500; LD BC,$1BFF; LDIR) runs to $E0FF. On a Master
# System $E000-$E0FF is the mirror of $C000-$C0FF; on the Next it is the runtime's page, and the
# clear wiped it. The cave at $0070 ($00 fill) clears $C500-$DFFF and then $C000-$C0FF, as the
# mirror did. It is entered and left with JP: the clear covers the game's stack. The 600 s
# reference log shows no other store into $E000-$FFFB.
asm 055FE 7   ; LD BC,$1BFF; LD (HL),$00; LDIR: the clear of $C500-$E0FF
    jp $0070
    nop
    nop
    nop
    nop
endasm
asm 00070 23  ; $00 fill: the clear of $C500-$DFFF, then of $C000-$C0FF (the mirror's part)
    ld bc,$1AFF
    ld (hl),0
    ldir
    ld hl,$C000
    ld de,$C001
    ld bc,$00FF
    ld (hl),0
    ldir
    jp $5605
endasm
# Delay $0EB8 (B units, 0 means 256, of a 16 x 256-pass NOP; DJNZ loop; the same routine as
# Battlemaniacs' $0D2E): a busy loop of about 70,600 T-states a unit, 19.7 ms at 3.58 MHz. The
# copyright, Virgin and Walt Disney screens are timed with it, through $0ECD (50 units a pass),
# and so are pauses in play. At 28 MHz the loop ran about 8 times too fast and the Next skipped
# those screens. Page entry delay waits the Master System's real time on the Next's raster line:
# 307 lines a unit at 50 Hz (312 at 60 Hz) with interrupts on, 3 fewer with them off.
asm 00EB8 5   ; PUSH BC : PUSH HL : LD H,B : LD C,$10
    rst $30
    db far_io, pg_delay, ent_delay
    ret
endasm
# Name table column at the scroll edge. Each step starts at $570E with CALL $0790, which with
# interrupts off writes the name table cells at the edges ($0832, $0870) and then H and V scroll
# (registers 8 and 9, $07C4). A new column ($0949, from $0AB6 and $0B00) is 25 cells, written by
# the loop at $0995-$09BE: per cell a control write pair and two data writes, step $40, from row
# 28 back to row 0 (H >= $3F: H - 7). Through single traps a cell took about 2.4 lines and the
# column about 60, so the once-a-frame work (at the ULA interrupt, held by the DI and run at a
# trap exit) came before the scroll write, which then landed about 10 lines into the picture:
# every 16 pixels of scrolling the top lines showed the old scroll for one frame (run
# the-jungle-book-c0: 29 of 1199 play frames; the reference shows none). Page entry col writes
# the column with jt_vwrite.
asm 00995 5   ; LD B,$1A : DEC B : RET Z : PUSH BC: the column loop
    rst $30
    db far_io, pg_col, ent_col
    ret
endasm
# Band columns of the elephant ride. Each game step the loop at $740D moves the 12 band records at
# $DA00 (7 bytes each, the H at +3; the rastercode routine reads them) and, for a record whose H
# crosses into another 8-pixel cell, calls $7487 to write two name table cells of the new column
# ($74B4-$74EF, interrupts off: a control write pair and two data writes a cell, the second cell
# $40 below, row 27 wrapping to row 0). Through single traps, in the steps where several bands
# cross a cell, the loop was still running at the once-a-frame work: the rastercode table took
# the records not yet moved, and lines 146-191 showed the old H for one frame every 16 frames.
# Page entry bcol writes the two cells with jt_vwrite.
asm 074B4 6   ; DI : LD A,L : OUT ($BF),A : LD A,($0007): the two cells of a band column
    rst $30
    db far_io, pg_bcol, ent_bcol
    ei
    ret
endasm
# Grass tiles of the elephant ride. Every eighth step $154B waits for the V counter to pass $20,
# then writes tiles 238-243 ($1DC0-$1E7F, six writes of 32 bytes through $0769, from bank 9 in
# slot 2), so a Master System shows them in the same picture. The runtime converted those tiles
# at the next once-a-frame work, and rows 176-191 showed the old grass, 2 pixels off, for one
# frame. Page entry grass writes them with one jt_vwrite of 512 bytes or more, which converts
# them at its end, before the beam reaches line 176.
asm 0155B 7   ; LD A,E : SRL A : SRL A : SRL A: after the wait for the V counter
    rst $30
    db far_io, pg_grass, ent_grass
    ei
    ret
    nop
endasm
# $5661 and $5F9E store 0 to $A997 and $AA4D, ROM in slot 2 on the Master System, where the
# write does nothing; on the Next it would change the cart copy of the bank in slot 2.
asm 05661 3   ; LD ($A997),A
endasm
asm 05F9E 3   ; LD ($AA4D),A
endasm
site 00168   ; OUT ($BE),A
site 001CC   ; IN A,($BE)
site 00210   ; IN A,($DC)
site 00217   ; IN A,($DC)
site 0021F   ; IN A,($DC)
site 00228   ; IN A,($DC)
site 00230   ; IN A,($DC)
site 00243   ; IN A,($DC)
site 0024E   ; IN A,($DC)
site 0025C   ; IN A,($DC)
site 0026C   ; IN A,($DC)
site 0027C   ; OUT ($3F),A
site 00281   ; OUT ($3F),A
site 00288   ; OUT ($BF),A
site 00290   ; OUT ($BF),A
site 00294   ; OUT ($BF),A
site 0029C   ; OUT ($BF),A
site 002A0   ; OUT ($BF),A
site 002A6   ; OUT ($BF),A
site 0032B   ; IN A,($DC)
site 00331   ; IN A,($DC)
site 00350   ; OTIR
site 00363   ; OUT ($3E),A
site 00367   ; OUT ($3F),A
site 003AD   ; OUT ($BF),A
site 003B5   ; OUT ($BF),A
site 003C0   ; OUT ($BF),A
site 003C8   ; OUT ($BF),A
site 003D6   ; OUT (C),E
site 003DC   ; OUT (C),D
site 003E3   ; OUT (C),A
site 00415   ; OUT ($BF),A
site 0041D   ; OUT ($BF),A
site 00427   ; OUT ($BF),A
site 0042F   ; OUT ($BF),A
site 00439   ; OUT ($BF),A
site 00441   ; OUT ($BF),A
site 0044B   ; OUT ($BF),A
site 00453   ; OUT ($BF),A
site 0045D   ; OUT ($BF),A
site 00465   ; OUT ($BF),A
site 0046F   ; OUT ($BF),A
site 00477   ; OUT ($BF),A
site 00481   ; OUT ($BF),A
site 00489   ; OUT ($BF),A
site 00493   ; OUT ($BF),A
site 0049B   ; OUT ($BF),A
site 004A5   ; OUT ($BF),A
site 004AD   ; OUT ($BF),A
site 004B7   ; OUT ($BF),A
site 004BF   ; OUT ($BF),A
site 004C9   ; OUT ($BF),A
site 004D1   ; OUT ($BF),A
site 004E1   ; OUT ($BF),A
site 004E8   ; OUT ($BF),A
site 004EF   ; OUT ($BE),A
site 004F2   ; OUT ($BF),A
site 004F9   ; OUT ($BF),A
site 00502   ; OUT ($BE),A
site 00522   ; OUT ($BF),A
site 00529   ; OUT ($BF),A
site 00535   ; OUT (C),A
site 00541   ; OUT ($BF),A
site 00548   ; OUT ($BF),A
site 00556   ; OUT (C),A
site 0055C   ; OUT (C),A
site 00571   ; IN A,($BF)
site 0057F   ; IN A,($DD)
site 005AF   ; IN A,($7E)
site 005FC   ; OUT (C),A
site 00606   ; OUT (C),B
site 0061B   ; OUT ($BF),A
site 00623   ; OUT ($BF),A
site 0062D   ; OUT ($BF),A
site 00635   ; OUT ($BF),A
site 00642   ; OUT (C),L
site 00648   ; OUT (C),H
site 0064F   ; OUT (C),A
site 0065A   ; OUT (C),L
site 00660   ; OUT (C),H
site 0066B   ; OUT (C),E
site 00671   ; OUT (C),D
site 006A3   ; IN A,($DC)
site 006AB   ; IN A,($DC)
site 006B3   ; IN A,($DC)
site 006BB   ; IN A,($DC)
site 006C3   ; IN A,($DC)
site 006CB   ; IN A,($DC)
site 0076C   ; OUT (C),E
site 00773   ; OUT (C),D
site 00779   ; OUTI
site 007CB   ; OUT (C),A
site 007D3   ; OUT (C),B
site 007DC   ; OUT (C),A
site 007E4   ; OUT (C),B
site 0099B   ; OUT ($BF),A
site 009A3   ; OUT ($BF),A
site 009A9   ; OUT ($BE),A
site 009AE   ; OUT ($BE),A
site 00A1C   ; OUT (C),A
site 00A21   ; OUT (C),A
site 00A2D   ; OUT (C),L
site 00A34   ; OUT (C),A
site 00A3A   ; OUT (C),A
site 00A3F   ; OUT (C),A
site 00BC8   ; OUT ($BF),A
site 00BD0   ; OUT ($BF),A
site 00BEE   ; OUT (C),E
site 00BF4   ; OUT (C),D
site 00BFB   ; OUTI
site 00C16   ; OUT (C),E
site 00C1C   ; OUT (C),D
site 00C25   ; OUT ($BE),A
site 00C2A   ; OUT ($BE),A
site 00C2F   ; OUT ($BE),A
site 00C34   ; OUT ($BE),A
site 00C39   ; OUT ($BE),A
site 00C3E   ; OUT ($BE),A
site 00C43   ; OUT ($BE),A
site 00C48   ; OUT ($BE),A
site 00C4D   ; OUT ($BE),A
site 00C52   ; OUT ($BE),A
site 00C57   ; OUT ($BE),A
site 00C5C   ; OUT ($BE),A
site 00C61   ; OUT ($BE),A
site 00C66   ; OUT ($BE),A
site 00C6B   ; OUT ($BE),A
site 00C70   ; OUT ($BE),A
site 00C75   ; OUT ($BE),A
site 00C7A   ; OUT ($BE),A
site 00C7F   ; OUT ($BE),A
site 00C84   ; OUT ($BE),A
site 00C89   ; OUT ($BE),A
site 00C8E   ; OUT ($BE),A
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
site 00EDB   ; OUT ($BF),A
site 00EE3   ; OUT ($BF),A
site 00EF0   ; OUT (C),A
site 00EF9   ; OUT (C),A
site 00F0F   ; OUT ($BF),A
site 00F17   ; OUT ($BF),A
site 00F27   ; OUT (C),A
site 00F2E   ; OUT (C),A
site 00F9A   ; OUT (C),L
site 00FA1   ; OUT (C),H
site 00FAC   ; OUTI
site 00FB6   ; OUTI
site 01004   ; IN A,($DC)
site 0100B   ; IN A,($DC)
site 01554   ; IN A,($7E)
site 015CB   ; IN A,($7E)
site 02798   ; IN A,($7E)
site 056DA   ; IN A,($7E)
site 056F1   ; IN A,($7E)
site 057D0   ; OUT ($BF),A
site 057D8   ; OUT ($BF),A
site 057E2   ; OUT ($BF),A
site 057EA   ; OUT ($BF),A
site 057F4   ; OUT ($BF),A
site 057FC   ; OUT ($BF),A
site 06022   ; OUT (C),L
site 06029   ; OUT (C),H
site 06076   ; OUT (C),E
site 060EE   ; OUT (C),L
site 060F4   ; OUT (C),H
site 060FB   ; OUT (C),E
site 06101   ; OUT (C),D
site 06393   ; IN A,($DC)
site 063A3   ; IN A,($DC)
site 063AD   ; IN A,($DC)
site 063BD   ; IN A,($DC)
site 063C7   ; IN A,($DC)
site 063D7   ; IN A,($DC)
site 063E1   ; IN A,($DC)
site 063F1   ; IN A,($DC)
site 0645B   ; OUT ($BF),A
site 06463   ; OUT ($BF),A
site 06E02   ; IN A,($DC)
site 06EC0   ; IN A,($7E)
site 06ED1   ; OUT (C),E
site 06ED8   ; OUT (C),D
site 06EFE   ; OUT (C),A
site 06F03   ; OUT (C),A
site 06F08   ; OUT (C),A
site 06F0D   ; OUT (C),A
site 07328   ; OUT ($BF),A
site 07331   ; OUT ($BF),A
site 07353   ; OUT ($BE),A
site 075E7   ; OUT ($BF),A
site 075EF   ; OUT ($BF),A
site 07B19   ; OUT ($BF),A
site 07B22   ; OUT ($BF),A
site 07B2C   ; OUT ($BE),A
site 18079   ; OUT ($7F),A
site 18080   ; OUT ($7F),A
site 18087   ; OUT ($7F),A
site 1808E   ; OUT ($7F),A
site 18258   ; OTIR
site 18264   ; OUT ($7F),A
mapst 0036A   ; LD ($FFFC),A
mapst 0036D   ; LD ($FFFD),A
mapst 00372   ; LD ($FFFE),A
mapst 00377   ; LD ($FFFF),A
mapst 00399   ; LD ($FFFF),A
mapst 00593   ; LD ($FFFF),A
mapst 0059C   ; LD ($FFFF),A
mapst 006F3   ; LD ($FFFF),A
mapst 0079E   ; LD ($FFFF),A
mapst 007A8   ; LD ($FFFF),A
mapst 00A48   ; LD ($FFFF),A
mapst 00BDE   ; LD ($FFFF),A
mapst 00C06   ; LD ($FFFF),A
mapst 0142D   ; LD ($FFFF),A
mapst 01458   ; LD ($FFFF),A
mapst 01468   ; LD ($FFFF),A
mapst 0166F   ; LD ($FFFF),A
mapst 01D94   ; LD ($FFFF),A
mapst 020D1   ; LD ($FFFF),A
mapst 021AC   ; LD ($FFFF),A
mapst 025B1   ; LD ($FFFF),A
mapst 02624   ; LD ($FFFF),A
mapst 0276E   ; LD ($FFFF),A
mapst 02DE2   ; LD ($FFFF),A
mapst 02F03   ; LD ($FFFF),A
mapst 02FFE   ; LD ($FFFF),A
mapst 03A2E   ; LD ($FFFF),A
mapst 03FEE   ; LD ($FFFF),A
mapst 05033   ; LD ($FFFF),A
mapst 05190   ; LD ($FFFF),A
mapst 0589B   ; LD ($FFFF),A
mapst 058EC   ; LD ($FFFF),A
mapst 05A1C   ; LD ($FFFF),A
mapst 06082   ; LD ($FFFF),A
mapst 0609A   ; LD ($FFFF),A
mapst 06341   ; LD ($FFFF),A
mapst 0640D   ; LD ($FFFF),A
mapst 07006   ; LD ($FFFF),A
mapst 07017   ; LD ($FFFF),A
mapst 07060   ; LD ($FFFF),A
mapst 07339   ; LD ($FFFF),A
mapst 0734E   ; LD ($FFFF),A
mapst 07393   ; LD ($FFFF),A
mapst 0739B   ; LD ($FFFF),A
mapst 073DE   ; LD ($FFFF),A
mapst 07489   ; LD ($FFFF),A
mapst 0752A   ; LD ($FFFF),A
mapst 07609   ; LD ($FFFF),A
mapst 07628   ; LD ($FFFF),A
mapst 076AA   ; LD ($FFFF),A
mapst 07726   ; LD ($FFFF),A
mapst 07A64   ; LD ($FFFF),A
mapst 07AE9   ; LD ($FFFF),A
mapst 026B7   # LD ($FFFF),A; after LD A,$0E; 32 bytes of valid code before it

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Jungle Book, The (Europe, Brazil).cht, "Infinite Time": the Game Genie code changes the
# instruction at $62BC to a NOP, so the clock never counts down and stays at 9:00
poke "Infinite time"
gg 002-BC9-082
endpoke

# Jungle Book, The (Europe, Brazil).cht, "Infinite Lives": RAM $C82E is the number of lives
poke "Infinite lives"
ar 00C8-2E09
endpoke

# Found while proving the other codes, not in a cht file: RAM $C82F is the energy, 6 when
# full. Held at 6, hits from enemies no longer cost energy. A fall into a pit still costs a life.
poke "Infinite energy"
ar 00C8-2F06
endpoke

# Jungle Book, The (Europe, Brazil).cht, "Invulnerability" (00C8-B15F): RAM $C8B1 held at
# $5F, enemy hits no longer cost energy. A fall into a pit still costs a life.
poke "Invulnerability"
ar 00C8-B15F
endpoke

# Jungle Book, The (Europe) (Action Replay).cht, "Gem Modifier": RAM $C832 is the gem number
# in the bottom right of the screen, one digit, 0 to 9
poke "Gems ??"
ar 00C8-32??
endpoke

page 0 delay
        OPT --zxnext
; delay: as the game's $0EB8-$0ECC, in real time. Returns as the game's routine does: A, BC, DE, HL
; kept, F as after its last DEC H (Z and N set, carry kept). The interrupt state stays as it was;
; each line read runs with interrupts off, so a handler cannot change the NextReg select port
; between the select and the read. The stack holds no more than the game's routine puts there.
delay:  push af
        ld (sv_hl),hl
        ld (sv_de),de
        ld (sv_bc),bc
        ld a,i                  ; P/V: interrupts on at entry
        ld a,0
        jp po,.di
        inc a
.di:    ld (dirq),a
        ld l,b                  ; units: B, 0 means 256
        ld h,0
        ld a,b
        or a
        jr nz,.nz
        inc h
.nz:    ld (dunits),hl
        di
        ld bc,$243B
        ld a,$05
        out (c),a
        inc b
        in a,(c)
        ld hl,311               ; lines in a 50 Hz frame
        ld de,307               ; a unit with the frame handler running
        bit 2,a
        jr z,.hz
        ld hl,264               ; 60 Hz
        ld de,312
.hz:    ld (dlen),hl
        ld a,(dirq)
        or a
        jr nz,.on
        ld hl,-3                ; interrupts off: no handler time, 304 or 309 lines
        add hl,de
        ex de,hl
.on:    ld (dunit),de
        call dline
        ld (dprev),hl
        ld hl,(dunit)
        ld (dleft),hl
.poll:  call dline              ; HL = this line
        ld de,(dprev)
        ld (dprev),hl
        or a
        sbc hl,de               ; lines since the last read
        jr nc,.pos
        ld de,(dlen)
        add hl,de               ; the frame wrapped
.pos:   ex de,hl
        ld hl,(dleft)
        or a
        sbc hl,de
.chk:   ld (dleft),hl
        bit 7,h
        jr nz,.unit
        ld a,h
        or l
        jr nz,.poll
.unit:  ld de,(dunits)          ; a unit is over
        dec de
        ld (dunits),de
        ld a,d
        or e
        jr z,.end
        ld de,(dunit)
        add hl,de
        jr .chk
.end:   ld hl,(sv_hl)
        ld de,(sv_de)
        ld bc,(sv_bc)
        pop af
        push hl
        ld h,1
        dec h                   ; the game's last DEC H: Z, N, carry kept
        pop hl
        ret
; HL = the Next's raster line (0-310). Interrupts off for the read, then as at the entry. The high
; bit is read again after the low byte, and the read repeats when it changed (line 255 to 256).
dline:  di
        ld bc,$243B
.again: ld a,$1E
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
        xor h
        and 1
        jr nz,.again
        ld a,h
        and 1
        ld h,a
        ld a,(dirq)
        or a
        ret z
        ei
        ret
dirq:   db 0
dunits: dw 0
dunit:  dw 0
dlen:   dw 0
dprev:  dw 0
dleft:  dw 0
sv_hl:  dw 0
sv_de:  dw 0
sv_bc:  dw 0
endpage

page 1 col
        OPT --zxnext
; col: as the game's loop $0995-$09BE. HL = the VRAM address of the column's first cell
; ($3800-$3EFF, bit 14 clear), DE = its bytes (2 a cell, in RAM at $C240). Writes 25 cells, a cell
; every $40, wrapping from row 28 to row 0, with jt_vwrite in one or two runs. Returns as the loop:
; HL = the address after the last cell (step and wrap applied), DE = DE + 50, B = 0, A = H, Z set,
; C kept. Interrupts stay as they were (off: the caller $0790 runs with them off). Runs on its own
; stack. Runtime entry used: jt_vwrite.
col:    ld (c_sp),sp
        ld sp,c_stk
        push bc
        ld (c_src),de
        ld (c_dst),hl
        ld a,h                  ; rows left before the wrap: 28 - row
        sub $38
        ld b,a
        ld a,l
        rlca
        rlca
        and 3
        ld c,a
        ld a,b
        add a,a
        add a,a
        or c                    ; A = row (0-27)
        ld b,a
        ld a,28
        sub b                   ; cells to the bottom
        cp 25
        jr c,.two
        ld a,25
.two:   ld (c_n1),a
        ld c,a
        ld b,2
        ld hl,(c_src)
        ld de,(c_dst)
        ld ix,2
        ld iy,$40
        xor a
        call jt_vwrite
        ld a,(c_n1)
        cp 25
        jr z,.done
        ld c,a                  ; source of the rest: src + 2 x n1
        ld b,0
        ld hl,(c_src)
        add hl,bc
        add hl,bc
        ld a,(c_dst)            ; VRAM: row 0, same column
        and $3F
        ld e,a
        ld d,$38
        ld a,(c_n1)
        neg
        add a,25
        ld c,a
        ld b,2
        ld ix,2
        ld iy,$40
        xor a
        call jt_vwrite
.done:  ld hl,(c_dst)           ; the loop's end state
        ld b,25
        ld de,$40
.adv:   add hl,de
        ld a,h
        cp $3F
        jr c,.nw
        sub 7
        ld h,a
.nw:    djnz .adv
        ld de,(c_src)
        ex de,hl
        ld bc,50
        add hl,bc
        ex de,hl
        pop bc
        ld b,0
        ld sp,(c_sp)
        ld a,h
        cp a                    ; Z set
        ret
c_sp:   dw 0
c_src:  dw 0
c_dst:  dw 0
c_n1:   db 0
        ds 32
c_stk:
endpage

page 2 bcol
        OPT --zxnext
; bcol: as the game's $74B4-$74EF with interrupts off. HL = the VRAM address of a band's name
; table cell ($3800-$3EFF, bit 14 clear), DE = its 2 bytes, then 2 bytes skipped, then the 2 bytes
; of the cell $40 below (row 27 wraps to row 0). Writes both cells with jt_vwrite. Returns as the
; game's code: HL = the second cell's address, DE = DE + 6, BC = $0040, A = the second cell's last
; byte. Leaves interrupts off (the cave turns them on, as the game's EI). Runs on its own stack.
; Runtime entry used: jt_vwrite.
bcol:   di
        ld (b_sp),sp
        ld sp,b_stk
        ld (b_src),de
        push ix
        push iy
        ex de,hl                ; DE = the first cell
        ld hl,$0040
        add hl,de               ; HL = the second cell
        ld iy,$0040
        ld a,h
        cp $3F
        jr c,.nw
        sub 7                   ; row 27 to row 0
        ld h,a
        ld iy,$0040-$0700
.nw:    ld (b_dst),hl
        ld hl,(b_src)
        ld ix,4
        ld b,2                  ; 2 bytes a run
        ld c,2                  ; 2 runs
        xor a                   ; the source as the game sees it
        call jt_vwrite
        pop iy
        pop ix
        ld hl,(b_src)
        ld bc,6
        add hl,bc
        ex de,hl                ; DE = DE + 6
        dec de
        ld a,(de)               ; the last byte written
        inc de
        ld hl,(b_dst)
        ld bc,$0040
        ld sp,(b_sp)
        ret
b_sp:   dw 0
b_src:  dw 0
b_dst:  dw 0
        ds 32
b_stk:
endpage

page 3 grass
        OPT --zxnext
; grass: as the game's $155B-$15B3 and $0769. E = the step counter ($C8CA). The frame of the
; grass animation, -(E >> 3) & 7, picks the source $AF73 + 32 x frame in slot 2; tile k (0-5) of
; tiles 238-243 comes from source + $100 x k ($0769 writes 32 bytes a unit: OUTI and DJNZ both
; count B down). The 6 tiles go into a buffer, and one jt_vwrite writes the buffer 3 times to
; $1DC0 (576 bytes): with 512 tile bytes or more since the last conversion the runtime converts
; the tiles at the end of the call. Returns B = 0, C = $BE, HL = source + $520, as $0769 leaves
; them. Leaves interrupts off (the cave turns them on, as $0769's
; EI). Runs on its own stack. Runtime entry used: jt_vwrite.
grass:  di
        ld (g_sp),sp
        ld sp,g_stk
        push ix
        push iy
        ld a,e
        rrca
        rrca
        rrca
        neg
        and 7
        swapnib                 ; x 16
        add a,a                 ; x 32
        ld l,a
        ld h,0
        ld de,$AF73
        add hl,de               ; HL = source
        ld (g_src),hl
        ld de,g_buf
        ld b,6
.tile:  push bc
        push hl
        ld bc,32
        ldir
        pop hl
        inc h                   ; + $100
        pop bc
        djnz .tile
        ld hl,g_buf
        ld de,$1DC0
        ld b,192
        ld c,3
        ld ix,0
        ld iy,0
        ld a,1                  ; the buffer in this page
        call jt_vwrite
        pop iy
        pop ix
        ld hl,(g_src)
        ld bc,$0520
        add hl,bc
        ld bc,$00BE
        ld sp,(g_sp)
        ret
g_sp:   dw 0
g_src:  dw 0
g_buf:  ds 192
        ds 32
g_stk:
endpage
