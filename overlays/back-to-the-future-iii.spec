# Back to the Future Part III (Europe), CRC32 2D48C1D3, 256K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output with reference I/O logs, then decided by hand.
# The logs come from copies of the cart with the PAL test passed (below): 600 s of random input,
# and 400 s each from copies that start a new game at stage 2 and at stage 3.
#
# Decisions:
# - $0008 is free ($FF filler), so it is the io vector. The game uses RST $20 and RST $38 only.
# - Extra entry points for the scan: the frame handler's state table at $1500 ($57F3, $5724,
#   $5729); the object handler tables at $8004 in the stage banks 9, 10 and 11, read through
#   JP (HL) at $1DC4; and routines that code calls but no scanned path reaches: $194A (from
#   banks 10 and 11), $5598 ($1E95, $1E9B, bank 10), $2529 ($2511), $6CD3 (banks 9, 10, 11),
#   9:8972 (JP at 9:9D05), A:8B40, A:925A and B:A093 (JP at B:95F9).
# - $200C is a PAL test: it waits for the frame flag, counts $0A96 passes of a 24 T-state loop
#   and stops for ever ($202C) when the flag came again, as on a 60 Hz machine. At 28 MHz the
#   count ends long before the next frame, so the Next takes the PAL path with no change.
# - hsplit: the play bands set H from line events ($5850, $589E) and the status bar sets H 0
#   ($58CC). Without the switch the right half of the status bar showed the play area's map
#   columns in every frame.
# - tilecache: the tile streamer (below) writes whole tiles from bank 4 with OTIR, so the runtime
#   copies them from the converted cart. In stage 1 play (frames 3400-5300 with scripted input)
#   it cut the frames with a band event more than 8 lines late from 22% to 12%.
# - The routines at $180C, $1975 and $19A5 in bank 0 and $9F24 in bank 15 are code that nothing
#   in the cart names (verdict unused in data/scan-verdicts.tsv); the I/O byte patterns at
#   $1207C (bank 4) and $1906C (bank 6) are graphics (verdict false).
name Back to the Future Part III
cart 2D48C1D3
hz 50		; No-Intro region Europe
hsplit
tilecache
vector 08 io
# Delay $1E77 (DEC HL : LD A,L : OR H : JR NZ, 26 T-states a pass, HL passes, 0 means 65,536): the
# intro screens, the title and the pauses between them are timed with it ($530B runs B units of
# 65,536 passes, about 24 PAL frames each). At 28 MHz it ran about 8 times too fast. Page entry
# delay waits the loop's time on a PAL Master System on the Next's raster line: HL x 29/256 Next
# lines with interrupts off, HL x 31/256 with them on (the frame handler cuts into the loop on a
# Master System, as measured for The Lion King's delay).
asm 01E77 6          ; DEC HL : LD A,L : OR H : JR NZ,$1E77 : RET
    rst $08
    db far_io, pg_delay, ent_delay
    ret
endasm
# Tile streamer $1EEC/$1F29 (called from bank 9's play loop, $8C7E and $8C5B, with interrupts off):
# it maps bank 4, points SP at a list there ($1F17, $1F54 LD SP,HL) and takes the source of each
# tile with POP HL before 32 OUTI. Each OUTI site's RST pushed its return address onto that SP,
# into the cart image of bank 4, over the list words just read, so from the second pass the list
# named wrong tiles and the play area's background showed garbled tiles. The caves at $1F0D and
# $1F4A, after the game maps bank 4 (mapper store $1F0A, $1F47), far-call page entries ts1 and
# ts2, which write the same bytes to the same VRAM addresses through the runtime and read the list
# through a pointer. They go on at $1FE5, where the game maps its bank back and returns.
# A heavy pass (a new animation phase: about 25 tiles and the fill rows) cost about 650,000 cycles
# with one jt_vwrite call per 32 bytes, more than a frame, and play ran 72 steps in 100 frames.
# The page writes only the tiles and fill rows that the VRAM copy does not already hold, and the
# tiles as OTIR blocks from cart ROM (tilecache); a heavy pass costs about 250,000 cycles.
asm 01F0D 7          ; LD B,(HL) : INC HL : LD A,(HL) : INC HL : LD C,$BE : (LD ($C057),SP)
    rst $08
    db far_io, pg_ts1, ent_ts1
    jp $1FE5
endasm
asm 01F4A 7          ; LD B,(HL) : INC HL : LD A,(HL) : INC HL : LD C,$BE : (LD ($C057),SP)
    rst $08
    db far_io, pg_ts2, ent_ts2
    jp $1FE5
endasm
# Line event waits $1D75 (bit 1 of $C037, set by the line event routine $5838 at SMS line 7) and
# $1D82 (bit 2, $5850, line 71), called only by the play loop in bank 9 ($8CA1, $8CAD) after its
# interrupts-off part (the tile streamers, sprite and sound updates). Each cleared its bit and then
# waited for the next event. On a Master System that part ends in the vertical blank, before line 7.
# On the Next a frame with heavy streamer work ends it later, with interrupts on in the page code so
# that the bands get their scroll on time; the event has then come, and the game waited a whole
# frame for the next one. The caves at $0040 and $004F (the $FF filler before $0066) wait until the
# bit is set, then clear it: an event that came before the wait counts, as the held event would on
# a Master System.
asm 01D75 3          ; RES 1,(IY+$37) (first 3 of its 4 bytes)
    jp $0040
endasm
asm 01D82 3          ; RES 2,(IY+$37) (first 3 of its 4 bytes)
    jp $004F
endasm
asm 00040 30         ; $FF filler
    ei
1:  bit 1,(iy+$37)
    jr nz,2F
    halt
    jr 1B
2:  res 1,(iy+$37)
    ret
    ei
3:  bit 2,(iy+$37)
    jr nz,4F
    halt
    jr 3B
4:  res 2,(iy+$37)
    ret
endasm
page 0 delay ts1 ts2
        OPT --zxnext
; delay: as the game's $1E77-$1E7C, in real time. Returns as the loop does: HL and A 0, Z set,
; carry clear; BC and DE kept. The interrupt state stays as it was: the game's interrupt code
; does not write $FFFD. Each line read runs with interrupts off, so a handler cannot change the
; NextReg select port between the select and the read. Uses no stack beyond the far call.
delay:  ld (sv_bc),bc
        ld (sv_de),de
        ld a,i                  ; P/V: interrupts on at entry
        ld a,29
        jp po,.k
        ld a,31
.k:     ld (dk),a
        ld a,0
        jp po,.di
        inc a
.di:    ld (dirq),a
        ld a,h                  ; lines = (H x k) + (L x k) / 256; HL 0 means 65,536
        or l
        jr nz,.nz
        ld a,(dk)
        ld h,a
        ld l,0
        jr .set
.nz:    ld a,(dk)
        ld d,h
        ld e,a
        mul d,e                 ; DE = H x k
        ld b,d
        ld c,e
        ld d,l
        ld e,a
        mul d,e                 ; DE = L x k
        ld l,d
        ld h,0
        add hl,bc
.set:   ld (dleft),hl
        di
        ld bc,$243B
        ld a,$05
        out (c),a
        inc b
        in a,(c)
        ld hl,311               ; lines in a 50 Hz frame
        bit 2,a
        jr z,.hz
        ld hl,264               ; 60 Hz
.hz:    ld (dlen),hl
        call dline
        ld (dprev),hl
.poll:  ld hl,(dleft)
        bit 7,h
        jr nz,.end
        ld a,h
        or l
        jr z,.end
        call dline              ; HL = this line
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
        ld (dleft),hl
        jr .poll
.end:   ld bc,(sv_bc)
        ld de,(sv_de)
        ld hl,0
        xor a                   ; A 0, Z set, carry clear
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
dk:     db 0
dirq:   db 0
dlen:   dw 0
dprev:  dw 0
dleft:  dw 0
sv_bc:  dw 0
sv_de:  dw 0
; ts1, ts2: as the game's $1F0D-$1FE4 from $1EEC (ts1) and $1F29 (ts2). In: HL = the list in
; bank 4 (mapped in slot 2): a count byte and an address byte, then for each column the tile
; sources (words) and the next column's count and address bytes. Each column sets the VRAM
; address H:L + C + the address byte, with H:L stepping by DE a column; it writes fill rows
; ($00,$FF,$FF,$FF) D times, the count's tiles (32 bytes from each source), and fill rows E times.
; ts1: 5 columns from $0EE0, step $60, C = $20, no fill; ts2: 9 columns from $00E0, step $A0,
; C = ($C0EB), D = ($C0EA), E = ($C0E9). Then one more column with count and address from the
; list, C = $20, no fill, at $1100 (ts1) or where the steps left H:L (ts2). Interrupts are off
; (both callers DI); the page turns them on, so that the line events come on time, and off again
; around each part that must not be cut: an address and its OTIR (the line event routine at
; $5850 sets a CRAM address), and each compare with the VRAM copy. Uses the game's stack (8 bytes
; at most); keeps IX and IY, as the game's code does.
ts1:    ld a,1
        jr ts
ts2:    xor a
ts:     ld (ts_ix),ix
        ld (ts_iy),iy
        ei                      ; the game's line events and the runtime's frame work on time
        ld (ts_p1),a
        ld b,(hl)
        inc hl
        ld c,(hl)
        inc hl
        ld (ts_lp),hl
        ld a,b
        ld (ts_cnt),a
        ld a,c
        ld (ts_a),a
        xor a
        ld (ts_x),a
        ld a,(ts_p1)
        or a
        jr z,.p2
        xor a
        ld (ts_d),a
        ld (ts_e),a
        ld a,$20
        ld (ts_c),a
        ld a,5
        ld (ts_b),a
        ld hl,$60
        ld (ts_de),hl
        ld hl,$0EE0
        ld (ts_hl),hl
        jp ts_col
.p2:    ld a,($C0EA)
        ld (ts_d),a
        ld a,($C0E9)
        ld (ts_e),a
        ld a,($C0EB)
        ld (ts_c),a
        ld a,9
        ld (ts_b),a
        ld hl,$A0
        ld (ts_de),hl
        ld hl,$E0
        ld (ts_hl),hl
ts_col: ld a,(ts_c)             ; address: L + C + the address byte, H + carry
        ld b,a
        ld a,(ts_a)
        add a,b
        ld hl,(ts_hl)
        add a,l
        ld e,a
        ld a,h
        adc a,0
        ld d,a
        ld (ts_va),de
        ld de,(ts_de)
        add hl,de
        ld (ts_hl),hl
        ld a,(ts_d)
        or a
        call nz,ts_fillc
        ld a,(ts_cnt)
        or a
        jp z,.e
        ld (ts_n),a
; The column's tiles. A tile whose VRAM copy already holds its 32 bytes is not written: the write
; would change nothing but mark the tile for conversion. The others go out in runs of tiles whose
; sources follow each other in the list by 32 bytes (8 at most, 256 bytes), each with a control
; write of its address and one OTIR, a block write from cart ROM: with tilecache the runtime copies
; those tiles from the converted cart and does not convert them.
.t:     ld hl,(ts_lp)
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld (ts_lp),hl
        ld (ts_src),de          ; the tile's source, in bank 4 ($84C4-$9864)
        ld hl,(ts_va)
        call ts_same
        jr nz,.r
        ld hl,(ts_va)           ; unchanged: the next tile
        ld de,32
        add hl,de
        ld (ts_va),hl
        ld hl,ts_n
        dec (hl)
        jp nz,.t
        jp .e
.r:     ld c,1                  ; tiles in the run
.m:     ld a,(ts_n)
        cp c
        jr z,.w                 ; the column's last tile
        ld a,c
        cp 8
        jr z,.w
        ld hl,(ts_lp)
        ld e,(hl)
        inc hl
        ld d,(hl)               ; DE = the next tile's source
        ld a,c
        add a,a
        add a,a
        add a,a
        add a,a
        add a,a
        ld hl,(ts_src)
        add hl,a                ; the source that would follow
        or a
        sbc hl,de
        jr nz,.w
        push bc
        ld hl,(ts_va)
        ld a,c
        add a,a
        add a,a
        add a,a
        add a,a
        add a,a
        add hl,a                ; its VRAM address
        call ts_same
        pop bc
        jr z,.w                 ; unchanged: it ends the run
        ld hl,(ts_lp)
        inc hl
        inc hl
        ld (ts_lp),hl
        inc c
        jr .m
.w:     ld a,(ts_n)
        sub c
        ld (ts_n),a
        ld a,i                  ; P/V = IFF2
        di                      ; no line event between the address and the OTIR: its
        push af                 ; routine writes the VDP address (CRAM at $5850)
        ld hl,(ts_va)
        call ts_addr
        ld a,c
        add a,a
        add a,a
        add a,a
        add a,a
        add a,a                 ; bytes: tiles x 32 (8 tiles: 0, which is 256)
        ld e,a
        ld d,0
        or a
        jr nz,.k
        inc d
.k:     add hl,de
        ld (ts_va),hl
        ld b,a
        ld c,$BE
        ld hl,(ts_src)
        rst $08
        db $B3                  ; OTIR
        pop af
        jp po,.n
        ei
.n:     ld a,(ts_n)
        or a
        jp nz,.t
.e:     ld a,(ts_e)
        or a
        call nz,ts_fillc
        ld hl,(ts_lp)           ; the next column's count and address byte
        ld a,(hl)
        ld (ts_cnt),a
        inc hl
        ld a,(hl)
        ld (ts_a),a
        inc hl
        ld (ts_lp),hl
        ld hl,ts_b
        dec (hl)
        jp nz,ts_col
        ld a,(ts_x)
        or a
        jr nz,.end
        inc a
        ld (ts_x),a
        ld (ts_b),a
        xor a
        ld (ts_d),a
        ld (ts_e),a
        ld a,$20
        ld (ts_c),a
        ld a,(ts_p1)
        or a
        jp z,ts_col
        ld hl,$1100
        ld (ts_hl),hl
        jp ts_col
.end:   di
        ld hl,(ts_va)           ; the VDP address after the last column, as the game's writes leave it
        call ts_addr
        ld ix,(ts_ix)
        ld iy,(ts_iy)
        ret
; HL = a VRAM address: two control writes through the runtime set it (write code). Keeps BC, DE, HL.
ts_addr:
        ld a,l
        rst $08
        db $05                  ; OUT ($BF),A
        ld a,h
        and $3F
        or $40
        rst $08
        db $05                  ; OUT ($BF),A
        ret
; HL = a VRAM address, DE = a tile's source in slot 2: Z when the VRAM copy (pages 28-29,
; SHADOW_PAGE in the runtime, mapped in slot 0 for the compare) holds the tile's 32 bytes there.
; NZ when not, or when the 32 bytes cross an 8K page of VRAM. The compare runs with interrupts
; off (slot 0 holds the VRAM copy); then the interrupt state is as it was.
; Keeps BC; DE and HL change.
ts_same:
        ld a,h
        and $3F
        ld h,a
        ld a,l
        and $E0
        cp $E0
        jr nz,.in
        ld a,h
        and $1F
        cp $1F
        jr nz,.in
        ld a,l
        and $1F
        ret nz                  ; NZ: across an 8K page
.in:    ld a,i                  ; P/V = IFF2
        di
        push af
        ld a,h
        rlca
        rlca
        rlca
        and 1
        add a,28
        db $ED,$92,$50          ; nextreg $50,a: the VRAM copy's page in slot 0
        ld a,h
        and $1F
        ld h,a
        push bc
        ld b,32
.c:     ld a,(de)
        cp (hl)
        jr nz,.x
        inc de
        inc hl
        djnz .c
.x:     pop bc
        ld a,(cur_mmu+0)        ; the game's page back in slot 0 (flags kept)
        db $ED,$92,$50          ; nextreg $50,a
        jr z,.z
        pop af                  ; differs: NZ
        jp po,.nz
        ei
.nz:    or 1
        ret
.z:     pop af                  ; the same: Z
        jp po,.zz
        ei
.zz:    cp a
        ret
; A = fill rows ($00,$FF,$FF,$FF each) at ts_va. Rows that the VRAM copy already holds there are
; not written; the others go out with one jt_vwrite call. ts_va steps past them. The compare runs
; with interrupts off.
ts_fillc:
        ld c,a
        ld hl,(ts_va)
        ld a,h
        and $3F
        ld h,a
        ld a,c
        add a,a
        add a,a                 ; bytes: rows x 4 (rows up to 63)
        ld b,a
        dec a
        add a,l
        ld e,a
        ld a,h
        adc a,0
        xor h
        and $E0
        jr nz,.w                ; across an 8K page of VRAM: write
        ld a,i                  ; P/V = IFF2
        di
        push af
        ld a,h
        rlca
        rlca
        rlca
        and 1
        add a,28
        db $ED,$92,$50          ; nextreg $50,a: the VRAM copy's page in slot 0
        ld a,h
        and $1F
        ld h,a
        ld d,b
.c:     ld a,(hl)
        or a
        jr nz,.x
        inc hl
        ld a,(hl)
        inc a
        jr nz,.x
        inc hl
        ld a,(hl)
        inc a
        jr nz,.x
        inc hl
        ld a,(hl)
        inc a
        jr nz,.x
        inc hl
        dec d
        dec d
        dec d
        dec d
        jr nz,.c
.x:     ld a,(cur_mmu+0)        ; the game's page back in slot 0
        db $ED,$92,$50          ; nextreg $50,a
        pop af
        jp po,.k
        ei
.k:     ld a,d
        or a
        jr nz,.w
        ld hl,(ts_va)           ; the VRAM copy holds them: no write
        ld a,b
        add hl,a
        ld (ts_va),hl
        ret
.w:     push bc                 ; B = bytes
        ld hl,ts_buf
        ld de,ts_buf+1
        ld (hl),0
        ld b,c
.f:     ld (hl),0
        inc hl
        ld (hl),$FF
        inc hl
        ld (hl),$FF
        inc hl
        ld (hl),$FF
        inc hl
        djnz .f
        pop bc
        ld c,b                  ; runs: one byte each
        ld b,1
        ld ix,1
        ld iy,1
        ld de,(ts_va)
        ld hl,(ts_va)
        ld a,c
        add hl,a
        ld (ts_va),hl
        ld hl,ts_buf
        ld a,1                  ; the source in this page
        call jt_vwrite
        ret
ts_p1:  db 0
ts_x:   db 0
ts_cnt: db 0
ts_a:   db 0
ts_b:   db 0
ts_c:   db 0
ts_d:   db 0
ts_e:   db 0
ts_de:  dw 0
ts_hl:  dw 0
ts_va:  dw 0
ts_lp:  dw 0
ts_ix:  dw 0
ts_iy:  dw 0
ts_n:   db 0
ts_src: dw 0
ts_buf: ds 252
endpage
# Stage 3 line events. The frame handler ($5729) sets register 10 = 8 and the table pointer
# $C0C3 = $1467; the line event routines $5775 (CRAM entry 0) and $57BA (entry 13) each take a
# table pair (register 10, colour), write register 10 and then the colour, and $80 switches to
# the other routine. On the Master System the events come at SMS lines 8, 17, 20, 23, 26, 31,
# 60, 85, 110, 135, 148, 151, 160, 169, 174, 179, each colour at its event line or the next.
# On the Next an event's routine, through the runtime's traps, took about 5 lines, so the
# events 3 lines apart at the top came late, each event after them 3 lines late, and each
# colour about 3 lines after its event: the bands started 3 to 7 lines low. The caves far-call
# page entries s3a and s3b, which do the pair through the runtime's own routines (the colour
# first), and take the next event of a close run in the same call (see the page). The caves go
# on at the game's $80 switch ($5796, $57DC) or its routine end ($5792, $57D8).
asm 05775 6          ; LD HL,($C0C3) : LD A,(HL) : CP $80
    rst $08
    db far_io, pg_s3a, ent_s3a
    jr nc,$5792
endasm
asm 05742 4          ; INC HL : LD ($C0C3),HL
    rst $08
    db far_io, pg_s3f, ent_s3f
endasm
asm 057BA 6          ; LD HL,($C0C3) : LD A,(HL) : CP $80
    rst $08
    db far_io, pg_s3b, ent_s3b
    jr nc,$57D8
endasm
page 1 s3a s3b s3f
        OPT --zxnext
; s3a, s3b: the stage 3 line event routines $5775 and $57BA up to their end, called from the
; caves with interrupts off (line interrupt handler). A table pair at ($C0C3): the colour goes
; to CRAM entry 0 (s3a, the pointer stepped with INC HL as $5775 does) or 13 (s3b, INC L as
; $57BA does) through the runtime's cram_write, as a data port write in CRAM mode does; then
; register 10 is stored and the VDP state left as the game's writes leave it (control latch
; clear, code 3, address the entry + 1, read buffer the colour). With an event scheduled in the
; picture, a register 10 write does nothing more (ev_recheck2 in fw2.asm).
; Event timing. From the Next line interrupt to this entry the runtime and the game's $0038
; take about 2.5 lines, and the events at SMS lines 17, 20, 23 and 26 are 3 lines apart. The
; entries keep the line events on the reference's lines in two ways:
; - Early: for a next event (ev_next, its line; the runtime sets it before the game's routine)
;   more than S_TH lines ahead, the Next line interrupt is set S_E lines before it (NextReg $23,
;   ev_next unchanged, so the runtime takes it as the event at that line), and the entry it
;   calls waits on the Next's line register until the beam is below the event's line (s3_due).
; - A close run: for a next event at most S_TH lines ahead, the entry sets the event after it
;   as the runtime would at that event (its line + register 10 + 1, through ev_program), so the
;   line interrupt for it never comes, waits until the beam is below its line and takes it in
;   the same call.
; The $80 switch goes through the game's own path ($5796, $57DC), after the wait for its line;
; the event after the switch is set early as above (the switch's register 10 write finds an
; event scheduled and does not move it).
; Returns carry clear when it did the pairs: the cave goes on at the routine's end. Returns
; carry set with HL = ($C0C3), A = (HL) and Z when A = $80 (the switch), or NZ when no event is
; scheduled (register 10 then needs ev_recheck2: the game's own path through the traps).
; Keeps BC, DE, IX, IY; runs on a stack of its own. Runtime internals (build/rt/runtime.map):
; vdp_latch $E035, vdp_code $E036, vdp_addr $E037, vdp_rbuf $E039, vdp_regs $E03B, ev_next
; $E097, cram_write $F52C, ev_program $EF7D, NextReg $23 as ev_program writes it (line + 1),
; pal43 $E09F, pal_hi_table $E300, pal_lo_table $E340 (the Next palette write as cram_set).
S_LATCH equ $E035
S_CODE  equ $E036
S_ADDR  equ $E037
S_RBUF  equ $E039
S_R10   equ $E03B+10
S_EVN   equ $E097
S_CRAMW equ $F52C
S_EVPRG equ $EF7D
S_P43   equ $E09F           ; pal43
S_PHI   equ $E300           ; pal_hi_table
S_PLO   equ $E340           ; pal_lo_table
S_TH    equ 4               ; a next event this many lines ahead or fewer is taken in the call
S_E     equ 3               ; lines before its event that an early line interrupt comes
s3a:    ld (s3_sp),sp
        ld sp,s3_stk
        push bc
        push de
        push ix
        push iy
        ld de,$0100         ; D = 1: INC HL steps, E = CRAM entry 0
        jr s3_go
s3b:    ld (s3_sp),sp
        ld sp,s3_stk
        push bc
        push de
        push ix
        push iy
        ld de,$000D         ; D = 0: INC L steps, E = CRAM entry 13
s3_go:  ld a,(s3_due)       ; an early interrupt: wait for the event's line
        ld c,a
        ld a,255
        ld (s3_due),a
        ld a,c
        cp 192
        jr nc,s3_go2
        call s3_line
        cp c
        jr z,s3_gow
        jr nc,s3_go2        ; past it
        add a,S_E+2
        cp c
        jr c,s3_go2         ; far before it: not the event that was set early
s3_gow: call s3_wpal
s3_go2: ld hl,($C0C3)
        ld a,(hl)
        cp $80
        jr z,s3_sw
        ld a,(S_EVN)
        cp 192
        jr nc,s3_game0
        ld a,(hl)
s3_ev:  ld b,a              ; B = register 10
        call s3_inc
        ld c,(hl)           ; C = colour
        call s3_inc
        ld ($C0C3),hl
        push hl
        push de
        push bc
        ld l,e
        call S_CRAMW        ; L = CRAM entry, C = colour
        pop bc
        pop de
        ld a,b
        ld (S_R10),a
        xor a
        ld (S_LATCH),a
        ld a,3
        ld (S_CODE),a
        ld l,e
        inc l
        ld h,0
        ld (S_ADDR),hl
        ld a,c
        ld (S_RBUF),a
        pop hl
        ld a,(S_EVN)
        cp 192
        jr nc,s3_done
        ld c,a              ; C = the next event's line
        call s3_line
        cp c
        jr nc,s3_done       ; at its line: the runtime takes it
        ld b,a              ; B = the line now
        add a,S_TH
        cp c
        jr c,s3_early       ; far enough ahead: early interrupt
        ld a,(S_R10)        ; a close run: the event after it, as fw_line_irq sets it there
        add a,c
        jr c,s3_fr
        inc a
        jr z,s3_fr
        cp 192
        jr c,s3_prg
s3_fr:  ld a,192
s3_prg: call S_EVPRG
        call s3_wpal
        ld hl,($C0C3)
        ld a,(hl)
        cp $80
        jr nz,s3_ev
s3_sw:  call s3_arm         ; the switch: the event after it early, then the game's path
        ld a,$80
        cp a
        jr s3_game
s3_early:
        call s3_arm
s3_done:
        or a                ; carry clear: done
        jr s3_out
s3_game0:
        ld a,(hl)
        cp $80
s3_game:
        scf                 ; carry set, Z as CP $80
s3_out: pop iy
        pop ix
        pop de
        pop bc
        ld sp,(s3_sp)
        ret
; s3f: the frame handler $5729 at $5742 (INC HL : LD ($C0C3),HL), after its register 10 write
; has set the frame's first event (ev_recheck2, in the vertical blank): that event early.
; Interrupts off; changes A and F, as $5746 (XOR A) does.
s3f:    inc hl
        ld ($C0C3),hl
        ld (s3_sp),sp
        ld sp,s3_stk
        push bc
        call s3_line
        cp 192
        jr c,.no            ; not in the vertical blank
        ld a,(S_EVN)
        cp 192
        jr nc,.no
        cp S_E
        jr c,.no
        ld c,a
        ld (s3_due),a
        sub S_E-1
        db $ED,$92,$23      ; NEXTREG $23,A
.no:    pop bc
        ld sp,(s3_sp)
        ret
; The next event (ev_next) S_E lines early when it is more than S_TH lines ahead of the beam
; and in the picture. Keeps BC, DE, HL.
s3_arm: ld a,(S_EVN)
        cp 192
        ret nc
        push bc
        ld c,a
        call s3_line
        add a,S_TH
        jr c,.no
        cp c
        jr nc,.no
        ld a,c
        ld (s3_due),a
        sub S_E-1
        db $ED,$92,$23      ; NEXTREG $23,A
.no:    pop bc
        ret
; s3_wpal: wait until the beam is below line C, then write the colour of the pair at ($C0C3)
; into the first tilemap palette's entry E at once, as cram_set writes it (cram_write writes it
; again after, with the runtime's CRAM copy and the fallback colour). The palette entry and the
; two bytes are made ready before the wait: the colour then shows from the start of the line
; after the event's line, as on the Master System. A switch pair only waits.
; Changes A, BC, HL; keeps DE.
s3_wpal:
        ld a,c
        ld (s3_ln),a
        ld hl,($C0C3)
        ld a,(hl)
        cp $80
        jr z,s3_wait
        call s3_inc
        ld a,(hl)
        and $3F
        ld l,a
        ld h,S_PHI>>8
        ld b,(hl)           ; B = NextReg $44 first byte
        add a,S_PLO&255
        ld l,a
        ld c,(hl)           ; C = second byte
        ld a,(S_P43)
        or %00110000        ; write the first tilemap palette
        nextreg $43,a
        ld a,e
        nextreg $40,a
        ld a,(s3_ln)
        ld l,a
.w:     call s3_line
        cp l
        jr c,.w
        jr z,.w
        ld a,b
        nextreg $44,a
        ld a,c
        nextreg $44,a
        ret
; Wait until the beam is below line C.
s3_wait:
        call s3_line
        cp c
        jr c,s3_wait
        jr z,s3_wait
        ret
s3_inc: bit 0,d
        jr z,.l
        inc hl
        ret
.l:     inc l
        ret
; A = the Next's line (0-255; 255 for lines 256 and above). Interrupts are off.
s3_line:
        push bc
        ld bc,$243B
        ld a,$1E
        out (c),a
        inc b
        in a,(c)
        rrca
        jr c,.big
        dec b
        ld a,$1F
        out (c),a
        inc b
        in a,(c)
        pop bc
        ret
.big:   ld a,255
        pop bc
        ret
s3_ln:  db 0
s3_due: db 255              ; the line of an event set early, 255: none
s3_sp:  dw 0
        ds 64
s3_stk:
endpage
# Stage 3 map column draw $8998 in bank 11 (called from $9A2E in the stage 3 main loop, and 32 times
# from $99FE for a whole screen). It turns interrupts off, and they stay off until the EI at $8F54.
# It writes one name table column, rows 4 to 18: for each of the 8 strip entries at $C903 (3
# bytes: start, record list) it walks the 8-byte records (width, -, data, -, handler) until the
# widths reach the column, and jumps to the record's handler through JP (HL) at $89FC with A = the
# rest of the width. The handlers are $9ACD (data + (A AND 3) x 4), $9ACF (data + A x 4, 8-bit),
# $9AD6 (data) and $9AFC (data $B922); each then writes 2 cells down the column at $9AD6 with
# OUT ($BE) traps and a control write of each row's address through $1827, the last strip 1 cell.
# Through the traps a column took about 35 Next lines, so in about 3% of stage 3 frames the
# interrupts-off part ended in the picture and the first line event came 6 to 19 lines late. The
# cave far-calls page entry col, which reads the same records and writes the 15 cells with one
# jt_vwrite call, and leaves $C946, $C948, the registers and the VDP state as the game's code does.
asm 2C998 5          ; DI : LD HL,$C903 : (first byte of LD ($C946),HL)
    rst $08
    db far_io, pg_col, ent_col
    ret
endasm
page 2 col
        OPT --zxnext
; col: $8998 with A = the column. Interrupts stay off, as the game's code leaves them. Reads the
; game's memory through rd (jt_peek for $2000-$3FFF). Returns as $8998 returns from its last
; handler, with the register sets swapped: main BC = 0 and the entry's alternate C, DE = $0040,
; HL = the address of row 18, A = the last byte written, Z set; alternate HL = the last handler,
; DE = its data + 2, B = the rest of its width, C = the width limit; IX = $89FD.
col:    di
        ld (c_sp),sp
        ld sp,c_stk
        ld (c_iy),iy
        ld ($C948),a
        ld e,a
        or a
        jr nz,.lim
        ld a,$1D
.lim:   ld (c_thr),a
        ld a,($C0B2)            ; the column's name table address, as $89AA-$89BF
        cpl
        and $F8
        rrca
        rrca
        rrca
        add a,e
        and $1F
        add a,a
        ld l,a
        ld h,$39
        ld (c_addr),hl
        ld de,$0380
        add hl,de
        ld (c_end),hl
        ld hl,$C903
        ld (c_ptr),hl
        ld hl,c_buf
        ld (c_out),hl
        ld b,8
.pass:  push bc
        ld a,(c_thr)
        ld c,a
        ld hl,(c_ptr)           ; strip entry: start, record list
        ld b,(hl)
        inc hl
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld (c_ptr),hl
        ex de,hl
        call rd                 ; $89DF-$89EB: add widths until they reach the limit
        add a,b
        ld de,8
        jr z,.lp
        cp c
        jr nc,.got
.lp:    add hl,de
        ld b,a
        call rd
        add a,b
        cp c
        jr c,.lp
.got:   sub c
        ld (c_off),a
        inc hl
        inc hl
        call rd
        ld e,a
        inc hl
        call rd
        ld d,a
        inc hl
        inc hl
        inc hl
        call rd
        ld c,a
        inc hl
        call rd
        ld b,a
        ld (c_h),bc
        ld a,b                  ; handler types
        cp $9A
        jr nz,.bad
        ld a,c
        cp $D6
        jr z,.cell
        cp $FC
        jr z,.blank
        cp $CF
        ld a,(c_off)
        jr z,.x4
        ld b,a
        ld a,c
        cp $CD
        jr nz,.bad
        ld a,b
        and $03
.x4:    add a,a
        add a,a
        add a,e
        ld e,a
        jr nc,.cell
        inc d
        jr .cell
.bad:   ld hl,c_bads            ; not a handler of the table: counted, written as $9AD6
        inc (hl)
        jr .cell
.blank: ld de,$B922
.cell:  pop bc
        push bc
        ld hl,(c_out)
        ex de,hl
        call rd
        ld (de),a
        inc de
        inc hl
        call rd
        ld (de),a
        inc de
        inc hl
        ld (c_last),a
        ld (c_de),hl
        dec b
        jr z,.done
        call rd
        ld (de),a
        inc de
        inc hl
        call rd
        ld (de),a
        inc de
        ld (c_out),de
        pop bc
        dec b                   ; never 0: the last strip ends at .done
        jp .pass
.done:  pop bc
        ld hl,(c_ptr)
        ld ($C946),hl
        ld hl,c_buf             ; the 15 cells, 2 bytes each, $40 apart in VRAM
        ld de,(c_addr)
        ld bc,$020F
        ld ix,2
        ld iy,$40
        ld a,1
        call jt_vwrite
        ld hl,(c_h)             ; the alternate set as $8998 leaves it
        ld de,(c_de)
        ld a,(c_off)
        ld b,a
        ld a,(c_thr)
        ld c,a
        exx
        ld de,$0040
        ld hl,(c_end)
        ld ix,$89FD
        ld iy,(c_iy)
        ld a,(c_last)
        ld b,1
        dec b
        ld sp,(c_sp)
        ret
; rd: A = the byte the game sees at HL.
rd:     ld a,h
        and $E0
        cp $20
        jr z,.pk
        ld a,(hl)
        ret
.pk:    jp jt_peek
c_sp:   dw 0
c_iy:   dw 0
c_thr:  db 0
c_off:  db 0
c_last: db 0
c_bads: db 0
c_addr: dw 0
c_end:  dw 0
c_ptr:  dw 0
c_out:  dw 0
c_h:    dw 0
c_de:   dw 0
c_buf:  ds 30
        ds 32
c_stk:
endpage

# Stage 3: the line event switch at SMS line 179 writes register 10 = $70 (table byte $1485).
# On the Master System that write does nothing in the frame: the line counter is already
# loaded for a line below the picture. On the Next no event is then scheduled, so the runtime
# set one at the next line (ev_recheck2, as for a frame handler that sets register 10 late), and
# the routine took two more pairs (SMS lines 185 and 192), which wrote CRAM entry 13 = $1D and
# $3F; the sky under the status bar showed that colour from line 32 of the next frame to the
# first write of entry 13 at line 61. $FF, 192 or more, schedules nothing; both machines write
# register 10 = 8 in the frame handler before the next picture.
poke 01485 70 FF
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
site 01828   ; OUT ($BF),A
site 0182E   ; OUT ($BF),A
site 01832   ; OUT ($BF),A
site 01838   ; OUT ($BF),A
site 01894   ; OUT ($BF),A
site 01899   ; OUT ($BF),A
site 0189D   ; OUT ($BF),A
site 018A2   ; OUT ($BF),A
site 018A6   ; OUT ($BF),A
site 018AB   ; OUT ($BF),A
site 018AF   ; OUT ($BF),A
site 018B4   ; OUT ($BF),A
site 018B8   ; OUT ($BF),A
site 018BD   ; OUT ($BF),A
site 018C1   ; OUT ($BF),A
site 018C6   ; OUT ($BF),A
site 018CA   ; OUT ($BF),A
site 018CF   ; OUT ($BF),A
site 018D3   ; OUT ($BF),A
site 018D8   ; OUT ($BF),A
site 018DC   ; OUT ($BF),A
site 018E1   ; OUT ($BF),A
site 018E5   ; OUT ($BF),A
site 018EA   ; OUT ($BF),A
site 018EE   ; OUT ($BF),A
site 018F3   ; OUT ($BF),A
site 018F7   ; OUT ($BF),A
site 018FB   ; OUT ($BF),A
site 01905   ; OUT ($BE),A
otir 01969   ; OUTI
site 01B6A   ; OUT ($BF),A
site 01B6E   ; OUT ($BF),A
otir 01B7C   ; OUTI
site 01B83   ; OUT ($BF),A
site 01B87   ; OUT ($BF),A
otir 01B90   ; OUTI
site 01C03   ; OUT ($BF),A
site 01C09   ; OUT ($BF),A
site 01C14   ; IN A,($BE)
site 01C18   ; IN A,($BE)
site 01C1D   ; OUT ($BF),A
site 01C23   ; OUT ($BF),A
site 01C27   ; OUT ($BE),A
site 01C2C   ; OUT ($BE),A
site 01C4A   ; OUT ($BF),A
site 01C50   ; OUT ($BF),A
site 01C54   ; OUT (C),E
site 01C57   ; OUT (C),D
site 01C69   ; OUTI
site 01C6B   ; OUTI
site 01C7F   ; OUTI
site 01C81   ; OUTI
site 01C89   ; OUT ($BF),A
site 01C8C   ; OUT ($BF),A
site 01C92   ; OUTI
site 01C94   ; OUTI
site 01CE1   ; OUT ($BF),A
site 01CE6   ; OUT ($BF),A
site 01CEA   ; OUT ($BF),A
site 01CEF   ; OUT ($BF),A
site 01CF3   ; OUT ($BF),A
site 01CF8   ; OUT ($BF),A
site 01CFC   ; OUT ($BF),A
site 01D01   ; OUT ($BF),A
site 01D05   ; OUT ($BF),A
site 01D0A   ; OUT ($BF),A
site 01D0E   ; OUT ($BF),A
site 01D13   ; OUT ($BF),A
site 01EC3   ; OUT ($BF),A
site 01EC7   ; OUT ($BF),A
site 01EDA   ; OUT ($BE),A
site 01EE0   ; OUT ($BE),A
site 01F6A   ; OUT ($BF),A
site 01F70   ; OUT ($BF),A
site 01F7C   ; OUTI
site 01F7E   ; OUTI
site 01F80   ; OUTI
site 01F82   ; OUTI
site 01F84   ; OUTI
site 01F86   ; OUTI
site 01F88   ; OUTI
site 01F8A   ; OUTI
site 01F8C   ; OUTI
site 01F8E   ; OUTI
site 01F90   ; OUTI
site 01F92   ; OUTI
site 01F94   ; OUTI
site 01F96   ; OUTI
site 01F98   ; OUTI
site 01F9A   ; OUTI
site 01F9C   ; OUTI
site 01F9E   ; OUTI
site 01FA0   ; OUTI
site 01FA2   ; OUTI
site 01FA4   ; OUTI
site 01FA6   ; OUTI
site 01FA8   ; OUTI
site 01FAA   ; OUTI
site 01FAC   ; OUTI
site 01FAE   ; OUTI
site 01FB0   ; OUTI
site 01FB2   ; OUTI
site 01FB4   ; OUTI
site 01FB6   ; OUTI
site 01FB8   ; OUTI
site 01FBA   ; OUTI
site 01FED   ; OUT (C),H
site 01FEF   ; OUT (C),L
site 01FF1   ; OUT (C),L
site 01FF3   ; OUT (C),L
site 01FFE   ; OUT (C),H
site 02000   ; OUT (C),L
site 02002   ; OUT (C),L
site 02004   ; OUT (C),L
site 02010   ; IN A,($BF)
site 02012   ; IN A,($BF)
site 0201E   ; IN A,($BF)
site 02031   ; OUT ($7F),A
site 02035   ; OUT ($7F),A
site 02039   ; OUT ($7F),A
site 0203D   ; OUT ($7F),A
site 0206B   ; OUT ($BF),A
site 02070   ; OUT ($BF),A
site 02074   ; OUT ($BF),A
site 02079   ; OUT ($BF),A
site 02083   ; OUT ($BF),A
site 02088   ; OUT ($BF),A
otir 020AC   ; OUTI
site 020D2   ; OUT ($BF),A
site 020D6   ; OUT ($BF),A
otir 020DD   ; OUTI
site 020E6   ; OUT ($BF),A
site 020EA   ; OUT ($BF),A
otir 020F5   ; OUTI
otir 02102   ; OUTI
otir 0210F   ; OUTI
site 02117   ; OUT ($BE),A
site 021FB   ; OUT ($BF),A
site 021FF   ; OUT ($BF),A
otir 02208   ; OUTI
site 022B6   ; OUT ($BF),A
site 022BA   ; OUT ($BF),A
otir 022C3   ; OUTI
site 0230F   ; OUT ($BE),A
site 02334   ; OUT ($BE),A
site 0233A   ; OUT ($BE),A
site 02432   ; OUT ($BE),A
site 02436   ; OUT ($BE),A
site 02485   ; OUT ($BF),A
site 0248A   ; OUT ($BF),A
site 024A5   ; OUT ($BE),A
site 0252C   ; OUT ($BF),A
site 02531   ; OUT ($BF),A
site 02543   ; OUT ($BE),A
site 0255B   ; OUT ($BF),A
site 0255F   ; OUT ($BF),A
site 02563   ; OUT ($BF),A
site 02568   ; OUT ($BF),A
site 0256C   ; OUT ($BF),A
site 02571   ; OUT ($BF),A
site 0257A   ; OUT ($BF),A
site 0257E   ; OUT ($BF),A
site 04E73   ; OUT ($BF),A
site 04E77   ; OUT ($BF),A
otir 04E7D   ; OUTI
site 04EA2   ; OUT ($BE),A
site 04EC3   ; OUTI
site 04EDB   ; OUT ($BE),A
site 04EE0   ; OUT ($BE),A
site 04EE4   ; OUT ($BE),A
site 04EE8   ; OUT ($BE),A
site 04EF5   ; OUT ($BE),A
site 04EF9   ; OUT ($BE),A
site 04EFD   ; OUT ($BE),A
site 04F01   ; OUT ($BE),A
site 052A5   ; IN A,($BE)
site 052AB   ; IN A,($BE)
site 052D2   ; OUT ($BE),A
site 052D7   ; OUT ($BE),A
site 052E4   ; OUT ($BE),A
site 052E9   ; OUT ($BE),A
site 05301   ; OUT ($BF),A
site 05306   ; OUT ($BF),A
site 05320   ; OUT ($BE),A
site 05365   ; OUT ($BF),A
site 0536B   ; OUT ($BF),A
site 05371   ; OUTI
site 05373   ; OUTI
site 05375   ; OUTI
site 05377   ; OUTI
site 05379   ; OUTI
site 0537B   ; OUTI
site 0537D   ; OUTI
site 0537F   ; OUTI
site 05381   ; OUTI
site 05383   ; OUTI
site 05385   ; OUTI
site 05387   ; OUTI
site 05389   ; OUTI
site 0538B   ; OUTI
site 0538D   ; OUTI
site 0538F   ; OUTI
site 05391   ; OUTI
site 05393   ; OUTI
site 05395   ; OUTI
site 05397   ; OUTI
site 05399   ; OUTI
site 0539B   ; OUTI
site 0539D   ; OUTI
site 0539F   ; OUTI
site 053A1   ; OUTI
site 053A3   ; OUTI
site 053A5   ; OUTI
site 053A7   ; OUTI
site 053A9   ; OUTI
site 053AB   ; OUTI
site 053AD   ; OUTI
site 053AF   ; OUTI
site 054A5   ; OUT ($3F),A
site 054A8   ; IN A,($DC)
site 054C1   ; OUT ($3F),A
site 054C4   ; IN A,($DC)
site 054CE   ; IN A,($DD)
site 0550E   ; OUT ($BF),A
site 05512   ; OUT ($BF),A
site 05518   ; OUT ($BE),A
site 0551E   ; OUT ($BE),A
site 05529   ; OUT ($BF),A
site 0552E   ; OUT ($BF),A
site 05532   ; OUT ($BF),A
site 05537   ; OUT ($BF),A
site 0558D   ; OUT ($BE),A
site 05594   ; OUT ($BE),A
site 055CB   ; OUTI
site 055CD   ; OUTI
site 055CF   ; OUTI
site 055D1   ; OUTI
site 055D3   ; OUTI
site 055D5   ; OUTI
site 055D7   ; OUTI
site 055D9   ; OUTI
site 055DB   ; OUTI
site 055DD   ; OUTI
site 055DF   ; OUTI
site 055E1   ; OUTI
site 055E3   ; OUTI
site 055E5   ; OUTI
site 055E7   ; OUTI
site 055E9   ; OUTI
site 055EB   ; OUTI
site 055ED   ; OUTI
site 055EF   ; OUTI
site 055F1   ; OUTI
site 055F3   ; OUTI
site 055F5   ; OUTI
site 055F7   ; OUTI
site 055F9   ; OUTI
site 055FB   ; OUTI
site 055FD   ; OUTI
site 055FF   ; OUTI
site 05601   ; OUTI
site 05603   ; OUTI
site 05605   ; OUTI
site 05607   ; OUTI
site 05609   ; OUTI
site 05663   ; IN A,($BF)
site 056C5   ; OUT ($BF),A
site 056CA   ; OUT ($BF),A
site 056CE   ; OUT ($BF),A
site 056D3   ; OUT ($BF),A
site 0570A   ; OUT ($BF),A
site 0570E   ; OUT ($BF),A
site 05712   ; OUT ($BF),A
site 05717   ; OUT ($BF),A
site 0571B   ; OUT ($BF),A
site 05720   ; OUT ($BF),A
site 0572E   ; OUT ($BF),A
site 05733   ; OUT ($BF),A
site 05737   ; OUT ($BE),A
site 0573B   ; OUT ($BF),A
site 05740   ; OUT ($BF),A
site 05747   ; OUT ($BF),A
site 0574B   ; OUT ($BF),A
site 0576A   ; IN A,($DD)
site 0577D   ; OUT ($BF),A
site 05781   ; OUT ($BF),A
site 05785   ; OUT ($BF),A
site 05789   ; OUT ($BF),A
site 0578C   ; OUT ($BE),A
site 05798   ; OUT ($BF),A
site 0579F   ; OUT ($BF),A
site 057AE   ; OUT ($BF),A
site 057B4   ; OUT ($BF),A
site 057C2   ; OUT ($BF),A
site 057C6   ; OUT ($BF),A
site 057CB   ; OUT ($BF),A
site 057CF   ; OUT ($BF),A
site 057D2   ; OUT ($BE),A
site 057E9   ; OUT ($BF),A
site 057ED   ; OUT ($BF),A
site 057F5   ; OUT ($BF),A
site 057FA   ; OUT ($BF),A
site 057FE   ; OUT ($BF),A
site 05803   ; OUT ($BF),A
site 05806   ; OUT ($BF),A
site 0580B   ; OUT ($BF),A
site 05810   ; OUT ($BE),A
site 05816   ; OUT ($BF),A
site 0581A   ; OUT ($BF),A
site 0582D   ; OUT ($BF),A
site 05832   ; OUT ($BF),A
site 05845   ; OUT ($BF),A
site 0584A   ; OUT ($BF),A
site 0585E   ; OUT ($BF),A
site 05862   ; OUT ($BF),A
site 05867   ; OUT ($BF),A
site 0586C   ; OUT ($BF),A
site 05870   ; OUT ($BF),A
site 05875   ; OUT ($BF),A
site 0587A   ; OUT ($BE),A
site 05888   ; OUT ($BF),A
site 0588D   ; OUT ($BF),A
site 05891   ; OUT ($BF),A
site 05895   ; OUT ($BF),A
site 05898   ; OUT ($BE),A
site 058A8   ; OUT ($BF),A
site 058AD   ; OUT ($BF),A
site 058B2   ; OUT ($BF),A
site 058B7   ; OUT ($BF),A
site 058C1   ; OUT ($BF),A
site 058C6   ; OUT ($BF),A
site 058CD   ; OUT ($BF),A
site 058D1   ; OUT ($BF),A
site 05960   ; OUT ($BF),A
site 05966   ; OUT ($BF),A
site 05969   ; OUTI
site 0596B   ; OUTI
site 0596D   ; OUTI
site 0596F   ; OUTI
site 05971   ; OUTI
site 05973   ; OUTI
site 05975   ; OUTI
site 05977   ; OUTI
site 05979   ; OUTI
site 0597B   ; OUTI
site 0597D   ; OUTI
site 0597F   ; OUTI
site 05981   ; OUTI
site 05983   ; OUTI
site 05985   ; OUTI
site 05987   ; OUTI
site 05989   ; OUTI
site 0598B   ; OUTI
site 0598D   ; OUTI
site 0598F   ; OUTI
site 05991   ; OUTI
site 05993   ; OUTI
site 05995   ; OUTI
site 05997   ; OUTI
site 05999   ; OUTI
site 0599B   ; OUTI
site 0599D   ; OUTI
site 0599F   ; OUTI
site 059A1   ; OUTI
site 059A3   ; OUTI
site 059A5   ; OUTI
site 059A7   ; OUTI
site 059FD   ; OUT ($BF),A
site 05A01   ; OUT ($BF),A
otir 05A0A   ; OUTI
site 05A1C   ; OUT ($BE),A
site 05A22   ; OUT ($BE),A
site 05A28   ; OUT ($BE),A
site 05A2E   ; OUT ($BE),A
site 05A35   ; OUT ($BE),A
site 05A3D   ; OUT ($BE),A
site 05A44   ; OUT ($BE),A
site 05A4A   ; OUT ($BE),A
site 05A50   ; OUT ($BE),A
site 05A56   ; OUT ($BE),A
site 05A5B   ; OUT ($BE),A
site 05A61   ; OUT ($BE),A
site 05A68   ; OUT ($BE),A
site 05A6E   ; OUT ($BE),A
site 05A74   ; OUT ($BE),A
site 05A7A   ; OUT ($BE),A
site 05A87   ; OUT ($BE),A
site 05A8D   ; OUT ($BE),A
site 05A93   ; OUT ($BE),A
site 05A99   ; OUT ($BE),A
site 05AA0   ; OUT ($BE),A
site 05AA6   ; OUT ($BE),A
site 05ADD   ; OUT ($BF),A
site 05AE2   ; OUT ($BF),A
site 05AE6   ; OUT ($BF),A
site 05AEB   ; OUT ($BF),A
site 05AF0   ; OUT ($BF),A
site 05AF5   ; OUT ($BF),A
site 05B00   ; OUT ($BF),A
site 05B05   ; OUT ($BF),A
site 05B75   ; OUT ($BF),A
site 05B79   ; OUT ($BF),A
site 05B7F   ; OUT ($BE),A
site 05B86   ; OUT ($BE),A
site 05B8C   ; OUT ($BF),A
site 05B90   ; OUT ($BF),A
site 05B9A   ; OUT ($BE),A
site 05BA8   ; OUT ($BE),A
site 05BB8   ; OUT ($BF),A
site 05BBD   ; OUT ($BF),A
site 05BC3   ; OUT ($BF),A
site 05BC8   ; OUT ($BF),A
site 05BE3   ; OUT ($BF),A
site 05BE8   ; OUT ($BF),A
site 05C21   ; OUT ($BF),A
site 05C26   ; OUT ($BF),A
site 05C54   ; OUT ($BF),A
site 05C58   ; OUT ($BF),A
site 05C80   ; OUT ($BE),A
site 05C83   ; OUT ($BE),A
site 05CC2   ; OUT ($BE),A
site 05CC9   ; OUT ($BE),A
site 05CD2   ; OUT ($BE),A
site 05CD9   ; OUT ($BE),A
site 05CF8   ; OUT ($BF),A
site 05CFD   ; OUT ($BF),A
site 05D01   ; OUT ($BE),A
site 063DF   ; OUTI
site 063E5   ; OUTI
site 06ACA   ; OUT ($BF),A
site 06ACF   ; OUT ($BF),A
site 06B05   ; OUT ($BF),A
site 06B0A   ; OUT ($BF),A
site 06B0E   ; OUT ($BF),A
site 06B12   ; OUT ($BF),A
site 06B24   ; OUT ($BF),A
site 06B28   ; OUT ($BF),A
site 06B2E   ; OUT ($BE),A
site 06B33   ; OUT ($BE),A
site 06B4A   ; OUT ($BF),A
site 06B4F   ; OUT ($BF),A
site 06B78   ; OUT ($BE),A
site 06B7D   ; OUT ($BE),A
site 06BCF   ; OUT ($BF),A
site 06BD3   ; OUT ($BF),A
site 06BD8   ; OUT ($BF),A
site 06BDD   ; OUT ($BF),A
site 06BEB   ; OUT ($BF),A
site 06BF0   ; OUT ($BF),A
site 06BFB   ; OUT ($BF),A
site 06C00   ; OUT ($BF),A
site 06C80   ; OUT ($BE),A
site 06C85   ; OUT ($BE),A
site 06CBF   ; OUT ($BE),A
site 06CC5   ; OUT ($BE),A
site 06CF8   ; OUT ($BF),A
site 06CFD   ; OUT ($BF),A
site 24A19   ; OUT ($BF),A
site 24A1E   ; OUT ($BF),A
site 24A9B   ; OUT ($BF),A
site 24AA0   ; OUT ($BF),A
site 24AA4   ; OUT ($BF),A
site 24AA9   ; OUT ($BF),A
site 24B5D   ; OUT ($BF),A
site 24B62   ; OUT ($BF),A
site 24B66   ; OUT ($BF),A
site 24B6B   ; OUT ($BF),A
site 24BE2   ; OUT ($BF),A
site 24BE6   ; OUT ($BF),A
site 24BEC   ; OUT ($BE),A
site 24BF3   ; OUT ($BE),A
site 24C3F   ; OUT ($BF),A
site 24C44   ; OUT ($BF),A
site 24C48   ; OUT ($BF),A
site 24C4D   ; OUT ($BF),A
site 24D98   ; OUT ($BF),A
site 24D9E   ; OUT ($BF),A
site 24DA4   ; OUT ($BE),A
site 24DAB   ; OUT ($BE),A
site 24E1A   ; OUT ($BE),A
site 24E20   ; OUT ($BE),A
site 24E26   ; OUT ($BE),A
site 24E2C   ; OUT ($BE),A
site 24E44   ; OUT ($BE),A
site 24E49   ; OUT ($BE),A
site 24E4F   ; OUT ($BE),A
site 24E54   ; OUT ($BE),A
site 24E5A   ; OUT ($BE),A
site 24E5F   ; OUT ($BE),A
site 24E65   ; OUT ($BE),A
site 24E6A   ; OUT ($BE),A
site 24E70   ; OUT ($BE),A
site 24E75   ; OUT ($BE),A
site 24E7B   ; OUT ($BE),A
site 24E80   ; OUT ($BE),A
site 24E86   ; OUT ($BE),A
site 24E8B   ; OUT ($BE),A
site 24E91   ; OUT ($BE),A
site 24E96   ; OUT ($BE),A
site 24E9C   ; OUT ($BE),A
site 24EA1   ; OUT ($BE),A
site 251A5   ; OUT ($BF),A
site 251A9   ; OUT ($BF),A
site 251D4   ; OUT ($BE),A
site 251DC   ; OUT ($BE),A
site 251E6   ; OUT ($BF),A
site 251EA   ; OUT ($BF),A
site 251F0   ; OUT ($BE),A
site 251F6   ; OUT ($BE),A
site 251FB   ; OUT ($BE),A
site 25201   ; OUT ($BE),A
site 26159   ; OUT ($BF),A
site 2615E   ; OUT ($BF),A
site 26162   ; OUT ($BE),A
site 26167   ; OUT ($BE),A
site 26179   ; OUT ($BF),A
site 2617E   ; OUT ($BF),A
site 26181   ; OUT ($BE),A
site 26186   ; OUT ($BE),A
site 261D6   ; OUT ($BF),A
site 261DB   ; OUT ($BF),A
site 261DF   ; OUT ($BE),A
site 261E4   ; OUT ($BE),A
site 26205   ; OUT ($BE),A
site 2620A   ; OUT ($BE),A
site 26452   ; OUT ($BF),A
site 26458   ; OUT ($BF),A
site 2645F   ; OUT ($BE),A
site 26466   ; OUT ($BE),A
site 284CC   ; OUT ($BF),A
site 284D1   ; OUT ($BF),A
site 284E6   ; OUT ($BF),A
site 284EB   ; OUT ($BF),A
site 284EF   ; OUT ($BF),A
site 284F4   ; OUT ($BF),A
site 284F8   ; OUT ($BF),A
site 284FD   ; OUT ($BF),A
site 28501   ; OUT ($BF),A
site 28506   ; OUT ($BF),A
site 28552   ; OUT ($BF),A
site 28557   ; OUT ($BF),A
site 2855B   ; OUT ($BF),A
site 28560   ; OUT ($BF),A
site 2867C   ; OUT ($BF),A
site 28681   ; OUT ($BF),A
site 28685   ; OUT ($BF),A
site 2868A   ; OUT ($BF),A
site 2873A   ; OUT ($BF),A
site 28741   ; OUT ($BF),A
site 2874F   ; OUTI
site 28751   ; OUTI
site 28753   ; OUTI
site 28755   ; OUTI
site 28757   ; OUTI
site 28759   ; OUTI
site 2875B   ; OUTI
site 2875D   ; OUTI
site 2875F   ; OUTI
site 28761   ; OUTI
site 28763   ; OUTI
site 28765   ; OUTI
site 28767   ; OUTI
site 28769   ; OUTI
site 2876B   ; OUTI
site 2876D   ; OUTI
site 2876F   ; OUTI
site 28771   ; OUTI
site 28773   ; OUTI
site 28775   ; OUTI
site 28777   ; OUTI
site 28779   ; OUTI
site 2877B   ; OUTI
site 2877D   ; OUTI
site 2877F   ; OUTI
site 28781   ; OUTI
site 28783   ; OUTI
site 28785   ; OUTI
site 28787   ; OUTI
site 28789   ; OUTI
site 2878B   ; OUTI
site 2878D   ; OUTI
site 28B4A   ; IN A,(C)
site 29272   ; OUT ($BE),A
site 29278   ; OUT ($BE),A
site 29283   ; OUT ($BE),A
site 29289   ; OUT ($BE),A
site 29347   ; OUT ($BE),A
site 2CA4D   ; OUT ($BF),A
site 2CA51   ; OUT ($BF),A
site 2CA5A   ; OUTI
site 2CA5C   ; OUTI
site 2CA5E   ; OUTI
site 2CA60   ; OUTI
site 2CA62   ; OUTI
site 2CA64   ; OUTI
site 2CA66   ; OUTI
site 2CA68   ; OUTI
site 2CA6A   ; OUTI
site 2CA6C   ; OUTI
site 2CA6E   ; OUTI
site 2CA70   ; OUTI
site 2CA72   ; OUTI
site 2CA74   ; OUTI
site 2CA76   ; OUTI
site 2CA78   ; OUTI
site 2CA7A   ; OUTI
site 2CA7C   ; OUTI
site 2CA7E   ; OUTI
site 2CA80   ; OUTI
site 2CA82   ; OUTI
site 2CA84   ; OUTI
site 2CA86   ; OUTI
site 2CA88   ; OUTI
site 2CA8A   ; OUTI
site 2CA8C   ; OUTI
site 2CA8E   ; OUTI
site 2CA90   ; OUTI
site 2CA92   ; OUTI
site 2CA94   ; OUTI
site 2CA96   ; OUTI
site 2CA98   ; OUTI
site 2CCCC   ; OUT ($BF),A
site 2CCD1   ; OUT ($BF),A
site 2CCD5   ; OUT ($BF),A
site 2CCDA   ; OUT ($BF),A
site 2CE33   ; OUT ($BF),A
site 2CE37   ; OUT ($BF),A
site 2CE41   ; OUT ($BE),A
site 2CE47   ; OUT ($BE),A
site 2CE4E   ; OUT ($BE),A
site 2CE53   ; OUT ($BE),A
site 2CE6F   ; OUT ($BF),A
site 2CE74   ; OUT ($BF),A
site 2D888   ; OUT ($BF),A
site 2D88C   ; OUT ($BF),A
site 2D890   ; OUT ($BE),A
site 2D895   ; OUT ($BE),A
site 2D899   ; OUT ($BE),A
site 2DA24   ; OUT ($BF),A
site 2DA28   ; OUT ($BF),A
site 2DA2B   ; OUT ($BE),A
site 2DAD7   ; OUT ($BE),A
site 2DADD   ; OUT ($BE),A
site 2DAEB   ; OUT ($BE),A
site 2DAF0   ; OUT ($BE),A
site 2E10D   ; OUT ($BE),A
site 2E113   ; OUT ($BE),A
site 3DC08   ; OUT ($7F),A
site 3DC0C   ; OUT ($7F),A
site 3DC19   ; OUT ($7F),A
site 3DC1D   ; OUT ($7F),A
site 3DC4E   ; OUT ($7F),A
site 3DC65   ; OUT ($7F),A
site 3DC72   ; OUT ($7F),A
site 3DC81   ; OUT ($7F),A
site 3DC98   ; OUT ($7F),A
site 3DCA5   ; OUT ($7F),A
site 3DCCB   ; OUT ($7F),A
site 3DCDE   ; OUT ($7F),A
site 3DCF5   ; OUT ($7F),A
site 3DCFB   ; OUT ($7F),A
site 3DD1F   ; OUT ($7F),A
site 3DD36   ; OUT ($7F),A
site 3DD43   ; OUT ($7F),A
site 3DDA0   ; OUT ($7F),A
site 3DF99   ; OUT ($7F),A
site 3DF9E   ; OUT ($7F),A
site 3DFB2   ; OUT ($7F),A
site 3DFC5   ; OUT ($7F),A
site 3DFD1   ; OUT ($7F),A
site 3DFE4   ; OUT ($7F),A
mapst 0195C   ; LD ($FFFF),A
mapst 01971   ; LD ($FFFF),A
mapst 01D54   ; LD ($FFFF),A
mapst 01EAA   ; LD ($FFFF),A
mapst 01EBE   ; LD ($FFFF),A
mapst 01EE8   ; LD ($FFFF),A
mapst 01F0A   ; LD ($FFFF),A
mapst 01F47   ; LD ($FFFF),A
mapst 01FE6   ; LD ($FFFF),A
mapst 02094   ; LD ($FFFF),A
mapst 0211D   ; LD ($FFFF),A
mapst 04E63   ; LD ($FFFF),A
mapst 04E93   ; LD ($FFFF),A
mapst 04EB1   ; LD ($FFFF),A
mapst 04F09   ; LD ($FFFF),A
mapst 05326   ; LD ($FFFF),A
mapst 05337   ; LD ($FFFF),A
mapst 05352   ; LD ($FFFF),A
mapst 053BF   ; LD ($FFFF),A
mapst 05417   ; LD ($FFFF),A
mapst 0541E   ; LD ($FFFF),A
mapst 0543F   ; LD ($FFFF),A
mapst 05452   ; LD ($FFFF),A
mapst 055C1   ; LD ($FFFF),A
mapst 0560D   ; LD ($FFFF),A
maphl 058E1   # LD (HL),$0F, HL = $FFFF
mapst 058F4   ; LD ($FFFF),A
mapst 063A7   ; LD ($FFFF),A
mapst 06B42   ; LD ($FFFF),A
mapst 05E1C   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Back to the Future Part III (Europe).cht, "Clara Comes Twords You Instead of Away": the
# stage 1 chase ends at once and the game goes on to stage 2 (the saloon shoot-out) with no
# life lost, instead of the "You didn't reach Clara!" tombstone
poke "Reach Clara"
gg 352-926-3BA
endpoke

# Back to the Future Part III (Europe).cht, "Infinite Plates": RAM $C087, the plate count of
# stage 2, is not lowered when a plate is thrown
poke "Infinite plates"
gg 002-DA6-3BE
endpoke

# Back to the Future Part III (Europe).cht, "Infinite Time": the stage 3 clock (RAM $C92A,
# $C92B) is not counted down, so the stage does not end when the time runs out
poke "Infinite time"
gg 77F-C66-193
endpoke
