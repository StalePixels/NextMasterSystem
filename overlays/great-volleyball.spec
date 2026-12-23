# Great Volleyball (USA, Europe, Brazil) (En), CRC32 8D43EA95, 128K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: the game uses $08, $28 and $30, and $10, $18 and $20 hold code.
#   $0000 is the io vector; it covers DI and the first two bytes of LD SP,$CFC0. The game
#   starts at $0004 (IM 1) with SP $CFC0. The game has no RST $00, no jump or call to $0000
#   and no HALT.
# - The game runs its work as tasks: RST $30 with A = 0-7 (function 0) starts the task in
#   slot A at the address in BC, and the scheduler at $0165 switches between them through
#   the task table at $CFC0 ($01DF JP (HL), $01F1 RET). The scan takes the task addresses
#   that the code loads into BC before an RST $30 as entry points: $0380, $0D6F, $153E,
#   $162F, $3DB2, $4E1B, $4E9C, $4EFA, $577A, $5973, $5EAA, $65E1, $6906, $6B7B, $715B.
# - Banks 0, 6 and 7 each hold a copy of the game's VDP library ($3B8D-$3CB2 in bank 0,
#   $BD41-$BE66 in bank 6, $8C19-$8D3E in bank 7). The routines that nothing calls are not
#   patched: in bank 0 the byte write at $3B9C (called only from the unused VRAM clear at
#   $0953), the rectangle copies at $3BD3 and $3BEE, the table writer at $3C09 (with $3C4D)
#   and the number print at $3C8E; in bank 6 the whole copy, and the bank copy loop at
#   $BEF3; in bank 7 the byte write at $8C28, the rectangle copies at $8C5F and $8C7A, the
#   table writer at $8C95 (with $8CD9), the number print at $8D1A, and the bank copy loop
#   at $8DCB (with the copy at $8C30).
# - Column 0: register 0 bit 5 masks it, and in play SMS x 0-7 show only the backdrop, as on
#   the Master System.
name Great Volleyball
cart 8D43EA95
hz any		; No-Intro regions USA, Europe, Brazil
vector 00 io
start 0004 CFC0
asm 00004 2   ; IM 1 -> IM 2
    im 2
endasm
site 00047   ; IN A,($BF)
site 00083   ; IN A,($DD)
site 000A3   ; OUT ($BF),A
site 000A7   ; OUT ($BF),A
site 000AC   ; OUT ($BF),A
site 000B0   ; OUT ($BF),A
site 000D3   ; OUT ($BF),A
site 000D6   ; OUT ($BF),A
site 000DF   ; OTIR
site 000E5   ; OUT ($BF),A
site 000E8   ; OUT ($BF),A
site 000F1   ; OTIR
site 000FB   ; OUT ($BF),A
site 00100   ; OUT ($BF),A
site 0010B   ; OTIR
site 002E5   ; IN A,($BF)
otir 002EE   ; OUTI
site 002F3   ; OUT ($BE),A
site 03B8D   ; OUT ($BF),A
site 03B90   ; OUT ($BF),A
site 03B94   ; OUT ($BF),A
site 03B99   ; OUT ($BF),A
otir 03BB1   ; OUTI
site 03BC1   ; OUT ($BE),A
site 03BC6   ; OUT ($BE),A
site 03DD8   ; IN A,($DC)
site 03DE1   ; IN A,($DD)
site 03E24   ; IN A,($DC)
site 03E2B   ; IN A,($DD)
site 03E98   ; OUT ($BF),A
site 03E9D   ; OUT ($BF),A
site 03EA2   ; OUT ($BE),A
site 03EA5   ; OUT ($BE),A
site 03EB3   ; OUT ($BF),A
site 03EB8   ; OUT ($BF),A
site 06E6A   ; OUT ($BF),A
site 06E6D   ; OUT ($BF),A
site 06E70   ; OUT ($BE),A
site 06E74   ; OUT ($BE),A
site 07184   ; OUT ($3F),A
site 07186   ; IN A,($DD)
site 07190   ; OUT ($3F),A
site 07192   ; IN A,($DD)
site 180BE   ; OUT ($7F),A
site 184A1   ; OUT ($7F),A
site 184FB   ; OUT ($7F),A
site 1851B   ; OTIR
site 18524   ; OUT ($7F),A
site 18528   ; OUT ($7F),A
site 1AFF0   ; OUT ($BF),A
site 1AFF5   ; OUT ($BF),A
site 1AFF8   ; OUT ($BE),A
site 1AFFC   ; OUT ($BE),A
site 1CC19   ; OUT ($BF),A
site 1CC1C   ; OUT ($BF),A
site 1CC20   ; OUT ($BF),A
site 1CC25   ; OUT ($BF),A
site 1CC4D   ; OUT ($BE),A
site 1CC52   ; OUT ($BE),A
mapst 00127   ; LD ($FFFF),A
mapst 0012E   ; LD ($FFFF),A
mapst 00137   ; LD ($FFFF),A
mapst 0013E   ; LD ($FFFF),A
mapst 00308   ; LD ($FFFF),A
mapst 00349   ; LD ($FFFF),A
mapst 00350   ; LD ($FFFF),A
mapst 00365   ; LD ($FFFF),A
mapst 0038C   ; LD ($FFFF),A
mapst 0041B   ; LD ($FFFF),A
mapst 005A5   ; LD ($FFFF),A
mapst 005AC   ; LD ($FFFF),A
mapst 009B9   ; LD ($FFFF),A
mapst 014AA   ; LD ($FFFF),A
mapst 014CE   ; LD ($FFFF),A
mapst 014D9   ; LD ($FFFF),A
mapst 014F7   ; LD ($FFFF),A
mapst 03D6F   ; LD ($FFFF),A
mapst 03D78   ; LD ($FFFF),A
mapst 03E76   ; LD ($FFFF),A
mapst 03ED4   ; LD ($FFFF),A
mapst 04125   ; LD ($FFFF),A
mapst 04133   ; LD ($FFFF),A
mapst 041D0   ; LD ($FFFF),A
mapst 041ED   ; LD ($FFFF),A
mapst 04B60   ; LD ($FFFF),A
mapst 04B8A   ; LD ($FFFF),A
mapst 05523   ; LD ($FFFF),A
mapst 05561   ; LD ($FFFF),A
mapst 0556B   ; LD ($FFFF),A
mapst 055AA   ; LD ($FFFF),A
mapst 055B4   ; LD ($FFFF),A
mapst 0562E   ; LD ($FFFF),A
mapst 06808   ; LD ($FFFF),A
mapst 06824   ; LD ($FFFF),A
mapst 06AD5   ; LD ($FFFF),A
mapst 06E60   ; LD ($FFFF),A
mapst 06E89   ; LD ($FFFF),A
mapst 07166   ; LD ($FFFF),A
mapst 07F55   ; LD ($FFFF),A
mapst 07F61   ; LD ($FFFF),A
mapst 07F6F   ; LD ($FFFF),A

# Court scroll column copies in bank 1, as native code in page 0. The routine at $40BC writes
# 24 name table cells of a map column, 2 bytes each from the RAM map at DE, to the VRAM
# address in HL and every 64 bytes below it; the one at $41D3 writes 8 cells, the tile byte
# from the bank 7 table at DE and a 0. Each cell takes two control and two data writes, about
# 150,000 cycles in the frame where the court scrolls to its end: the frame handler, which
# turns the display off at its start, then ends inside the next picture.
asm 040BC 26         ; LD B,$18 and the cell loop, up to the RET at $40D5
    rst $00
    db far_io, pg_ncol1, ent_ncol1
    ret
endasm
asm 041D3 25         ; LD B,$08 and the cell loop, up to the DJNZ at $41EA
    rst $00
    db far_io, pg_ncol2, ent_ncol2
    jp $41EC
endasm
page 0 ncol1 ncol2
; ncol1: as the game's $40BC-$40D5: HL = the VDP command word of the first cell, DE = the
; source. 24 runs of 2 bytes, 2 apart in the source and 64 apart in VRAM, in one jt_vwrite.
; ncol2: as the game's $41D3-$41EB: HL = the command word, DE = the tile bytes (bank 7 in
; slot 2). 8 runs of 1 byte from DE, then 8 runs of the 0 from this page, one VRAM byte on.
; Both return as the game's loop leaves the registers: B = 0, C kept, DE past the source,
; HL past the last cell, A = L and the flags of the last ADD A,$40. Interrupts are off while
; the entry runs on its own stack; the state at the site comes back at the end.
ncol1:  ld a,i                  ; P/V = the interrupt state at the site
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push bc
        push ix
        push iy
        ex de,hl                ; HL = the source, DE = the VRAM address
        ld bc,$0218             ; 24 runs of 2 bytes
        ld ix,2
        ld iy,64
        xor a                   ; the source as the game sees it
        call jt_vwrite
        ld bc,24*2
        add hl,bc
        ex de,hl
        ld bc,24*64
        jr ncend
ncol2:  ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push bc
        push ix
        push iy
        ex de,hl                ; HL = the source, DE = the VRAM address
        ld bc,$0108             ; 8 runs of 1 byte: the tile bytes
        ld ix,1
        ld iy,64
        xor a                   ; the source as the game sees it
        call jt_vwrite
        push hl
        inc de                  ; the second byte of each cell
        ld hl,zero
        ld ix,0
        ld a,1                  ; the source as mapped now: this page
        call jt_vwrite
        dec de
        pop hl
        ld bc,8
        add hl,bc
        ex de,hl
        ld bc,8*64
ncend:  add hl,bc               ; HL = the command word past the last cell
        pop iy
        pop ix
        pop bc
        ld b,0
        pop af
        ld sp,(gsp)
        jp po,.di
        ld a,l
        sub $40
        add a,$40
        ei
        ret
.di:    ld a,l
        sub $40
        add a,$40
        ret
zero:   db 0
gsp:    dw 0
        ds 32
stk:
endpage

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Great Volleyball (USA, Europe, Brazil).cht, "Team 2 Never Scores (Right Side)": RAM $C4F1
# is the score of the right side of the court; held at 0 the right side gets no points
poke "Right side no score"
ar 00C4-F100
endpoke
