# Home Alone (Europe), CRC32 C9DBF936, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from sitescan output with a reference I/O log (600 s of
# random input).
# Decisions:
# - No free RST vector: $0000-$0002 (DI; LD SP part) becomes the vector. The game starts at
#   $0004 with the SP its LD SP,nn sets.
# - The reset button code at $7C67 (the frame handler reads port $DD bit 4) ends with
#   JP $0000; it jumps to $0004, the game's start after DI, LD SP and IM 1. The code at
#   $0080 sets SP again at $00B8. The game runs no RST $00.
# - Register 0 has line interrupts on (bit 4; register 10 = $A0, line 160), set only from
#   the VDP init tables at $BEB7 and $BECE in bank 15 (36 OUTIs from $BEA9 and $BEC9,
#   called through $7C79 and $7C8A). The interrupt handler at $7AB1 returns at once from a
#   line interrupt ($7AB7), and no code tests the status bits that its status read clears.
#   The frame handler writes H scroll ($697E) after the sound driver, the game work and the
#   map column or row copy, which on the Next can end in the picture, and with line
#   interrupts on the runtime moves the tilemap at once: the picture tears at that line.
#   Both tables' register 0 value becomes $26, with line interrupts off, so the runtime
#   sets each H scroll write at line 0 of the next picture.
# - workline 1: the H scroll write comes up to 75 lines after the frame interrupt, and the
#   once-a-frame work at line 248 (56 lines after it) then took the old value in some
#   frames, so the scroll moved 2, 0, 4, 2 pixels where the game moves it 2, 2, 2, 2. At
#   line 1 the work takes every frame's write.
name Home Alone
cart C9DBF936
hz 50		; No-Intro region Europe
vector 00 io
start 0004 DFF0
workline 1
asm 00004 2   ; IM 1 -> IM 2
    im 2
endasm
asm 07C76 3   ; JP $0000 after the reset button: $0000 is the io vector
    jp $0004
endasm
asm 3FEB7 1   ; register 0 = $36 in the VDP init table at $BEB7 (bank 15): $26, no line interrupt
    db $26
endasm
asm 3FECE 1   ; register 0 = $36 in the VDP init table at $BECE (bank 15): $26, no line interrupt
    db $26
endasm
site 0028C   ; OUT (C),A
site 0029E   ; OUT (C),A
site 003EC   ; OTIR
site 003F9   ; OTIR
site 005F5   ; IN A,($DC)
site 01010   ; OUT ($BE),A
site 011F2   ; OUT ($BE),A
site 01257   ; OUT ($BE),A
site 0125E   ; OUT ($BE),A
site 0212F   ; OTIR
site 0213C   ; OTIR
site 0214E   ; OUT (C),A
site 0215F   ; OUT (C),A
site 02163   ; OUT (C),A
site 024EC   ; IN A,($DC)
site 0271D   ; OUT ($BE),A
site 02727   ; OUT ($BE),A
site 02738   ; IN A,($DC)
site 02783   ; IN A,($DC)
site 0279E   ; OUT ($BE),A
site 027B9   ; OUT ($BE),A
site 027BD   ; OUT ($BE),A
site 027C2   ; OUT ($BE),A
site 027D3   ; OUT ($BE),A
site 027D9   ; OUT ($BE),A
site 027E4   ; OUT ($BE),A
site 027EA   ; OUT ($BE),A
site 0281B   ; IN A,($DC)
site 02867   ; IN A,($DC)
site 02882   ; OUT ($BE),A
site 02887   ; OUT ($BE),A
site 028AD   ; IN A,($DC)
site 028C7   ; IN A,($DC)
site 028E1   ; IN A,($DC)
site 02923   ; IN A,($DC)
site 029BC   ; IN A,($DC)
site 029D4   ; IN A,($DC)
site 029EC   ; IN A,($DC)
site 02A06   ; IN A,($DC)
site 02A71   ; OUT ($BE),A
site 02A79   ; OUT ($BE),A
site 02AF2   ; OUT ($BE),A
site 02AF9   ; OUT ($BE),A
site 02B45   ; OUT (C),A
site 02BA2   ; OUT ($BF),A
site 02BA9   ; OUT ($BF),A
site 02BAE   ; OUT ($BE),A
site 02BED   ; OUT ($BF),A
site 02BF3   ; OUT ($BF),A
site 02C06   ; OUT ($BF),A
site 02C0C   ; OUT ($BF),A
site 02C59   ; OUTI
site 02C5E   ; OUTI
site 02C66   ; IN A,($DC)
site 052AE   ; OUT ($BE),A
site 052B5   ; OUT ($BE),A
site 052C2   ; OUT ($BE),A
site 052C9   ; OUT ($BE),A
site 052D7   ; OUT ($BE),A
site 052DE   ; OUT ($BE),A
site 052EB   ; OUT ($BE),A
site 052F2   ; OUT ($BE),A
site 05304   ; OUT ($BE),A
site 0530B   ; OUT ($BE),A
site 05318   ; OUT ($BE),A
site 0531F   ; OUT ($BE),A
site 0532C   ; OUT ($BE),A
site 05333   ; OUT ($BE),A
site 05340   ; OUT ($BE),A
site 05347   ; OUT ($BE),A
site 06DE5   ; OUT ($BF),A
site 06DED   ; OUT ($BF),A
site 06DF3   ; IN A,($BE)
site 06DF9   ; IN A,($BE)
site 06E08   ; OUT ($BF),A
site 06E0D   ; OUT ($BF),A
site 06E2D   ; OUTI
site 06E2F   ; OUTI
site 06E3D   ; OUT ($BF),A
site 06E43   ; OUT ($BF),A
site 06E62   ; OUTI
site 06E64   ; OUTI
site 06E7C   ; OUTI
site 06E7E   ; OUTI
site 06E8C   ; OUT ($BF),A
site 06E92   ; OUT ($BF),A
site 06E94   ; OUTI
site 06E96   ; OUTI
site 06EA4   ; OUT ($BF),A
site 06EAA   ; OUT ($BF),A
site 06EC5   ; OUT ($BF),A
site 06ECA   ; OUT ($BF),A
site 06EE6   ; OUTI
site 06EE8   ; OUTI
site 06F00   ; OUT ($BF),A
site 06F05   ; OUT ($BF),A
site 06F24   ; OUTI
site 06F26   ; OUTI
site 06F36   ; OUTI
site 06F38   ; OUTI
site 06F4C   ; OUT ($BF),A
site 06F51   ; OUT ($BF),A
site 06F55   ; OUTI
site 06F57   ; OUTI
site 06F6F   ; OUT ($BF),A
site 06F74   ; OUT ($BF),A
site 070A1   ; OUT ($BE),A
site 070A8   ; OUT ($BE),A
site 070B4   ; OUT ($BE),A
site 070BB   ; OUT ($BE),A
site 07182   ; OTIR
site 0718F   ; OTIR
site 075DC   ; OTIR
site 075E0   ; OTIR
site 075FA   ; OTIR
site 075FE   ; OTIR
site 07603   ; OUT (C),A
site 07640   ; OTIR
site 0764C   ; OTIR
site 07687   ; OTIR
site 0768B   ; OTIR
site 07700   ; OTIR
site 079AD   ; IN A,($DC)
site 079BC   ; IN A,($DC)
site 07A1B   ; IN A,($DC)
site 07AB3   ; IN A,($BF)
site 07ABA   ; IN A,($DD)
site 07B3C   ; OTIR
site 07B61   ; OUT ($BF),A
site 07B67   ; OUT ($BF),A
site 07B8C   ; OUT ($BE),A
site 07BAF   ; OUT ($BF),A
site 07BB5   ; OUT ($BF),A
site 07BFB   ; OUT ($BE),A
site 07CB1   ; OUT ($BF),A
site 07CB9   ; OUT ($BF),A
site 07CC1   ; OUT ($BF),A
site 07CC9   ; OUT ($BF),A
site 07CD6   ; OUT ($BF),A
site 07CE3   ; OUT ($BF),A
site 07CEA   ; OUT ($BE),A
site 07DBF   ; OUT ($BF),A
site 07DC5   ; OUT ($BF),A
site 07DCF   ; OUT ($BE),A
site 07DE9   ; OUT ($BE),A
site 07F6B   ; OUT (C),D
site 07F71   ; OUT (C),E
site 07F77   ; OUT (C),H
site 07F7D   ; OUT (C),L
site 3E31D   ; OUT ($7F),A
site 3E321   ; OUT ($7F),A
site 3E32E   ; OUT ($7F),A
site 3E332   ; OUT ($7F),A
site 3E363   ; OUT ($7F),A
site 3E37A   ; OUT ($7F),A
site 3E38E   ; OUT ($7F),A
site 3E39D   ; OUT ($7F),A
site 3E3B4   ; OUT ($7F),A
site 3E3C8   ; OUT ($7F),A
site 3E3F5   ; OUT ($7F),A
site 3E408   ; OUT ($7F),A
site 3E41F   ; OUT ($7F),A
site 3E425   ; OUT ($7F),A
site 3E449   ; OUT ($7F),A
site 3E460   ; OUT ($7F),A
site 3E474   ; OUT ($7F),A
site 3E4D1   ; OUT ($7F),A
site 3E659   ; IN A,($BF)
site 3E65B   ; IN A,($C1)
site 3E6CD   ; OUT ($7F),A
site 3E6D2   ; OUT ($7F),A
site 3E6E6   ; OUT ($7F),A
site 3E6F9   ; OUT ($7F),A
site 3E705   ; OUT ($7F),A
site 3E718   ; OUT ($7F),A
site 3FEB1   ; OUTI
mapst 00081   ; LD ($FFFC),A
mapst 00084   ; LD ($FFFD),A
mapst 00088   ; LD ($FFFE),A
mapst 0008C   ; LD ($FFFF),A
mapst 02C87   ; LD ($FFFF),A
mapst 02CA9   ; LD ($FFFF),A
mapst 067D2   ; LD ($FFFF),A
mapst 067EB   ; LD ($FFFF),A
mapst 0686E   ; LD ($FFFF),A
mapst 06887   ; LD ($FFFF),A
mapst 06FE7   ; LD ($FFFF),A
mapst 07194   ; LD ($FFFF),A
mapst 073D9   ; LD ($FFFF),A
mapst 0740D   ; LD ($FFFF),A
mapst 075CF   ; LD ($FFFF),A
mapst 075E5   ; LD ($FFFF),A
mapst 075ED   ; LD ($FFFF),A
mapst 0760A   ; LD ($FFFF),A
mapst 0763A   ; LD ($FFFF),A
mapst 07651   ; LD ($FFFF),A
mapst 07681   ; LD ($FFFF),A
mapst 07690   ; LD ($FFFF),A
mapst 076FA   ; LD ($FFFF),A
mapst 07705   ; LD ($FFFF),A
mapst 07714   ; LD ($FFFF),A
mapst 077EA   ; LD ($FFFF),A
mapst 07CEF   ; LD ($FFFF),A
mapst 07F56   ; LD ($FFFF),A

# Map column copy in bank 1, as native code in page 0. The routine at $6EB4 (with its loop
# at $6F29, called only from it) writes one map column of 28 name table cells: for each map
# byte at IX (IX steps by the map width at $C056) the metatile pointer from the tables at
# $C900 and $CA00, and from the metatile the cell of the left or right half (D bit 1), top
# and bottom; the VRAM address steps by 64 and wraps from $3F00 to $3800. With E not 0 the
# column starts and ends on the bottom and top halves of a metatile. Through the I/O traps
# each 2-byte cell costs about 8,000 cycles, and in a frame where the play area scrolls
# sideways the column copy (about 131 Next lines) pushes the frame handler's H scroll write
# ($697E) into the picture: the picture tears at that line.
asm 06EB4 5          ; DI; EX DE,HL; LD C,$BE: the column copy, up to its RET at $6F28 or $6F7A
    rst $00
    db far_io, pg_ncol, ent_ncol
    ret
endasm
# Map row copy in bank 1, as native code in page 0. The routine at $6DFF (with its loop at
# $6E67) writes one map row of 32 name table cells, called from $69E4 and $69FE when the
# play area scrolls up or down. For each map byte at IX (IX steps by 1) the metatile pointer
# from the tables at $C900 and $CA00, and from the metatile the 4 bytes at the offset in E
# (stored in $C029): the left and right cells of its top or bottom half. With D = 0 the row
# starts on the right cell of the metatile before IX and ends on the left cell of the 16th.
# The VRAM address steps by 2 and wraps inside its 64-byte row. Through the I/O traps the
# row copy pushes the frame handler's V scroll write ($6991) past the once-a-frame work at
# line 1 (`workline 1`): the picture stops for one frame in each 8-line row, then jumps.
asm 06DFF 5          ; DI; EX DE,HL; LD C,$BE; LD A,L: the row copy, up to its RET at $6E66 or $6EB3
    rst $00
    db far_io, pg_nrow, ent_nrow
    ret
endasm
page 0 ncol nrow
; ncol: as the game's $6EB4-$6F7A. HL = the VRAM address of the first cell, D bit 1 = the
; metatile half (clear: right half, IX one back), E = 0: the column starts on a top half,
; else on a bottom half; IX = the map byte of the first metatile. Writes $C029 (the half's
; byte offset, 0 or 2) as the game does. Returns as the game's routine leaves the registers
; that its callers use: IX past the last map byte read, DE = the VRAM address the game's
; last control write set, B = 0, C = $BE. Interrupts are on at the end when E was 0 (the
; game's loop ends with EI) and off otherwise. Reads the map and the metatiles through
; jt_peek where they can be in $2000-$3FFF; the cell bytes go to a buffer in this page and
; into VRAM in one jt_vwrite, or two when the column wraps.
ncol:   di
        ld (gsp),sp
        ld sp,stk
        push iy
        ld a,d
        and 2
        jr nz,.s0
        dec ix
.s0:    xor 2
        ld (sv),a
        ld ($C029),a
        ld a,e
        ld (half),a
        ld (v0),hl
        ex de,hl                ; DE = the VRAM address of the next cell
        ld iy,buf
        xor a
        ld (cnt),a
        ld a,28
        ld (wrap),a
        ld a,(half)
        or a
        jr z,.top
        call meta               ; the first cell: the bottom half (+4), with carry
        ld a,(sv)
        add a,4
        call addhl
        call cell
        call step
        call next
        ld b,13
        call passes
        call meta               ; the last cell: the top half, with carry
        ld a,(sv)
        call addhl
        call cell
        jr .out
.top:   ld b,14
        call passes
.out:   ld (vend),de
        ld hl,buf               ; the cells up to the wrap
        ld de,(v0)
        ld a,(wrap)
        ld c,a
        ld b,2
        push ix
        ld ix,2
        ld iy,64
        ld a,1
        call jt_vwrite
        ld a,(wrap)
        cp 28
        jr z,.done
        ld c,a                  ; the cells after the wrap
        ld a,28
        sub c
        ld b,0
        add hl,bc
        add hl,bc
        ld c,a
        ld b,2
        ld de,(vwrap)
        ld a,1
        call jt_vwrite
.done:  pop ix
        ld de,(vend)
        ld bc,$00BE
        pop iy
        ld sp,(gsp)
        ld a,(half)
        or a
        ret nz
        ei
        ret
; passes: B metatiles, the top and bottom cells of each, as the game's loop at $6F29
passes: push bc
        call meta
        ld a,(sv)               ; the half's offset, added to L only, as the game does
        add a,l
        ld l,a
        call cell               ; the top cell
        inc hl
        inc hl
        call next
        call cell               ; the bottom cell
        call step
        call next
        pop bc
        djnz passes
        ret
; meta: HL = the metatile pointer of the map byte at IX
meta:   push ix
        pop hl
        call peek
        ld l,a
        ld h,$C9
        ld c,(hl)
        inc h
        ld h,(hl)
        ld l,c
        ret
; cell: 2 bytes from HL (on by 2) to the buffer at IY, and one more cell counted
cell:   call peek
        ld (iy+0),a
        inc hl
        call peek
        ld (iy+1),a
        inc hl
        inc iy
        inc iy
        ld a,(cnt)
        inc a
        ld (cnt),a
        ret
; step: IX on by the map width at $C056
step:   ld bc,($C056)
        add ix,bc
        ret
; next: DE on by a row (64); from $3F00 back to $3800, noting the cell where it wraps
next:   ld a,e
        add a,$40
        ld e,a
        ld a,d
        adc a,0
        ld d,a
        cp $3F
        ret c
        sub 7
        ld d,a
        ld a,(cnt)
        cp 28
        ret z
        ld (wrap),a
        ld (vwrap),de
        ret
addhl:  add a,l
        ld l,a
        ret nc
        inc h
        ret
; peek: A = the byte the game sees at HL
peek:   ld a,h
        and $E0
        cp $20
        jp z,jt_peek
        ld a,(hl)
        ret
; nrow: as the game's $6DFF-$6EB3. HL = the VRAM address of the first cell, E = the byte
; offset in each metatile (written to $C029 as the game does), D = 0: the row starts on a
; right cell, IX = the map byte of the first metatile. Returns as the game's routine leaves
; the registers: IX past the last map byte read, B and C as its OUTIs leave them (B = 0 or
; $FE, C = $BE); with D not 0 HL = the VRAM address after the row (its first cell), DE =
; the metatile byte after the last read, interrupts on; with D = 0 HL = the metatile byte
; after the last read, DE = the VRAM address of the last cell, interrupts off. Reads the
; map and the metatiles through jt_peek where they can be in $2000-$3FFF; the cell bytes go
; to a buffer in this page and into VRAM in one jt_vwrite, or two when the row wraps.
nrow:   di
        ld (gsp),sp
        ld sp,stk
        push iy
        ld a,e
        ld (sv),a
        ld ($C029),a
        ld (v0),hl
        ld a,d
        ld (half),a
        ld de,rbuf
        or a
        jr nz,.full
        dec ix                  ; the right cell of the metatile before IX
        call meta
        ld a,(sv)
        add a,2
        call addhl
        call rcell
        inc ix
        ld b,15
        call rpass
        call meta               ; the left cell of the last metatile
        ld a,(sv)
        call addhl
        call rcell
        jr .out
.full:  ld b,16
        call rpass
.out:   ld (vend),hl
        ld de,(v0)              ; the cells up to the end of the VRAM row
        ld a,e
        and $3F
        ld c,a
        ld a,64
        sub c
        ld b,a
        push bc
        ld c,1
        ld hl,rbuf
        push ix
        ld ix,64
        ld iy,64
        ld a,1
        call jt_vwrite
        pop ix
        pop bc
        ld a,c
        or a
        jr z,.done
        ld e,b                  ; the cells after the wrap, from the start of the row
        ld d,0
        add hl,de
        ld b,c
        ld c,1
        ld de,(v0)
        ld a,e
        and $C0
        ld e,a
        push ix
        ld ix,64
        ld iy,64
        ld a,1
        call jt_vwrite
        pop ix
.done:  ld bc,$00BE
        ld a,(half)
        or a
        jr z,.part
        ld hl,(v0)
        ld de,(vend)
        pop iy
        ld sp,(gsp)
        ei
        ret
.part:  ld b,$FE
        ld hl,(v0)              ; DE = the last cell: 62 bytes on, inside the row
        ld a,l
        add a,62
        and $3F
        ld e,a
        ld a,l
        and $C0
        or e
        ld e,a
        ld d,h
        ld hl,(vend)
        pop iy
        ld sp,(gsp)
        ret
; rpass: B metatiles, the 4 bytes of each at the offset, as the game's loop at $6E67
rpass:  push bc
        call meta
        ld a,(sv)
        call addhl
        call rcell
        call rcell
        inc ix
        pop bc
        djnz rpass
        ret
; rcell: 2 bytes from HL (on by 2) to DE (on by 2)
rcell:  call peek
        ld (de),a
        inc hl
        inc de
        call peek
        ld (de),a
        inc hl
        inc de
        ret
sv:     db 0
half:   db 0
cnt:    db 0
wrap:   db 0
v0:     dw 0
vwrap:  dw 0
vend:   dw 0
gsp:    dw 0
buf:    ds 56
rbuf:   ds 64
        ds 48
stk:
endpage

# Home Alone (Europe).cht, "Infinite Time" (also in the Action Replay file): RAM $C015 is the
# countdown clock, held at $40; the clock never reaches 0, where a life is lost
poke "Infinite time"
ar 00C0-1540
endpoke
