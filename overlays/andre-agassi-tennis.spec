# Andre Agassi Tennis (Europe, Brazil) (En), CRC32 F499034D, 256K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output with reference I/O logs of 600 s
# (random input) and 120 s (no input), then decided by hand.
#
# Decisions:
# - No free RST vector, so $0000-$0002 (DI; IM 1) is the io vector and the game starts
#   at $0003.
# - The game runs from one line interrupt a frame (register 10 $A0 or $C0; the frame
#   interrupt is never turned on). The handler at $0C53 runs the game state through
#   CALL $0CC5 (JP (HL)) at $0C91, from a table of JP nn entries at $16B6 (index $C122),
#   and the sub-state through the same JP (HL) at $1055, from a table at $11E7 (index
#   $C121). The sites in those handlers were taken from a scan with the tables'
#   addresses as entry points.
# - The game resets itself with JP $0000 at $039E, $07B5 and $0C70. All three run in the
#   line interrupt handler or a state handler it calls, with interrupts off, so each
#   becomes JP $0003, after the vector. ($0C70 is the Reset button, port $DD bit 4,
#   which the runtime never reports pressed.)
# - From reset to the start of play the game has only line interrupts on, with register
#   10 at $C0 (the VDP register table at $0BC1), so its one interrupt a frame is the line
#   event at the end of line 192. The runtime takes a register 10 of 192 or more as no
#   line event, and the game would get no interrupt at all. The table byte becomes $BF:
#   the event comes at the end of line 191, one line earlier. Play sets register 10 to
#   $A0 at $3ED9 (line 160), which the runtime handles as it is.
# - No code runs from slot 2: no call or jump in the cart leads there, and banks 2-15
#   hold only data.
# - Page 0 replaces the sprite tile unpacker at $2974. It writes each 8x8 tile row as four
#   OUT ($BE),A ($29BA-$29CD, $29FD-$2A10 and the flipped forms' $2A56-$2A69,
#   $2A99-$2AAC), 32 writes a tile, and through the runtime's traps it held about one
#   frame of play in 25. unpk runs the game's own loops into a buffer and writes the tile
#   with one jt_vwrite call. The sites in the old loops stay patched but are not reached.
# - Not patched: the routine at $0177 (a sprite table write, OUT at $0178-$019A) has no
#   caller, jump or address load anywhere in the cart.
name Andre Agassi Tennis
cart F499034D
hz 50		; No-Intro region Europe
vector 00 io
start 0003
poke 00BCB C0 BF   ; VDP register 10: line 192 -> line 191
asm 0039E 3   ; JP $0000 (reset)
    jp $0003
endasm
asm 007B5 3   ; JP $0000 (reset)
    jp $0003
endasm
asm 00C70 3   ; JP $0000 (Reset button)
    jp $0003
endasm
site 00008   ; OUT ($BF),A
site 0000C   ; OUT ($BF),A
site 000FD   ; OUT ($BF),A
site 00102   ; OUT ($BF),A
site 00118   ; OUT ($BF),A
site 0011E   ; OUT ($BF),A
site 00125   ; OUT ($BE),A
site 0012B   ; OUT ($BF),A
site 00131   ; OUT ($BF),A
site 00136   ; OUT ($BE),A
site 00153   ; OUT ($BF),A
site 00159   ; OUT ($BF),A
site 00161   ; OUT ($BE),A
site 00168   ; OUT ($BF),A
site 0016E   ; OUT ($BF),A
site 00174   ; OUT ($BE),A
site 0019E   ; OUT ($BF),A
site 001A5   ; OUT ($BF),A
site 001AF   ; OUT ($BE),A
site 001CA   ; OUT ($BF),A
site 001CE   ; OUT ($BF),A
site 001D4   ; OUT ($BE),A
site 001D9   ; OUT ($BE),A
site 001EA   ; OUT ($BF),A
site 001ED   ; OUT ($BF),A
site 001F0   ; OUT ($BE),A
site 001F6   ; OUT ($BE),A
site 0048A   ; OUT ($BF),A
site 00491   ; OUT ($BF),A
site 0078B   ; IN A,($DC)
site 007BE   ; IN A,($DC)
site 007C1   ; IN A,($DD)
site 0096D   ; OUT ($BF),A
site 00971   ; OUT ($BF),A
site 00977   ; IN A,($BE)
site 00997   ; OUT ($BF),A
site 0099B   ; OUT ($BF),A
site 009A4   ; OUT ($BE),A
site 00A18   ; OUT ($BF),A
site 00A1D   ; OUT ($BF),A
site 00A3B   ; OUT ($BE),A
site 00B0D   ; OUT ($BF),A
site 00B12   ; OUT ($BF),A
site 00B45   ; OUT ($BE),A
site 00B4E   ; OUT ($BE),A
site 00BB7   ; OUT ($BF),A
site 00BBD   ; OUT ($BF),A
site 00C61   ; IN A,($BF)
site 00C63   ; IN A,($DD)
site 00CF4   ; OUT ($BF),A
site 00CF8   ; OUT ($BF),A
site 00D0D   ; OUT ($BF),A
site 00D11   ; OUT ($BF),A
site 00DBA   ; OUT ($BF),A
site 00DBF   ; OUT ($BF),A
site 00DD6   ; OUT ($BE),A
site 00DDC   ; OUT ($BE),A
site 00DF5   ; OUT ($BF),A
site 00DFC   ; OUT ($BF),A
site 010C2   ; OUT ($BF),A
site 010C5   ; OUT ($BF),A
site 010D5   ; OUT ($BE),A
site 010E0   ; OUT ($BE),A
site 010E8   ; OUT ($BE),A
site 010F2   ; OUT ($BE),A
site 01125   ; OUT ($BF),A
site 01129   ; OUT ($BF),A
site 0112E   ; OUT ($BE),A
site 016E8   ; OUT ($BF),A
site 016ED   ; OUT ($BF),A
site 01708   ; OUT ($BE),A
site 01712   ; OUT ($BE),A
site 0181D   ; OUT ($BF),A
site 01820   ; OUT ($BF),A
site 01831   ; OUT ($BF),A
site 01834   ; OUT ($BF),A
site 01839   ; OUT ($BE),A
site 01841   ; OUT ($BE),A
site 01F88   ; OUT ($BF),A
site 01F8D   ; OUT ($BF),A
site 0202F   ; OUT ($BE),A
site 0206C   ; OUT ($BE),A
site 02161   ; OUT ($BF),A
site 0216B   ; OUT ($BF),A
site 022A7   ; OUT ($BF),A
site 022AE   ; OUT ($BF),A
site 022B2   ; OUT ($BE),A
site 022B9   ; OUT ($BE),A
site 022C4   ; OUT ($BF),A
site 022C8   ; OUT ($BF),A
site 022CD   ; OUT ($BE),A
site 022D2   ; OUT ($BE),A
site 029BA   ; OUT ($BE),A
site 029C0   ; OUT ($BE),A
site 029C6   ; OUT ($BE),A
site 029CD   ; OUT ($BE),A
site 029FD   ; OUT ($BE),A
site 02A03   ; OUT ($BE),A
site 02A09   ; OUT ($BE),A
site 02A10   ; OUT ($BE),A
site 02A56   ; OUT ($BE),A
site 02A5C   ; OUT ($BE),A
site 02A62   ; OUT ($BE),A
site 02A69   ; OUT ($BE),A
site 02A99   ; OUT ($BE),A
site 02A9F   ; OUT ($BE),A
site 02AA5   ; OUT ($BE),A
site 02AAC   ; OUT ($BE),A
site 02AB7   ; OUT ($BF),A
site 02ABE   ; OUT ($BF),A
site 02ADD   ; OUT ($BE),A
site 02AE3   ; OUT ($BE),A
site 03E5A   ; OUT ($BF),A
site 03E5E   ; OUT ($BF),A
site 03E64   ; OUT ($BE),A
site 03EDB   ; OUT ($BF),A
site 03EDF   ; OUT ($BF),A
site 044F1   ; OUT ($7F),A
site 044FA   ; OUT ($7F),A
site 0450A   ; OUT ($7F),A
site 04519   ; OUT ($7F),A
site 04522   ; OUT ($7F),A
site 04532   ; OUT ($7F),A
site 04550   ; OUT ($7F),A
site 04560   ; OUT ($7F),A
site 04573   ; OUT ($7F),A
site 04583   ; OUT ($7F),A
site 04884   ; OUT ($7F),A
site 048C5   ; OUT ($7F),A
site 04B78   ; OUT ($7F),A
mapldk 0001A   # LD HL,$FFFC; LD (HL),$00
maphl 00020   # LD (HL),$00, HL = $FFFD
maphl 00023   # LD (HL),$01, HL = $FFFE
maphl 00026   # LD (HL),$02, HL = $FFFF
mapst 0003B   ; LD ($FFFF),A

asm 02974 5   ; LD D,(IY+$14); BIT 5,B: the sprite tile unpacker, in page 0
    rst $00
    db far_io, pg_unpk, ent_unpk
    ret
endasm
page 0 unpk
; unpk: in place of the sprite tile unpacker at $2974-$2AB4, called from $21A9 with
; interrupts off and the VDP address set. HL is the tile's data, B bit 5 the flip
; (the forms at $2A18), IY the sprite. Each 4-bit pixel goes through the colour table at
; (IY+$14):(IY+$13) and is shifted into the four planes D' E' H' L', which make a tile
; row of 4 bytes. A first byte of $2F is the plain form (32 bytes of two pixels each),
; any other the run-length form (bytes of colour and run length, up to 64 pixels, the
; byte that would pass 64 ends it). The flipped forms shift with RR in place of RL.
; The four loops are the game's own, with each row stored into rows in place of four
; OUT ($BE),A; then one jt_vwrite call writes the rows to VRAM at vdp_addr. Returns
; with every register and flag as the game's loops leave them (HL at the last byte read,
; the alternate registers holding the last row). The colour tables are in $2826-$28A5,
; inside the page window: the table page is copied once through jt_peek into tbl. Tile
; data inside the window is copied the same way into sbuf. Runtime internals used:
; vdp_addr.
unpk:   ld (sv_sp),sp
        ld sp,stk
        ld a,i                  ; P/V = the interrupt state
        di
        ld a,0
        jp po,.ie
        inc a
.ie:    ld (sv_ie),a
        ld (sv_ix),ix
        ld a,(iy+$14)           ; the colour table's page
        ld d,a
        cp $20
        jr c,.tok
        cp $40
        jr nc,.tok
        call ldtab              ; D = the copy's page
.tok:   ld (sv_hl),hl
        ld a,h
        cp $20
        jr c,.sok
        cp $40
        jr nc,.sok
        call ldsrc              ; HL = sbuf
.sok:   ld ix,rows
        bit 5,b
        jp nz,flip
        ld a,(hl)
        cp $2F
        jr nz,rle
        exx
        ld b,$04
        exx
        ld b,$20
p1:     inc hl
        ld a,(hl)
        rra
        rra
        rra
        rra
        and $0F
        add a,(iy+$13)
        ld e,a
        ld a,(de)
        exx
        rra
        rl d
        rra
        rl e
        rra
        rl h
        rra
        rl l
        exx
        ld a,(hl)
        and $0F
        add a,(iy+$13)
        ld e,a
        ld a,(de)
        exx
        rra
        rl d
        rra
        rl e
        rra
        rl h
        rra
        rl l
        djnz p2
        ld b,$04
        call row
p2:     exx
        djnz p1
        jp done
rle:    ld c,$BF
        exx
        ld b,$08
        exx
r1:     ld a,(hl)
        and $0F
        inc a
        ld b,a
        add a,c
        ld c,a
        jp p,done
        ld a,(hl)
        rra
        rra
        rra
        rra
        and $0F
        add a,(iy+$13)
        ld e,a
r2:     ld a,(de)
        exx
        rra
        rl d
        rra
        rl e
        rra
        rl h
        rra
        rl l
        djnz r3
        ld b,$08
        call row
r3:     exx
        djnz r2
        inc hl
        jr r1
flip:   ld a,(hl)
        cp $2F
        jr nz,frle
        exx
        ld b,$04
        exx
        ld b,$20
f1:     inc hl
        ld a,(hl)
        rra
        rra
        rra
        rra
        and $0F
        add a,(iy+$13)
        ld e,a
        ld a,(de)
        exx
        rra
        rr d
        rra
        rr e
        rra
        rr h
        rra
        rr l
        exx
        ld a,(hl)
        and $0F
        add a,(iy+$13)
        ld e,a
        ld a,(de)
        exx
        rra
        rr d
        rra
        rr e
        rra
        rr h
        rra
        rr l
        djnz f2
        ld b,$04
        call row
f2:     exx
        djnz f1
        jp done
frle:   ld c,$BF
        exx
        ld b,$08
        exx
g1:     ld a,(hl)
        and $0F
        inc a
        ld b,a
        add a,c
        ld c,a
        jp p,done
        ld a,(hl)
        rra
        rra
        rra
        rra
        and $0F
        add a,(iy+$13)
        ld e,a
g2:     ld a,(de)
        exx
        rra
        rr d
        rra
        rr e
        rra
        rr h
        rra
        rr l
        djnz g3
        ld b,$08
        call row
g3:     exx
        djnz g2
        inc hl
        jr g1
; row: the planes D E H L (the alternate set) into rows at IX, and A = L as the last
; OUT leaves it. Flags kept.
row:    ld (ix+0),d
        ld (ix+1),e
        ld (ix+2),h
        ld (ix+3),l
        inc ix
        inc ix
        inc ix
        inc ix
        ld a,l
        ret
; done: write the rows, put back D, HL (from a copy of the data), IX, the stack and
; the interrupt state, keeping A and F.
done:   push af
        push bc
        push de
        push iy
        ld (sv_end),hl
        push ix
        pop hl
        ld de,rows
        or a
        sbc hl,de               ; the bytes made, 32 for a whole tile
        ld a,l
        or a
        jr z,.none
        ld b,a
        ld c,1
        ld hl,rows
        ld de,(vdp_addr)
        ld ix,32
        ld iy,32
        ld a,1                  ; the source as mapped now: rows in the page
        call jt_vwrite
.none:  ld hl,(sv_end)          ; HL from sbuf back to the game's data
        ld de,sbuf
        ld a,h
        cp sbuf >> 8
        jr c,.hok
        cp (sbuf >> 8) + 1
        jr nc,.hok
        or a
        sbc hl,de
        ld de,(sv_hl)
        add hl,de
.hok:   pop iy
        pop de
        pop bc
        ld d,(iy+$14)
        ld ix,(sv_ix)
        ld a,(sv_ie)
        or a
        jr nz,.ei
        pop af
        ld sp,(sv_sp)
        ret
.ei:    pop af
        ld sp,(sv_sp)
        ei
        ret
; ldtab: copy the 256 bytes of the game's page D (inside $2000-$3FFF) into tbl, once
; for each page; returns D = the page of tbl. Keeps BC, E, HL.
ldtab:  ld a,(tb_hi)
        cp d
        jr z,.ok
        push hl
        push bc
        ld a,d
        ld (tb_hi),a
        ld h,d
        ld l,0
        ld bc,tbl
.cp:    call jt_peek
        ld (bc),a
        inc c
        inc l
        jr nz,.cp
        pop bc
        pop hl
.ok:    ld d,tbl >> 8
        ret
; ldsrc: copy the 66 bytes from HL (data inside $2000-$3FFF; a tile reads at most 65)
; into sbuf; returns HL = sbuf. Keeps BC, DE.
ldsrc:  push bc
        push de
        ld de,sbuf
        ld b,66
.cp:    call jt_peek
        ld (de),a
        inc hl
        inc de
        djnz .cp
        pop de
        pop bc
        ld hl,sbuf
        ret
sv_sp:  dw 0
sv_ix:  dw 0
sv_hl:  dw 0
sv_end: dw 0
sv_ie:  db 0
tb_hi:  db 0
rows:   ds 32
        ds 128
stk:
        align 256
tbl:    ds 256
sbuf:   ds 66
endpage

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Andre Agassi Tennis (Europe) (Action Replay).cht, "Player 1 Score Modifier": RAM $C3D9 is
# the player 1 point count (0 love, 1 15, 2 30, 3 40); 04 and above wins every game
poke "Your points ??"
ar 00C3-D9??
endpoke

# Andre Agassi Tennis (Europe, Brazil).cht, "Player 2 Never Scores": RAM $C3DA is the
# opponent point count, held at 0
poke "Opponent never scores"
ar 00C3-DA00
endpoke
