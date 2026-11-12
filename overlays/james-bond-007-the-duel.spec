# James Bond 007 - The Duel (Europe), CRC32 8D23587F, 256K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output with three 600 s reference I/O logs
# (random input, the attract loop with no input, scripted play), then decided by hand.
#
# Decisions:
# - $0005-$0394 holds, besides the vectors, code left from the developers' tools: a VDP
#   address routine at $0008 (no RST $08 uses it), routines at $0060-$0394 that store $CE and
#   $82 to $FFFF and use $8000-$8003, and the RST $20 and $28 vectors that lead to them. The
#   game never runs any of it. The io vector is $08; $0018-$0036 holds the bank switch below.
#   The game reads $0007 (must not be 0) and $0016 (0, ORed into every RST $18 bank).
# - The interrupt handler at $0038 jumps to $2459, which reads the Reset button on port $DD
#   and jumps to $C100, a JP in RAM whose target the game sets to one of three handlers in
#   bank 1: $4139 (play), $511E (title, menus, high scores) and $69B1 (set at $6886).
# - Bank switching. RST $18 maps bank E to slot 2, about 15 times a frame in play, and the map
#   decoder at $0727-$0F10 stores to $FFFF 48 times. Through the runtime's mapper store each
#   cost about 2,300 cycles, about 110,000 a frame, and play made a game step only every
#   other frame in places. The code at $0018 does the same switch directly: the copies at
#   $FFFF and $DFFF, cur_mmu and the MMU slots 4 and 5. The decoder's stores call map_a. The
#   cart has 16 banks, and the bank number is taken mod 16, as the console's mapper does with
#   the values $83-$89 that the game writes.
# - Page 0 replaces four routines that wrote VRAM through many I/O traps: the sprite table
#   upload $1C28 (spr), the sprite tile streams $430B and $4320 (tst, tsx), and the text cell
#   write $4022 (cell). cell also fixes a race: the game's interrupt came between the cell
#   writer's two control port writes and the cell went to another place on the high score
#   screen. The sites in $4022-$4340 that the reference logs ran stay patched, although the
#   game no longer runs them.
# - The play handler $4139 runs the game step in the order: tile update $2FA4, sprite tile
#   stream $428B, sprite table upload $1C28, then the scroll registers 9 and 8 ($41AA-$41C7).
#   On the Next that order put the scroll writes and the sprite table into the picture (beam
#   lines 30-168), and a band at the top of the playfield showed the old scroll. The runtime
#   also runs its once-a-frame work (about 100 lines) at the first trap or jt_vwrite that
#   ends past its line, and work after that lands in the picture. The block at $419D runs
#   the scroll writes first, then the sprite table upload, then $2FA4 and $428B: the scroll
#   and the sprite table are in place by beam line 300 in every frame. None of the four
#   reads what another writes: the scroll bytes $C14A and $C138 come from the main loop
#   ($0641-$06D1), the sprite buffer $C400 and ($C600) from the main loop, and $428B writes
#   the sprite tile buffer that the sprites do not use (the main loop picks tile base $2D or
#   $1E from the same flag $CB36, $4266). The page entry sprr gives the code from $41C8 on
#   the registers that $1C28 leaves.
# - The tile update $2FA4 runs one of sixteen writers ($3000-$3376) when tiles change: each
#   writes 120 bytes to tile patterns at VRAM $0020-$03DF, 30 groups of 3 bytes and a 0,
#   plain from cart ROM in slot 2 or translated through the table at $4400. Through the I/O
#   traps the writers made the costliest play frames (122%), and the handler then ran past
#   the line of the runtime's once-a-frame work: its sprite update came inside the picture,
#   and the status icons at the top showed cut or not at all. The page entries nt and ntx
#   write the 120 bytes with one jt_vwrite call; each writer's control writes and loop
#   ($3003-$3019 and the others) are replaced with the address, the far call and a jump past
#   the loop. These are Bond's sprite tiles (tiles 1-30).
# - The runtime converts every tile written in its once-a-frame work, which starts at the
#   ULA interrupt's line and updates the sprites last, about 64 Next lines before the
#   picture. The sprite tile stream $428B rewrites the same 120 bytes every fourth frame
#   (its sources at ($CB2C) repeat), and each rewrite cost a conversion. The page's writes
#   (vput) skip bytes that the runtime's VRAM copy already holds and only set the VDP state
#   as the write would.
# - On the frames that flip Bond's tile buffer ($CB36) the conversion in the once-a-frame
#   work pushed the sprite update into the picture, and the status icons at the top showed
#   cut or not at all. vput writes the 120 bytes 5 times at the same address in one call:
#   past 512 tile bytes the runtime converts the tiles at the end of that call, in the play
#   handler, and the once-a-frame work has none left to convert. The work after a write
#   still sends the new patterns to the sprites; when the palette scan would fall in the same
#   work, vput moves the runtime's frame count on by one so the scan runs 6 frames later.
# - Code in slot 2 that the scan does not reach: the high score scroll ($B448, $B44F, bank
#   15) ran in the attract log; the scroll scene in bank 13 ($BE26, called at $7120) and the
#   sound driver's PSG silence in bank 8 ($BC94-$BCA0, called by the handler $69B1) are on
#   static paths through RST $18 with a constant bank.
# - Bank 15 $A86B and $B364 are delays: two or three LDIR of $0000-$FFFF onto itself. They
#   write each mapper register with its own value and need no patch. On the Next they take
#   less time.
name James Bond 007 - The Duel
cart 8D23587F
hz 50		; No-Intro region Europe

vector 08 io
label map_a 0001C
asm 00018 31  ; RST $18 and the fast bank switch map_a, in the unused RST $20 and $28 bytes
    push af             ; RST $18: bank E to slot 2, as $0051 did (($0016) is 0); keeps AF
    ld a,e
    jr 1f
    push af             ; map_a: bank A to slot 2, in place of LD ($FFFF),A; keeps AF
1:  ld ($FFFF),a        ; the mapper register copies the runtime keeps
    ld ($DFFF),a
    and $0F             ; 16 banks of 16K, from Next page 32 (CART_PAGE)
    add a,a
    add a,32
    ld (cur_mmu+4),a
    db $ED,$92,$54      ; nextreg $54,a
    inc a
    ld (cur_mmu+5),a
    db $ED,$92,$55      ; nextreg $55,a
    pop af
    ret
endasm
asm 01C28 5   ; the sprite table upload $1C28-$1EDF, through page 0 (spr)
    rst $08
    db far_io, pg_spr, ent_spr
    ret
endasm
asm 04022 5   ; the text cell write $4022-$404A, through page 0 (cell)
    rst $08
    db far_io, pg_cell, ent_cell
    ret
endasm
asm 0430B 5   ; the sprite tile stream $430B-$431F, through page 0 (tst)
    rst $08
    db far_io, pg_tst, ent_tst
    ret
endasm
asm 04320 5   ; the translated sprite tile stream $4320-$4340, through page 0 (tsx)
    rst $08
    db far_io, pg_tsx, ent_tsx
    ret
endasm
page 0 spr tst tsx cell sprr nt ntx
; Runtime internals used: jt_vwrite, cur_mmu, vdp_addr, vdp_code, vdp_latch, vdp_rbuf and
; the VRAM copy (SHADOW_PAGE, pages 28-29), in vput; fw_frames, read in spr, read and moved
; on by one in vput.
;
; spr: in place of $1C28-$1EDF, the sprite table upload. ($C600) is the sprites to show; the
; buffer at $C400 holds 3 bytes a sprite: X, tile, Y. The game writes the X and tile bytes
; to VRAM $3F80 and the Y bytes to $3F00 through two unrolled OUTI runs that it enters by
; JP (IX) at a point set by the count, then a $D0 after the last Y when fewer than 64; with
; no sprites it writes only the $D0 at $3F00. spr writes each table with one jt_vwrite
; call. It returns the registers, ($C600) and ($C5FE) as the game's routine leaves them:
; with no sprites A and F kept, C = $BF, HL = $C400; else A = 0 with the flags of XOR A,
; B = -3 x count, C = $BE, DE = 4 x ($40 - count) (8 bits), IX = $1DCA + DE, HL = $C400.
; Keeps IY and the interrupt state. Runs on the game's stack and pushes nothing there but
; the calls to jt_vwrite. Notes BC, DE, HL and IX as it returns them, for sprr.
; spr runs before the step's once-a-frame work and notes the low byte of fw_frames (s_fw)
; for vput.
spr:    ld (s_af+0),a
        ld a,(fw_frames)        ; the work count before this step's work, for vput
        ld (s_fw),a
        ld a,($C600)
        or a
        jr nz,1f
        ld de,$3F00             ; no sprites: the end marker at $3F00
        ld hl,s_d0
        ld bc,$0101
        ld ix,1
        ld (s_iy),iy
        ld iy,1
        ld a,1                  ; the source in this page
        call jt_vwrite
        ld iy,(s_iy)
        ld hl,$C400
        ld ($C5FE),hl
        ld c,$BF
        call s_note
        ld a,(s_af+0)
        ret
1:      ld (s_n),a
        ld (s_iy),iy
        ld c,a                  ; X and tile: count runs of 2 bytes, 3 bytes apart
        ld b,2
        ld hl,$C400
        ld de,$3F80
        ld ix,3
        ld iy,2
        xor a
        call jt_vwrite
        ld hl,$C402             ; Y: count runs of 1 byte
        ld de,$3F00
        ld b,1
        ld iy,1
        xor a
        call jt_vwrite
        ld a,(s_n)
        cp $40
        jr z,2f
        ld hl,s_d0              ; the end marker after the last Y
        ld e,a
        ld d,$3F
        ld bc,$0101
        ld a,1
        call jt_vwrite
2:      ld iy,(s_iy)
        ld a,(s_n)              ; the registers as the unrolled runs leave them
        ld b,a
        add a,a
        add a,b
        neg
        ld b,a                  ; B = -3 x count
        ld a,(s_n)
        ld c,a
        ld a,$40
        sub c
        add a,a
        add a,a
        ld e,a
        ld d,0
        ld ix,$1DCA
        add ix,de
        ld c,$BE
        ld hl,$C400
        ld ($C5FE),hl
        call s_note
        xor a
        ld ($C600),a
        ret
s_note: ld (s_bc),bc
        ld (s_de),de
        ld (s_hl),hl
        ld (s_ix),ix
        ret
;
; sprr: BC, DE, HL and IX as spr last returned them. The play handler's block at $419D runs
; spr ahead of the tile update and the sprite tile stream, then sprr, so the code from $41C8
; on starts with the registers of the game's order.
sprr:   ld bc,(s_bc)
        ld de,(s_de)
        ld hl,(s_hl)
        ld ix,(s_ix)
        ret
s_bc:   dw 0
s_de:   dw 0
s_hl:   dw 0
s_ix:   dw 0
s_af:   dw 0
s_iy:   dw 0
s_n:    db 0
s_d0:   db $D0
s_fw:   db 0
;
; tst: in place of $430B-$431F, the sprite tile stream. Writes the 120 bytes at ($CB2C)
; (cart ROM in slot 2) to VRAM at the address the game set at $42BB, as its loop does (B =
; 150 and four OUTI and a DJNZ a pass, each lowering B: 30 passes), through vput, and moves
; ($CB2C) past them. Returns HL past the bytes, B = 0, C = $BE, Z reset as after
; the last OUTI (the caller does not read the flags). Keeps A, DE, IX, IY and the interrupt
; state.
tst:    ld (t_a),a
        ld (t_de),de
        ld (t_ix),ix
        ld (t_iy),iy
        ld hl,(vdp_addr)
        ex de,hl                ; DE = the VRAM address
        ld hl,($CB2C)
        xor a                   ; the source as the game sees it
        call vput
        ld bc,120
        add hl,bc
        ld ($CB2C),hl
        ld iy,(t_iy)
        ld ix,(t_ix)
        ld de,(t_de)
        ld b,2
        dec b                   ; Z reset
        ld bc,$00BE
        ld a,(t_a)
        ret
t_a:    db 0
t_de:   dw 0
t_ix:   dw 0
t_iy:   dw 0
;
; tsx: in place of $4320-$4340, the translated sprite tile stream. The game sends 120
; bytes, each one the byte at $44xx (bank 1, slot 1) with xx the next byte at ($CB2C), to
; the VDP data port. tsx builds the 120 bytes here and writes them through vput at the
; address the game set at $42BB, and moves ($CB2C) past the 120 index bytes.
; Returns as the loop leaves it: HL past the index bytes, D = $44, E = the last index,
; A = the last byte written, B = 0, C kept. Keeps IX, IY and the interrupt state.
tsx:    ld (x_ix),ix
        ld (x_iy),iy
        ld (x_c),bc
        ld hl,($CB2C)
        ld ix,x_buf
        ld d,$44
        ld b,120
1:      ld a,(hl)
        inc hl
        ld e,a
        ld a,(de)
        ld (ix+0),a
        inc ix
        djnz 1b
        ld ($CB2C),hl
        ld (x_hl),hl
        ld (x_de),de
        ld (x_a),a
        ld hl,(vdp_addr)
        ex de,hl
        ld hl,x_buf
        ld a,1                  ; the source in this page
        call vput
        ld iy,(x_iy)
        ld ix,(x_ix)
        ld bc,(x_c)
        ld b,0
        ld hl,(x_hl)
        ld de,(x_de)
        ld a,(x_a)
        ret
x_hl:   dw 0
x_de:   dw 0
x_c:    dw 0
x_ix:   dw 0
x_iy:   dw 0
x_a:    db 0
x_buf:  ds 120
;
; cell: in place of $4022-$404A, the text cell write. B = the row, C = the column, A' = the
; character. The game sets the VDP address with two control writes, then writes the tile
; (($C60A) + the character) and $08. The game's interrupt handler can come between the two
; control writes; on the Next it did (the second byte then set a new address and the cell
; went to column 31). cell writes the two bytes with one jt_vwrite call at the address
; the game computes, and returns the registers as the game's code leaves them: B = row x 8,
; C = column x 2, HL = row x 64 with L = the character, A = $08 with the flags of the tile's
; ADD, A' = the address's high byte with the flags of its OR. Keeps DE, IX, IY and the
; interrupt state; pushes nothing on the game's stack but the call to jt_vwrite.
cell:   ld (c_de),de
        ld (c_ix),ix
        ld (c_iy),iy
        sla b
        sla b
        sla b
        ld h,0
        ld l,b
        add hl,hl
        add hl,hl
        add hl,hl
        sla c
        ld a,l
        or c
        ld e,a
        ld a,h
        add a,$38
        or $40
        ld d,a
        ex af,af'
        ld l,a
        ld a,($C60A)
        add a,l
        ld (c_buf),a
        ld (c_bc),bc
        ld (c_hl),hl
        ld hl,c_buf
        ld bc,$0201             ; one run of 2 bytes
        ld ix,2
        ld iy,2
        ld a,1                  ; the source in this page
        call jt_vwrite
        ld bc,(c_bc)
        ld hl,(c_hl)
        ld de,(c_de)
        ld ix,(c_ix)
        ld iy,(c_iy)
        ld a,($C60A)
        add a,l
        ld a,$08
        ret
c_bc:   dw 0
c_de:   dw 0
c_hl:   dw 0
c_ix:   dw 0
c_iy:   dw 0
c_buf:  db 0, $08
;
; nt: in place of the plain tile write in each of the tile update's eight writers ($3003-$3166,
; called from $2FA4). BC = the VRAM address the game sets with two control writes; HL = the
; source, 30 groups of 3 bytes (cart ROM in slot 2). The game writes each group and then a 0,
; 120 bytes, with OUTI and OUT ($BE),A. nt copies them to n_buf and writes them through
; vput. Returns as the game's loop leaves it: HL past the 90 source bytes, A = 0,
; B = 0, C = $BE, Z reset and N set as after the last OUTI. Keeps DE, IX, IY and the
; interrupt state; pushes nothing on the game's stack but the calls to vput and jt_vwrite.
nt:     ld (n_de),de
        ld (n_ix),ix
        ld (n_iy),iy
        ld (n_va),bc
        ld de,n_buf
        ld a,30
1:      ldi
        ldi
        ldi
        ex de,hl
        ld (hl),0
        inc hl
        ex de,hl
        dec a
        jr nz,1b
        ld (n_hl),hl
        ld de,(n_va)
        ld hl,n_buf
        ld a,1                  ; the source in this page
        call vput
        ld hl,(n_hl)
        ld ix,(n_ix)
        ld iy,(n_iy)
        ld de,(n_de)
        ld b,2
        dec b                   ; Z reset, N set
        ld bc,$00BE
        ld a,0
        ret
;
; ntx: in place of the translated tile write in each of the tile update's eight writers
; ($31B2-$3365). DE = the VRAM address; HL = the source, 30 groups of 3 index bytes. The
; game writes for each index xx the byte at $44xx (bank 1, slot 1), and a 0 after each
; group: 120 bytes. ntx builds them in n_buf and writes them through vput.
; Returns as the game's loop leaves it: HL past the 90 index bytes, D = $44, E = the last
; index, A = 0 with the flags of XOR A, B = 0, C kept. Keeps IX, IY and the interrupt state;
; pushes nothing on the game's stack but the calls to vput and jt_vwrite.
ntx:    ld (n_ix),ix
        ld (n_iy),iy
        ld (n_va),de
        ld (n_bc),bc
        ld ix,n_buf
        ld d,$44
        ld b,30
1:      ld e,(hl)
        ld a,(de)
        ld (ix+0),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (ix+1),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (ix+2),a
        inc hl
        ld (ix+3),0
        inc ix
        inc ix
        inc ix
        inc ix
        djnz 1b
        ld (n_hl),hl
        ld (n_de),de
        ld de,(n_va)
        ld hl,n_buf
        ld a,1                  ; the source in this page
        call vput
        ld hl,(n_hl)
        ld ix,(n_ix)
        ld iy,(n_iy)
        ld de,(n_de)
        ld bc,(n_bc)
        ld b,0
        xor a
        ret
n_va:   dw 0
n_bc:   dw 0
n_de:   dw 0
n_hl:   dw 0
n_ix:   dw 0
n_iy:   dw 0
n_buf:  ds 120
;
; vput: 120 bytes from HL to VRAM at DE with one jt_vwrite call (A: jt_vwrite's source flag),
; unless the runtime's VRAM copy (pages 28-29, the runtime's SHADOW_PAGE, mapped into slot 3
; for the compare) already holds the same bytes there. Then it only sets the VDP state as the
; write would leave it: the address after the bytes, code 1, the latch clear, the read buffer
; the last byte. The game rewrites the same sprite tiles every fourth frame, and a write of
; the same bytes changes nothing on screen. A source in $6000-$7FFF, or with A = 0 in
; $2000-$3FFF, which slot 3 or this page would hide, and bytes that cross an 8K page of VRAM
; are written without the compare. A write is the 120 bytes 5 times at the same address, in
; one jt_vwrite call, 600 bytes: the VRAM and the VDP state end as after one write, and with
; 512 tile bytes or more since its last conversion the runtime converts the written tiles at
; the end of the call (tw_check), in the play handler, and not in the next once-a-frame work.
; There the conversion came ahead of the sprite update, and on the frames that flip Bond's
; tile buffer ($CB36) it pushed the sprite update into the picture: the status icons at the
; top were cut or missing. The once-a-frame work after a write still sends the converted
; tiles' patterns to the Next's sprites (about 39 lines, every other frame in play), and
; when fw_frames is a multiple of 8 it also runs the palette scan (about 25 lines): both
; together pushed the sprite update into the picture. Before a write, when the work has not
; run since spr (fw_frames as spr noted it) and fw_frames is a multiple of 8, vput moves
; fw_frames on by one: that work runs no palette scan, and the next scan comes 6 frames
; later. A scan is put off only when the one before it was not (v_skip, the count it was put
; off at), so the scan runs at least every 14 frames. Interrupts off while it runs. Keeps
; BC, DE, HL, IX, IY and the interrupt state; A and F change.
vput:   ld (v_a),a
        ld (v_bc),bc
        ld (v_hl),hl
        ld (v_de),de
        ld a,i                  ; P/V = the interrupt state
        di
        ld a,0
        jp po,1f
        inc a
1:      ld (v_ie),a
        ld a,l                  ; C = the high byte of the last source byte
        add a,119
        ld a,h
        adc a,0
        ld c,a
        ld a,(v_a)
        or a
        jr nz,2f
        ld a,h
        and $E0
        cp $20
        jr z,.put
        ld a,c
        and $E0
        cp $20
        jr z,.put
2:      ld a,h
        and $E0
        cp $60
        jr z,.put
        ld a,c
        and $E0
        cp $60
        jr z,.put
        ld a,d
        and $1F
        cp $1F
        jr nz,3f
        ld a,e
        cp $89
        jr nc,.put              ; past the end of the VRAM copy's page
3:      ld a,d
        rlca
        rlca
        rlca
        and 1
        add a,28
        db $ED,$92,$53          ; nextreg $53,a: the VRAM copy in slot 3
        ld a,d
        and $1F
        or $60
        ld d,a
        ld b,120
4:      ld a,(de)
        cp (hl)
        jr nz,5f
        inc hl
        inc de
        djnz 4b
5:      ld a,(cur_mmu+3)        ; the game's page back in slot 3; the flags kept
        db $ED,$92,$53          ; nextreg $53,a
        ld hl,(v_hl)
        ld de,(v_de)
        jr nz,.put
        ld bc,119               ; the same bytes: the VDP state as after the write
        add hl,bc
        ld a,(hl)
        ld (vdp_rbuf),a
        ld hl,120
        add hl,de
        ld a,h
        and $3F
        ld h,a
        ld (vdp_addr),hl
        ld a,1
        ld (vdp_code),a
        xor a
        ld (vdp_latch),a
        ld hl,(v_hl)
        jr .out
.put:   ld a,(fw_frames)        ; the work has not run since spr and will run the palette
        ld hl,s_fw              ; scan, and the last scan was not put off: move fw_frames on
        cp (hl)                 ; by one
        jr nz,6f
        and 7
        jr nz,6f
        ld a,(fw_frames)
        sub 8
        ld hl,v_skip
        cp (hl)
        jr z,6f                 ; the scan 8 counts ago was put off: this one runs
        add a,8
        ld (hl),a
        inc a                   ; the low byte is a multiple of 8: no carry
        ld (fw_frames),a
6:      ld hl,(v_hl)
        ld (v_ix),ix
        ld (v_iy),iy
        ld ix,0                 ; the same 120 bytes, at the same address, 5 times
        ld iy,0
        ld bc,$7805
        ld a,(v_a)
        call jt_vwrite
        ld ix,(v_ix)
        ld iy,(v_iy)
.out:   ld bc,(v_bc)
        ld a,(v_ie)
        or a
        ret z
        ei
        ret
v_a:    db 0
v_ie:   db 0
v_skip: db 0
v_bc:   dw 0
v_de:   dw 0
v_hl:   dw 0
v_ix:   dw 0
v_iy:   dw 0
endpage
asm 00396 2   ; IM 1 -> IM 2
    im 2
endasm
site 00047   ; IN A,($BF)
site 00049   ; IN A,($C1)
site 003A6   ; IN A,($BF)
site 00F4D   ; OUT ($BF),A
site 00F50   ; OUT ($BF),A
site 00F5C   ; OUTI
site 00F5E   ; OUTI
site 00F64   ; OUTI
site 00F66   ; OUTI
site 00F6C   ; OUTI
site 00F6E   ; OUTI
site 00F74   ; OUTI
site 00F76   ; OUTI
site 00F7C   ; OUTI
site 00F7E   ; OUTI
site 00F84   ; OUTI
site 00F86   ; OUTI
site 00F8C   ; OUTI
site 00F8E   ; OUTI
site 00F94   ; OUTI
site 00F96   ; OUTI
site 00F9C   ; OUTI
site 00F9E   ; OUTI
site 00FA4   ; OUTI
site 00FA6   ; OUTI
site 00FAC   ; OUTI
site 00FAE   ; OUTI
site 00FB4   ; OUTI
site 00FB6   ; OUTI
site 00FBC   ; OUTI
site 00FBE   ; OUTI
site 00FC4   ; OUTI
site 00FC6   ; OUTI
site 00FCC   ; OUTI
site 00FCE   ; OUTI
site 00FD4   ; OUTI
site 00FD6   ; OUTI
site 00FDC   ; OUTI
site 00FDE   ; OUTI
site 00FE4   ; OUTI
site 00FE6   ; OUTI
site 00FEC   ; OUTI
site 00FEE   ; OUTI
site 00FF4   ; OUTI
site 00FF6   ; OUTI
site 00FFC   ; OUTI
site 00FFE   ; OUTI
site 01004   ; OUTI
site 01006   ; OUTI
site 0100C   ; OUTI
site 0100E   ; OUTI
site 01014   ; OUTI
site 01016   ; OUTI
site 0101C   ; OUTI
site 0101E   ; OUTI
site 01024   ; OUTI
site 01026   ; OUTI
site 0102C   ; OUTI
site 0102E   ; OUTI
site 01034   ; OUTI
site 01036   ; OUTI
site 0103C   ; OUTI
site 0103E   ; OUTI
site 01044   ; OUTI
site 01046   ; OUTI
site 0104C   ; OUTI
site 0104E   ; OUTI
site 01054   ; OUTI
site 01056   ; OUTI
site 0180E   ; OUT (C),L
site 01813   ; OUT (C),H
site 01819   ; OUT (C),A
site 01820   ; OUT (C),A
site 01831   ; OUT (C),L
site 01836   ; OUT (C),H
site 0183C   ; OUT (C),A
site 01843   ; OUT (C),A
site 01854   ; OUT (C),L
site 01859   ; OUT (C),H
site 0185F   ; OUT (C),A
site 01866   ; OUT (C),A
site 01877   ; OUT (C),L
site 0187C   ; OUT (C),H
site 01882   ; OUT (C),A
site 01889   ; OUT (C),A
site 0189A   ; OUT (C),L
site 0189F   ; OUT (C),H
site 018A5   ; OUT (C),A
site 018AC   ; OUT (C),A
site 018BD   ; OUT (C),L
site 018C2   ; OUT (C),H
site 018C8   ; OUT (C),A
site 018CF   ; OUT (C),A
site 018E0   ; OUT (C),L
site 018E5   ; OUT (C),H
site 018EB   ; OUT (C),A
site 018F2   ; OUT (C),A
site 01903   ; OUT (C),L
site 01908   ; OUT (C),H
site 0190E   ; OUT (C),A
site 01915   ; OUT (C),A
site 01926   ; OUT (C),L
site 0192B   ; OUT (C),H
site 01931   ; OUT (C),A
site 01938   ; OUT (C),A
site 01949   ; OUT (C),L
site 0194E   ; OUT (C),H
site 01954   ; OUT (C),A
site 0195B   ; OUT (C),A
site 0196C   ; OUT (C),L
site 01971   ; OUT (C),H
site 01977   ; OUT (C),A
site 0197E   ; OUT (C),A
site 0198F   ; OUT (C),L
site 01994   ; OUT (C),H
site 0199A   ; OUT (C),A
site 019A1   ; OUT (C),A
site 019B2   ; OUT (C),L
site 019B7   ; OUT (C),H
site 019BD   ; OUT (C),A
site 019C4   ; OUT (C),A
site 019D5   ; OUT (C),L
site 019DA   ; OUT (C),H
site 019E0   ; OUT (C),A
site 019E7   ; OUT (C),A
site 019F8   ; OUT (C),L
site 019FD   ; OUT (C),H
site 01A03   ; OUT (C),A
site 01A0A   ; OUT (C),A
site 01A1B   ; OUT (C),L
site 01A20   ; OUT (C),H
site 01A26   ; OUT (C),A
site 01A2D   ; OUT (C),A
site 01A3E   ; OUT (C),L
site 01A43   ; OUT (C),H
site 01A49   ; OUT (C),A
site 01A50   ; OUT (C),A
site 01A61   ; OUT (C),L
site 01A66   ; OUT (C),H
site 01A6C   ; OUT (C),A
site 01A73   ; OUT (C),A
site 01A84   ; OUT (C),L
site 01A89   ; OUT (C),H
site 01A8F   ; OUT (C),A
site 01A96   ; OUT (C),A
site 01AA7   ; OUT (C),L
site 01AAC   ; OUT (C),H
site 01AB2   ; OUT (C),A
site 01AB9   ; OUT (C),A
site 01ACA   ; OUT (C),L
site 01ACF   ; OUT (C),H
site 01AD5   ; OUT (C),A
site 01ADC   ; OUT (C),A
site 01AED   ; OUT (C),L
site 01AF2   ; OUT (C),H
site 01AF8   ; OUT (C),A
site 01AFF   ; OUT (C),A
site 01B10   ; OUT (C),L
site 01B15   ; OUT (C),H
site 01B1B   ; OUT (C),A
site 01B22   ; OUT (C),A
site 01B33   ; OUT (C),L
site 01B38   ; OUT (C),H
site 01B3E   ; OUT (C),A
site 01B45   ; OUT (C),A
site 01B56   ; OUT (C),L
site 01B5B   ; OUT (C),H
site 01B61   ; OUT (C),A
site 01B68   ; OUT (C),A
site 01B79   ; OUT (C),L
site 01B7E   ; OUT (C),H
site 01B84   ; OUT (C),A
site 01B8B   ; OUT (C),A
site 01B9C   ; OUT (C),L
site 01BA1   ; OUT (C),H
site 01BA7   ; OUT (C),A
site 01BAE   ; OUT (C),A
site 01BBF   ; OUT (C),L
site 01BC4   ; OUT (C),H
site 01BCA   ; OUT (C),A
site 01BD1   ; OUT (C),A
site 01EEF   ; OUT ($7F),A
site 01EF3   ; OUT ($7F),A
site 01EF7   ; OUT ($7F),A
site 01EFB   ; OUT ($7F),A
site 02229   ; IN A,($DC)
site 02238   ; IN A,($DD)
site 0245A   ; IN A,($DD)
site 024DE   ; OUT ($BF),A
site 024E5   ; OUT ($BF),A
# The tile writes of the tile update $2FA4, through page 0 (nt, ntx); see the decisions above.
asm 03003 10  ; the tile write to VRAM $0188, through page 0 (nt)
    ld bc,$0188
    rst $08
    db far_io, pg_nt, ent_nt
    jp $301A
endasm
asm 03040 10  ; the tile write to VRAM $0110, through page 0 (nt)
    ld bc,$0110
    rst $08
    db far_io, pg_nt, ent_nt
    jp $3057
endasm
asm 0306A 10  ; the tile write to VRAM $0098, through page 0 (nt)
    ld bc,$0098
    rst $08
    db far_io, pg_nt, ent_nt
    jp $3081
endasm
asm 03094 10  ; the tile write to VRAM $0020, through page 0 (nt)
    ld bc,$0020
    rst $08
    db far_io, pg_nt, ent_nt
    jp $30AB
endasm
asm 030BE 10  ; the tile write to VRAM $0368, through page 0 (nt)
    ld bc,$0368
    rst $08
    db far_io, pg_nt, ent_nt
    jp $30D5
endasm
asm 030FD 10  ; the tile write to VRAM $02F0, through page 0 (nt)
    ld bc,$02F0
    rst $08
    db far_io, pg_nt, ent_nt
    jp $3114
endasm
asm 03127 10  ; the tile write to VRAM $0278, through page 0 (nt)
    ld bc,$0278
    rst $08
    db far_io, pg_nt, ent_nt
    jp $313E
endasm
asm 03151 10  ; the tile write to VRAM $0200, through page 0 (nt)
    ld bc,$0200
    rst $08
    db far_io, pg_nt, ent_nt
    jp $3168
endasm
asm 031B2 10  ; the translated tile write to VRAM $0188, through page 0 (ntx)
    ld de,$0188
    rst $08
    db far_io, pg_ntx, ent_ntx
    jp $31D3
endasm
asm 031F9 10  ; the translated tile write to VRAM $0110, through page 0 (ntx)
    ld de,$0110
    rst $08
    db far_io, pg_ntx, ent_ntx
    jp $321A
endasm
asm 0322D 10  ; the translated tile write to VRAM $0098, through page 0 (ntx)
    ld de,$0098
    rst $08
    db far_io, pg_ntx, ent_ntx
    jp $324E
endasm
asm 03261 10  ; the translated tile write to VRAM $0020, through page 0 (ntx)
    ld de,$0020
    rst $08
    db far_io, pg_ntx, ent_ntx
    jp $3282
endasm
asm 03295 10  ; the translated tile write to VRAM $0368, through page 0 (ntx)
    ld de,$0368
    rst $08
    db far_io, pg_ntx, ent_ntx
    jp $32B6
endasm
asm 032DE 10  ; the translated tile write to VRAM $02F0, through page 0 (ntx)
    ld de,$02F0
    rst $08
    db far_io, pg_ntx, ent_ntx
    jp $32FF
endasm
asm 03312 10  ; the translated tile write to VRAM $0278, through page 0 (ntx)
    ld de,$0278
    rst $08
    db far_io, pg_ntx, ent_ntx
    jp $3333
endasm
asm 03346 10  ; the translated tile write to VRAM $0200, through page 0 (ntx)
    ld de,$0200
    rst $08
    db far_io, pg_ntx, ent_ntx
    jp $3367
endasm
site 03010   ; OUTI
site 03012   ; OUTI
site 03014   ; OUTI
site 03016   ; OUT ($BE),A
site 0304D   ; OUTI
site 0304F   ; OUTI
site 03051   ; OUTI
site 03053   ; OUT ($BE),A
site 03077   ; OUTI
site 03079   ; OUTI
site 0307B   ; OUTI
site 0307D   ; OUT ($BE),A
site 030A1   ; OUTI
site 030A3   ; OUTI
site 030A5   ; OUTI
site 030A7   ; OUT ($BE),A
site 030CB   ; OUTI
site 030CD   ; OUTI
site 030CF   ; OUTI
site 030D1   ; OUT ($BE),A
site 0310A   ; OUTI
site 0310C   ; OUTI
site 0310E   ; OUTI
site 03110   ; OUT ($BE),A
site 03134   ; OUTI
site 03136   ; OUTI
site 03138   ; OUTI
site 0313A   ; OUT ($BE),A
site 0315E   ; OUTI
site 03160   ; OUTI
site 03162   ; OUTI
site 03164   ; OUT ($BE),A
site 031C1   ; OUT ($BE),A
site 031C6   ; OUT ($BE),A
site 031CB   ; OUT ($BE),A
site 031CE   ; OUT ($BE),A
site 03208   ; OUT ($BE),A
site 0320D   ; OUT ($BE),A
site 03212   ; OUT ($BE),A
site 03215   ; OUT ($BE),A
site 0323C   ; OUT ($BE),A
site 03241   ; OUT ($BE),A
site 03246   ; OUT ($BE),A
site 03249   ; OUT ($BE),A
site 03270   ; OUT ($BE),A
site 03275   ; OUT ($BE),A
site 0327A   ; OUT ($BE),A
site 0327D   ; OUT ($BE),A
site 032A4   ; OUT ($BE),A
site 032A9   ; OUT ($BE),A
site 032AE   ; OUT ($BE),A
site 032B1   ; OUT ($BE),A
site 032ED   ; OUT ($BE),A
site 032F2   ; OUT ($BE),A
site 032F7   ; OUT ($BE),A
site 032FA   ; OUT ($BE),A
site 03321   ; OUT ($BE),A
site 03326   ; OUT ($BE),A
site 0332B   ; OUT ($BE),A
site 0332E   ; OUT ($BE),A
site 03355   ; OUT ($BE),A
site 0335A   ; OUT ($BE),A
site 0335F   ; OUT ($BE),A
site 03362   ; OUT ($BE),A
site 036DA   ; OUT ($BF),A
site 036E1   ; OUT ($BF),A
site 036E7   ; OUT ($BF),A
site 036EE   ; OUT ($BF),A
site 036F4   ; OUT ($BF),A
site 036FB   ; OUT ($BF),A
site 03701   ; OUT ($BF),A
site 03708   ; OUT ($BF),A
site 0370E   ; OUT ($BF),A
site 03715   ; OUT ($BF),A
site 0371B   ; OUT ($BF),A
site 03722   ; OUT ($BF),A
site 03728   ; OUT ($BF),A
site 0372F   ; OUT ($BF),A
site 03735   ; OUT ($BF),A
site 0373C   ; OUT ($BF),A
site 03742   ; OUT ($BF),A
site 03749   ; OUT ($BF),A
site 037C6   ; OUT ($BF),A
site 037CD   ; OUT ($BF),A
site 037D3   ; OUT ($BF),A
site 037DA   ; OUT ($BF),A
site 03C21   ; OUT (C),A
site 03C27   ; OUT (C),A
otir 03C2D   ; OUTI
site 03D16   ; OUT (C),A
site 03D1D   ; OUT (C),A
site 03D24   ; OUT ($BE),A
site 03D4B   ; OUT (C),A
site 03D52   ; OUT (C),A
site 03D59   ; OUT ($BE),A
site 03D62   ; OUT ($BE),A
site 03D6F   ; OUT ($BF),A
site 03D76   ; OUT ($BF),A
site 03D7C   ; OUT ($BF),A
site 03D83   ; OUT ($BF),A
site 03DCF   ; OUT (C),A
site 03DD6   ; OUT (C),A
site 03DDD   ; OUT ($BE),A
site 03E03   ; OUT ($BF),A
site 03E0B   ; OUT ($BF),A
site 03E14   ; IN A,($7E)
site 03E24   ; IN A,($7E)
site 03E2C   ; OUT ($BF),A
site 03E33   ; OUT ($BF),A
site 03E37   ; OUT ($BE),A
site 03E48   ; OUT ($BF),A
site 03E4F   ; OUT ($BF),A
site 03E55   ; OUT ($BE),A
site 03E66   ; OUT ($BF),A
site 03E6D   ; OUT ($BF),A
site 03E79   ; OUT ($BE),A
site 03E88   ; OUT ($BE),A
site 03EFB   ; OUT ($BF),A
site 03F02   ; OUT ($BF),A
site 03F04   ; IN A,($7E)
site 03F14   ; IN A,($7E)
site 03F1B   ; OUT ($BF),A
site 03F22   ; OUT ($BF),A
site 03F28   ; OUT ($BE),A
site 03F3D   ; OUT ($BF),A
site 03F44   ; OUT ($BF),A
site 03F53   ; OUT ($BE),A
site 03F66   ; OUT ($BE),A
site 03F73   ; IN A,($7E)
site 03F83   ; IN A,($7E)
site 03F8A   ; OUT ($BF),A
site 03F91   ; OUT ($BF),A
site 03F99   ; OUT ($BF),A
site 03FA0   ; OUT ($BF),A
site 03FA5   ; IN A,($BE)
site 04048   ; OUT ($BE),A: in $4022-$404A, which page 0 entry cell replaces
site 04042   ; OUT ($BE),A: in $4022-$404A, which page 0 entry cell replaces
site 04039   ; OUT ($BF),A: in $4022-$404A, which page 0 entry cell replaces
site 04032   ; OUT ($BF),A: in $4022-$404A, which page 0 entry cell replaces
site 0413A   ; IN A,($BF)
site 0414F   ; OUT ($BF),A
site 04156   ; OUT ($BF),A
asm 0419D 43  ; the play handler's step, in a new order: scroll, sprite table, tiles, tile stream
    ld a,($C14A)        ; register 9, V scroll
    rst $08
    db $05              ; OUT ($BF),A
    ld a,$89
    rst $08
    db $05              ; OUT ($BF),A
    ld a,($C138)        ; register 8, H scroll
    neg
    rst $08
    db $05              ; OUT ($BF),A
    ld a,$88
    rst $08
    db $05              ; OUT ($BF),A
    call $1C28          ; the sprite table upload (spr)
    call $2FA4          ; the tile update
    call $428B          ; the sprite tile stream
    ld hl,$C757
    inc (hl)
    rst $08             ; BC, DE, HL and IX as the upload left them (sprr)
    db far_io, pg_sprr, ent_sprr
    ld a,$88            ; A as the game's code leaves it at $41C8
endasm
site 042BB   ; OUT (C),E
site 042BD   ; OUT (C),D
site 04338   ; OUT ($BE),A: in $4320-$4340, which page 0 entry tsx replaces
site 04333   ; OUT ($BE),A: in $4320-$4340, which page 0 entry tsx replaces
site 0432E   ; OUT ($BE),A: in $4320-$4340, which page 0 entry tsx replaces
site 04329   ; OUT ($BE),A: in $4320-$4340, which page 0 entry tsx replaces
site 04318   ; OUTI: in $430B-$431F, which page 0 entry tst replaces
site 04316   ; OUTI: in $430B-$431F, which page 0 entry tst replaces
site 04314   ; OUTI: in $430B-$431F, which page 0 entry tst replaces
site 04312   ; OUTI: in $430B-$431F, which page 0 entry tst replaces
site 0511F   ; IN A,($BF)
site 069B2   ; IN A,($BF): the interrupt handler at $69B1, which the game puts in $C101 at $6886
site 06A75   ; OUT ($BF),A
site 06A7D   ; OUT ($BF),A
site 06A93   ; OUT ($BE),A
site 06A98   ; OUT ($BE),A
site 06AA1   ; OUT ($BF),A
site 06AA6   ; OUT ($BF),A
site 06AB0   ; OUT ($BE),A
site 06AB5   ; OUT ($BE),A
site 06AE8   ; OUT ($BF),A
site 06AF0   ; OUT ($BF),A
site 06AF7   ; OUT ($BE),A
site 06BA3   ; OUT ($BF),A
site 06BAA   ; OUT ($BF),A
site 06BB4   ; OUT ($BE),A
site 070F8   ; OUT ($BF),A
site 070FF   ; OUT ($BF),A
site 07105   ; OUT ($BF),A
site 0710C   ; OUT ($BF),A
site 0723E   ; OUT ($BF),A
site 07245   ; OUT ($BF),A
site 23CA0   ; OUT ($7F),A: the sound driver in bank 8 ($BC7E, called by the handler $69B1)
site 23C9C   ; OUT ($7F),A: the sound driver in bank 8 ($BC7E, called by the handler $69B1)
site 23C98   ; OUT ($7F),A: the sound driver in bank 8 ($BC7E, called by the handler $69B1)
site 23C94   ; OUT ($7F),A: the sound driver in bank 8 ($BC7E, called by the handler $69B1)
site 23CD7   ; OUT ($7F),A
site 23CE2   ; OUT ($7F),A
site 23D11   ; OUT ($7F),A
site 23D23   ; OUT ($7F),A
site 23D2B   ; OUT ($7F),A
site 23D43   ; OUT ($7F),A
site 23D4A   ; OUT ($7F),A
site 23E93   ; OUT ($7F),A
site 25ECF   ; OUT ($7F),A
site 25ED3   ; OUT ($7F),A
site 25ED7   ; OUT ($7F),A
site 25EDB   ; OUT ($7F),A
site 26112   ; OUT ($7E),A
site 26142   ; OUT ($7F),A
site 26156   ; OUT ($7F),A
site 26168   ; OUT ($7F),A
site 37F03   ; OUT ($BF),A: the scroll scene in bank 13 ($BE26, called at $7120)
site 37EFC   ; OUT ($BF),A: the scroll scene in bank 13 ($BE26, called at $7120)
site 3F448   ; OUT ($BF),A: the high score scroll in bank 15 (register 9)
site 3F44F   ; OUT ($BF),A: the high score scroll in bank 15 (register 9)
mapst 00056   ; LD ($FFFF),A: the old RST $18 routine $0051, which the code at $0018 replaces
mapst 00398   ; LD ($FFFC),A
mapst 0039B   ; LD ($FFFD),A
mapst 0039F   ; LD ($FFFE),A
mapst 003A3   ; LD ($FFFF),A
asm 00727 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00746 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00765 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 0079B 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 007BC 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 007EA 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00815 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00836 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00864 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 0088F 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 008B0 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 008DE 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00909 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 0092A 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00958 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00983 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 009A4 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 009D2 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 009FD 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00A1E 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00A4C 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00A77 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00A98 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00AC6 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00AF1 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00B12 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00B40 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00B6B 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00B8C 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00BBA 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00BE5 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00C06 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00C34 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00C5F 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00C80 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00CAE 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00CD9 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00CFA 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00D28 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00D53 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00D74 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00DA2 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00DCD 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00DEE 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00E1C 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00E47 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00E68 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00E96 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00EC1 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00EE2 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm
asm 00F10 3   ; LD ($FFFF),A -> the fast bank switch
    call map_a
endasm

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# James Bond 007 - The Duel (Europe).cht, "Infinite Lives": RAM $C735 is the lives count;
# held at 3, a lost life no longer lowers it. Falling into the sea still costs a life.
poke "Infinite lives"
ar 00C7-3503
endpoke

# James Bond 007 - The Duel (Europe).cht, "Always Have Full Life": RAM $C113 is the energy
# (hearts); held at 4, hits no longer lower it
poke "Full energy"
ar 00C1-1304
endpoke

# James Bond 007 - The Duel (Europe).cht, "Invulnerability": RAM $DEAD is the timer set
# after a hit; held at $69, no new hit is taken
poke "Invulnerable"
ar 00DE-AD69
endpoke
