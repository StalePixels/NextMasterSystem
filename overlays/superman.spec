# Superman - The Man of Steel (Europe, Brazil) (En), CRC32 6F9AC98F, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from the sitescan output with a 600 s reference I/O log and the
# entries of the interrupt routines, then decided by hand.
#
# Decisions:
# - $0010-$0012 (NOP) is the io vector. No code path or recording uses RST $10, and the game
#   reads only $0016 of the bytes after it (RST $18 at $0051: the bank is ($0016) OR E).
# - The interrupt handler at $0038 jumps through the word at $DFEE when it is not 0: $35C3
#   (play and most screens), $34F2, $355F and $357D (the ending, $336A, after the last
#   stage; $34F2 and $355F split the screen at line 169 with a line interrupt).
# - $0007-$0394 is a development debugger stub (RST $08, $20 and $28, mapper stores of bank
#   $CE, the ports $B1 and $8000-$8003). The game skips it: $03AE reads $0007 (not 0) and
#   jumps to $0400. Its I/O and mapper stores are patched all the same.
# - The byte scan found whole VDP routines that no path or recording reached ($26D6, $2ED4,
#   $2F26, $5AA8) and the PSG write at $1C81; they are patched.
# - The ending's line routine $355F and the mirrored pattern writer $47AB are replaced (see the
#   asm blocks and page 0 below).
name Superman - The Man of Steel
cart 6F9AC98F
hz 50		; No-Intro regions Europe, Brazil
vector 10 io
# The ending ($336A) splits the screen at line 169 with a line interrupt ($34F2, then $355F
# writes the text line's H scroll). hsplit gives the lines below the split their own map columns.
hsplit
# The ending's line routine $355F (line 169) turned line interrupts off (register 0 = $26)
# before it wrote the text line's H scroll (register 8). The runtime takes a register 8 write
# made with line interrupts off as one for the next frame, so the text line showed H = 0 and
# did not move. The block makes the same writes with register 8 first, then register 0.
asm 0355F 30  ; the line routine $355F-$357C
    rst $10
    db $0D            ; IN A,($BF)
    ld a,($C3E1)
    dec a
    ld ($C3E1),a
    rst $10
    db $05            ; OUT ($BF),A: register 8 = ($C3E1)
    ld a,$88
    rst $10
    db $05
    ld a,$26
    rst $10
    db $05            ; OUT ($BF),A: register 0 = $26, line interrupts off
    ld a,$80
    rst $10
    db $05
    ld hl,$34F2
    ld ($DFEE),hl
    ret
endasm
# $47AB writes the patterns of a mirrored object (bit 0 of (IX+$0A) set): each row of 3 source
# bytes through the bit mirror table at $0500, then a 0 byte, one OUT a byte. Through the
# runtime each row took about 5,900 cycles, a 5 by 3 tile object about 1.25 frames, and the
# game step that changed it took 3 frames where a Master System takes 2. The cave far-calls
# page 0 (sprf), which writes the same bytes with one jt_vwrite call.
asm 047AB 10  ; $47AB: EX DE,HL : LD A,E : DI : OUT ($BF),A : LD A,D : OR $40 : OUT ($BF),A
    rst $10
    db far_io, pg_sprf, ent_sprf
    jp $47FE
endasm
page 0 sprf
; sprf: as the game's $47AB-$47FD, the pattern writer for a mirrored object. DE = the source
; ((IY+4) columns of (IY+5)*24 bytes, column after column), HL = the VRAM address (bits 14 and
; 15 are the VDP command). The columns are written from the last source column to the first;
; each column is (IY+5)*8 rows, a row is its 3 source bytes through the mirror table at $0500
; (bank 0), then a 0 byte. The page builds the bytes in its own buffer and writes them with
; one jt_vwrite call. Returns as the game's loop leaves the registers: HL = the source minus
; one column, D = $05, E = the last source byte read, B = the rows of a column, C = 0, A = the
; bytes of a column, Z set, AF' = $0044; IX and IY kept; interrupts on, as the game's routine
; leaves them (it turns them on after its address write).
sprf:   di
        ld (gsp),sp
        ld sp,stk
        push ix
        push iy
        ld a,h
        and $3F
        ld h,a
        ld (vad),hl
        ld (src),de
        ld a,(iy+5)
        add a,a
        add a,a
        add a,a                 ; rows of a column: tiles * 8
        ld (rows),a
        cp 65
        jp nc,jt_fatal          ; more than 64 rows: a run of over 256 bytes
        ld c,a
        add a,a
        add a,c
        ld (cb),a               ; bytes of a source column: rows * 3
        ld a,(iy+4)
        ld (cols),a
        or a
        jp z,jt_fatal
        ld b,a
        ld hl,0
        ld a,(rows)
        ld e,a
        ld d,0
.mul:   add hl,de
        djnz .mul               ; HL = cols * rows
        ld de,OMAX/4+1
        or a
        sbc hl,de
        jp nc,jt_fatal          ; more bytes than the buffer holds
        ld de,obuf
        ld a,(cols)
        ld b,a
.col:   push bc
        ld hl,(src)
        dec b
        jr z,.c0
.cadd:  ld a,(cb)               ; source column b-1: src + (b-1) * column bytes
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        djnz .cadd
.c0:    ld a,(rows)
        ld b,a
.row:   ld c,3
.byt:   call rd
        ld (lastb),a
        inc hl
        push hl
        ld l,a
        ld h,$05
        ld a,(hl)               ; the mirror table at $0500
        pop hl
        ld (de),a
        inc de
        dec c
        jr nz,.byt
        xor a
        ld (de),a
        inc de
        djnz .row
        pop bc
        djnz .col
        ld a,(rows)
        add a,a
        add a,a
        ld b,a                  ; a column's bytes in VRAM (256 is 0)
        ld l,a
        ld h,0
        or a
        jr nz,.st
        inc h
.st:    push hl
        pop ix
        push hl
        pop iy                  ; source and VRAM step: one column
        ld a,(cols)
        ld c,a
        ld hl,obuf
        ld de,(vad)
        ld a,1                  ; the source as mapped now: this page
        call jt_vwrite
        pop iy
        pop ix
        ld sp,(gsp)
        ld hl,(src)
        ld a,(cb)
        ld c,a
        ld b,0
        or a
        sbc hl,bc               ; HL = source - column bytes
        ld a,(lastb)
        ld e,a
        ld d,$05
        xor a
        ex af,af'               ; AF' = $0044, as XOR A leaves it
        ld a,(rows)
        ld b,a
        ld c,1
        ld a,(cb)
        dec c                   ; C = 0, Z set
        ei
        ret
; rd: A = the byte at HL as the game sees it (jt_peek for $2000-$3FFF, where this page is).
rd:     ld a,h
        cp $40
        jr nc,.d
        cp $20
        jr c,.d
        jp jt_peek
.d:     ld a,(hl)
        ret
OMAX    equ 2048
gsp:    dw 0
vad:    dw 0
src:    dw 0
rows:   db 0
cb:     db 0
cols:   db 0
lastb:  db 0
obuf:   ds OMAX
        ds 64
stk:
endpage
asm 00396 2   ; IM 1 -> IM 2
    im 2
endasm
mapst 00056   ; LD ($FFFF),A
mapst 000B9   ; LD ($FFFF),A (debugger stub)
mapst 000C3   ; LD ($FFFF),A (debugger stub)
mapst 000D1   ; LD ($FFFF),A (debugger stub)
mapst 000DF   ; LD ($FFFF),A (debugger stub)
mapst 000F7   ; LD ($FFFF),A (debugger stub)
mapst 0018B   ; LD ($FFFF),A (debugger stub)
mapst 0019E   ; LD ($FFFF),A (debugger stub)
mapst 0020D   ; LD ($FFFF),A (debugger stub)
mapst 0021F   ; LD ($FFFF),A (debugger stub)
mapst 00230   ; LD ($FFFF),A (debugger stub)
mapst 00255   ; LD ($FFFF),A (debugger stub)
mapst 00261   ; LD ($FFFF),A (debugger stub)
mapst 0027A   ; LD ($FFFF),A (debugger stub)
mapst 0028D   ; LD ($FFFF),A (debugger stub)
mapst 002D9   ; LD ($FFFF),A (debugger stub)
mapst 002F0   ; LD ($FFFF),A (debugger stub)
mapst 002FC   ; LD ($FFFF),A (debugger stub)
mapst 0031B   ; LD ($FFFF),A (debugger stub)
mapst 0032A   ; LD ($FFFF),A (debugger stub)
mapst 00343   ; LD ($FFFF),A (debugger stub)
mapst 00351   ; LD ($FFFF),A (debugger stub)
mapst 00398   ; LD ($FFFC),A
mapst 0039B   ; LD ($FFFD),A
mapst 0039F   ; LD ($FFFE),A
mapst 003A3   ; LD ($FFFF),A
site 0000A   ; OUT ($BF),A (byte scan: an unreached routine)
site 00047   ; IN A,($BF)
site 00049   ; IN A,($C1)
site 00072   ; IN A,($DD) (byte scan: an unreached routine)
site 0008D   ; OUT ($BF),A (byte scan: an unreached routine)
site 003A6   ; IN A,($BF)
site 003B5   ; IN A,($ED)
site 01AF2   ; OUT ($7F),A
site 01B6F   ; OUT ($7F),A
site 01B87   ; OUT ($7F),A
site 01B93   ; OUT ($7F),A
site 01BA9   ; OUT ($7F),A
site 01BB3   ; OUT ($7F),A
site 01C81   ; OUT ($7F),A (byte scan: an unreached routine)
site 01C8C   ; OUT ($7F),A
site 01C93   ; OUT ($7F),A
site 02011   ; OUT ($BF),A
site 02015   ; OUT ($BF),A
site 0201B   ; OUT ($BE),A
site 02021   ; OUT ($BF),A
site 02025   ; OUT ($BF),A
site 02030   ; OUT ($BE),A
site 02036   ; OUT ($BE),A
site 020ED   ; OUT ($BF),A
site 020F2   ; OUT ($BF),A
site 020F5   ; IN A,($BE)
site 020FA   ; IN A,($BE)
site 0211E   ; OUT ($BF),A
site 02123   ; OUT ($BF),A
site 02127   ; OUT ($BE),A
site 02133   ; OUT ($BE),A
site 0214B   ; OUT ($BF),A
site 0214E   ; OUT ($BF),A
site 02171   ; IN A,($BE)
site 0217C   ; IN A,($BE)
site 02186   ; IN A,($BE)
site 02192   ; IN A,($BE)
site 021FC   ; OUT ($BF),A
site 02201   ; OUT ($BF),A
site 02205   ; OUT ($BE),A
site 0220C   ; OUT ($BE),A
site 02211   ; OUT ($BE),A
site 02216   ; OUT ($BE),A
site 02253   ; OUT ($BF),A
site 02258   ; OUT ($BF),A
site 02260   ; OUT ($BE),A
site 02267   ; OUT ($BE),A
site 0226C   ; OUT ($BE),A
site 02271   ; OUT ($BE),A
site 026DC   ; OUT ($BF),A (byte scan: an unreached routine)
site 026E0   ; OUT ($BF),A (byte scan: an unreached routine)
site 026F2   ; OUT ($BE),A (byte scan: an unreached routine)
site 026F8   ; OUT ($BE),A (byte scan: an unreached routine)
site 02726   ; OUT ($BF),A
site 02729   ; OUT ($BF),A
site 02743   ; OUT ($BE),A
site 02748   ; OUT ($BE),A
site 0275C   ; OUT ($BF),A
site 0275F   ; OUT ($BF),A
site 02D16   ; OUT ($BF),A
site 02D1A   ; OUT ($BF),A
site 02D1D   ; OUT ($BF),A
site 02D21   ; OUT ($BF),A
site 02D3A   ; IN A,($DC)
site 02E84   ; OUT ($BF),A
site 02E89   ; OUT ($BF),A
site 02E8D   ; OUT ($BE),A
site 02E97   ; OUT ($BF),A
site 02E9C   ; OUT ($BF),A
site 02EA1   ; OUT ($BE),A
site 02EAB   ; OUT ($BF),A
site 02EB0   ; OUT ($BF),A
site 02EBD   ; OUT ($BE),A
site 02EC2   ; OUT ($BE),A
site 02EC7   ; OUT ($BE),A
site 02ECC   ; OUT ($BE),A
site 02ED6   ; OUT ($BF),A (byte scan: an unreached routine)
site 02EDB   ; OUT ($BF),A (byte scan: an unreached routine)
site 02EE9   ; OUT ($BE),A
site 02EEE   ; OUT ($BE),A
site 02EF3   ; OUT ($BE),A
site 02EFA   ; OUT ($BE),A
site 02F03   ; OUT ($BF),A
site 02F08   ; OUT ($BF),A
site 02F0C   ; OUT ($BE),A
site 02F13   ; OUT ($BE),A
site 02F19   ; OUT ($BE),A
site 02F1F   ; OUT ($BE),A
site 02F28   ; OUT ($BF),A (byte scan: an unreached routine)
site 02F2B   ; OUT ($BF),A (byte scan: an unreached routine)
site 02F30   ; IN A,($BE) (byte scan: an unreached routine)
site 02F3D   ; OUT ($BF),A
site 02F41   ; OUT ($BF),A
site 02F47   ; OUT ($BE),A
site 02F51   ; OUT ($BF),A
site 02F55   ; OUT ($BF),A
site 02F59   ; OUT ($BE),A
site 02FBC   ; OUT ($BF),A
site 02FC0   ; OUT ($BF),A
site 02FC7   ; OUT ($BE),A
site 0301A   ; OUT ($BF),A
site 0301E   ; OUT ($BF),A
site 0341F   ; OUT ($BF),A
site 03423   ; OUT ($BF),A
site 03427   ; OUT ($BF),A
site 0342B   ; OUT ($BF),A
site 03509   ; IN A,($BF)
site 0350D   ; OUT ($BF),A
site 03511   ; OUT ($BF),A
site 03515   ; OUT ($BF),A
site 03519   ; OUT ($BF),A
site 0351C   ; OUT ($BF),A
site 03520   ; OUT ($BF),A
site 03556   ; IN A,($DD)
site 03594   ; IN A,($BF)
site 03599   ; OUT ($BF),A
site 0359D   ; OUT ($BF),A
site 0359F   ; IN A,($DD)
site 035F1   ; IN A,($BF)
site 03612   ; IN A,($DD)
site 03624   ; OUT ($BF),A
site 03628   ; OUT ($BF),A
site 0362D   ; OUT ($BF),A
site 03631   ; OUT ($BF),A
site 0363A   ; OUT ($BF),A
site 0363E   ; OUT ($BF),A
site 0364E   ; OUT ($BE),A
site 0365C   ; OUT ($BE),A
site 03667   ; OUT ($BE),A
site 03671   ; OUT ($BE),A
site 03676   ; OUT ($BE),A
site 03678   ; OUT ($BE),A
site 0367A   ; OUT ($BE),A
site 0367C   ; OUT ($BE),A
site 0367E   ; OUT ($BE),A
site 03680   ; OUT ($BE),A
site 03682   ; OUT ($BE),A
site 03684   ; OUT ($BE),A
site 03691   ; OUT ($BE),A
site 03699   ; OUT ($BE),A
site 0369D   ; OUT ($BF),A
site 036A1   ; OUT ($BF),A
site 036A9   ; OUT ($BE),A
site 036B2   ; OUT ($BE),A
site 036BF   ; OUT ($BE),A
site 036C5   ; OUT ($BE),A
site 036CF   ; OUT ($BE),A
site 036D5   ; OUT ($BE),A
site 036E0   ; OUT ($BE),A
site 036E9   ; OUT ($BE),A
site 036F5   ; OUT ($BE),A
site 036FC   ; OUT ($BE),A
site 03706   ; OUT ($BF),A
site 0370A   ; OUT ($BF),A
site 037F0   ; OUT ($BF),A
site 037F4   ; OUT ($BF),A
site 03CF1   ; OUT ($BF),A
site 03CF6   ; OUT ($BF),A
site 03CF9   ; OUT ($BE),A
site 03CFD   ; OUT ($BE),A
site 03D45   ; OUT ($BF),A
site 03D4A   ; OUT ($BF),A
site 03D4D   ; OUT ($BE),A
site 03D51   ; OUT ($BE),A
site 03DD4   ; OUT ($BF),A
site 03DD9   ; OUT ($BF),A
site 03E02   ; OUT ($BE),A
site 03E07   ; OUT ($BE),A
site 03E3B   ; OUT ($BF),A
site 03E40   ; OUT ($BF),A
site 03E43   ; OUT ($BE),A
site 03E48   ; OUT ($BE),A
site 046FB   ; OUT ($BF),A
site 04700   ; OUT ($BF),A
site 0472D   ; OUT ($BE),A
site 04732   ; OUT ($BE),A
site 04737   ; OUT ($BE),A
site 0473C   ; OUT ($BE),A
site 0475B   ; OUT ($BE),A
site 04782   ; OUT ($BF),A
site 04787   ; OUT ($BF),A
site 0478B   ; OUT ($BE),A
site 04791   ; OUT ($BE),A
site 04797   ; OUT ($BE),A
site 0479E   ; OUT ($BE),A
site 047DD   ; OUT ($BE),A
site 047E4   ; OUT ($BE),A
site 047EB   ; OUT ($BE),A
site 047F0   ; OUT ($BE),A
site 04924   ; OUT ($BF),A
site 04927   ; OUT ($BF),A
site 0492D   ; IN A,($BE)
site 04934   ; IN A,($BE)
site 04BA9   ; OUT ($BF),A
site 04BAE   ; OUT ($BF),A
site 04BCC   ; OUT ($BE),A
site 04BD2   ; OUT ($BE),A
site 04BD8   ; OUT ($BE),A
site 04BDE   ; OUT ($BE),A
site 04BEE   ; OUT ($BE),A
site 04BF3   ; OUT ($BE),A
site 04BFA   ; OUT ($BE),A
site 04C01   ; OUT ($BE),A
site 04C61   ; OUT ($BF),A
site 04C68   ; OUT ($BF),A
site 04C6D   ; OUT ($BE),A
site 04C73   ; OUT ($BE),A
site 04C7E   ; OUT ($BF),A
site 04C85   ; OUT ($BF),A
site 04C8C   ; OUT ($BE),A
site 04C92   ; OUT ($BE),A
site 05ABA   ; OUT ($BF),A (byte scan: an unreached routine)
site 05ABF   ; OUT ($BF),A (byte scan: an unreached routine)
site 05AC3   ; OUT ($BE),A (byte scan: an unreached routine)
site 05AC9   ; OUT ($BE),A (byte scan: an unreached routine)

# Superman - The Man of Steel (Europe, Brazil).cht, "Infinite Life" (also in the Europe
# Action Replay file): RAM $CC15 is the energy, 20 at full; held at 20 a hit costs nothing
poke "Infinite energy"
ar 00CC-1514
endpoke

# Superman - The Man of Steel (Europe, Brazil).cht, "Invulnerability": RAM $C424 is the hit
# timer; held at $39 no hit lands
poke "Invulnerability"
ar 00C4-2439
endpoke
