# Rocky (World), CRC32 1BCC7BE3, 256K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output with a 600 s reference I/O log, then
# decided by hand.
#
# Decisions:
# - The io vector is $10 ($000F-$0037 hold $FF). RST $08 is the game's VDP address write
#   (E then D to $BF); its two outputs are sites. The game has no RST $00.
# - The interrupt handler at $0122 runs the frame: it reads the status port, checks the
#   Reset button (port $DD bit 4), then calls the state's frame routine from the table at
#   $0182 when the main loop has set $C043. The main loop at $00BD sets $C043 and waits for
#   the handler to clear it, then calls the state's foreground routine from the table at $00D3.
# - $04B4 builds a routine in RAM at $C002-$C042: 32 OUTI and a RET, which writes 32 bytes
#   from HL to the port in C. The game calls it for the sprite table ($0771-$0787) and for
#   tiles ($07D3), always with C = $BE. Code in RAM cannot be patched, so each CALL $C002
#   calls the cave at $0013 instead, which writes the same 32 bytes through the runtime's
#   OTIR. The cave leaves B at 0 where the RAM routine leaves B - 32; no caller reads B.
# - $04E3 is EI; HALT: the screen setup at $04A7 waits for one game interrupt with the
#   display off before it turns the display on.
# - The VRAM read routines at $0214 and $0248 and the PSG write at $69CB are named nowhere
#   in the cart; their sites are patched all the same.
name Rocky
cart 1BCC7BE3
hz any		; No-Intro region World

vector 10 io
asm 00001 2   ; IM 1 -> IM 2
    im 2
endasm
asm 00013 5   ; cave: the RAM routine $C002 (32 OUTI, RET) through the runtime
    ld b,$20
    rst $10
    db $B3
    ret
endasm
asm 007D3 3   ; CALL $C002 -> CALL the cave
    call $0013
endasm
asm 002C9 5   ; the bitplane fill $02C9 -> page 0 pfill
    rst $10
    db far_io, pg_pfill, ent_pfill
    ret
endasm
asm 00273 5   ; the rectangle writer with attributes $0273 -> page 0 arect
    rst $10
    db far_io, pg_arect, ent_arect
    ret
endasm
asm 00292 5   ; the rectangle writer $0292 -> page 0 rect
    rst $10
    db far_io, pg_rect, ent_rect
    ret
endasm
asm 00768 34  ; the sprite table upload $0768-$0789 -> page 0 spr, then on at $078A
    rst $10
    db far_io, pg_spr, ent_spr
    jp $078A
endasm
asm 007AD 7   ; the boxer tile upload to VRAM $0000 -> page 0 tla
    rst $10
    db far_io, pg_tla, ent_tla
    ret
endasm
asm 007F9 7   ; the boxer tile upload to VRAM $0400 -> page 0 tlb
    rst $10
    db far_io, pg_tlb, ent_tlb
    ret
endasm
asm 0080E 7   ; the boxer tile upload of state $11 to VRAM $0000 -> page 0 tls
    rst $10
    db far_io, pg_tls, ent_tls
    ret
endasm
eihalt 004E3   ; EI; HALT
site 00009   ; OUT ($BF),A
site 0000C   ; OUT ($BF),A
site 00130   ; IN A,($BF)
site 00132   ; IN A,($DD)
site 001D7   ; OTIR
site 0020C   ; OUT ($BE),A
site 00217   ; IN A,($BE): the routine at $0214, which nothing in the cart names
site 0021C   ; IN A,($BE): the routine at $0214, which nothing in the cart names
site 00223   ; OUT ($BE),A
site 0022A   ; OUT ($BE),A
site 0022F   ; OUT ($BE),A
site 0023A   ; OUT ($BE),A
site 00241   ; OUT ($BE),A
site 00249   ; IN A,($BE): the routine at $0248, which nothing in the cart names
site 00266   ; OUT ($BE),A
site 0026B   ; OUT ($BE),A
site 0027A   ; OUTI
site 00281   ; OUT (C),A
site 00297   ; OUTI
site 002BC   ; OUT (C),D
site 002D4   ; OUT ($BE),A
site 002F6   ; OUT ($BE),A
site 00339   ; OUT ($3F),A
site 0033B   ; IN A,($DD)
site 00345   ; OUT ($3F),A
site 00347   ; IN A,($DD)
site 00350   ; OUT ($3F),A
site 003A5   ; IN A,($DC)
site 003AD   ; OUT ($DE),A
site 003AF   ; IN A,($DC)
site 003B4   ; OUT ($DE),A
site 003B6   ; IN A,($DC)
site 003C1   ; OUT ($DE),A
site 003C3   ; IN A,($DC)
site 003CE   ; OUT ($DE),A
site 003D0   ; IN A,($DC)
site 003E2   ; OUT ($DE),A
site 003E4   ; IN A,($DC)
site 003EF   ; OUT ($DE),A
site 003F1   ; IN A,($DC)
site 00400   ; IN A,($DC)
site 00405   ; IN A,($DD)
site 00412   ; OUT ($DE),A
site 00414   ; IN A,($DC)
site 00419   ; IN A,($DD)
site 00423   ; OUT ($DE),A
site 00425   ; IN A,($DC)
site 00437   ; OUT ($DE),A
site 00439   ; IN A,($DC)
site 00444   ; OUT ($DE),A
site 00446   ; IN A,($DC)
site 00451   ; OUT ($DE),A
site 00453   ; IN A,($DD)
site 0045E   ; OUT ($DE),A
site 00460   ; IN A,($DD)
site 00803   ; OUT ($BE),A
site 00880   ; OUT ($BE),A
site 008F8   ; OUT ($BE),A
site 00900   ; OUT ($BE),A
site 014A0   ; OUT ($BE),A
site 0160E   ; OUT ($BE),A
site 02235   ; OUT ($BE),A
site 0223C   ; OUT ($BE),A
site 069CB   ; OUT ($7F),A: the code at $69BB, which nothing in the cart names
site 06DAF   ; OUT ($7F),A
site 06E09   ; OUT ($7F),A
site 06E23   ; OTIR
site 06E2A   ; OUT ($7F),A
site 06E2E   ; OUT ($7F),A
mapldk 00086   # LD HL,$FFFC; LD (HL),$80
maphl 0008C   # LD (HL),$00, HL = $FFFD
maphl 0008F   # LD (HL),$01, HL = $FFFE
maphl 00092   # LD (HL),$02, HL = $FFFF
mapst 004CE   ; LD ($FFFF),A
mapst 007C2   ; LD ($FFFF),A
mapst 00860   ; LD ($FFFF),A
mapst 008EF   ; LD ($FFFF),A
mapst 00AAF   ; LD ($FFFF),A
mapst 00B7A   ; LD ($FFFF),A
mapst 00BF5   ; LD ($FFFF),A
mapst 00C03   ; LD ($FFFF),A
mapst 00D4C   ; LD ($FFFF),A
mapst 00E3D   ; LD ($FFFF),A
mapst 00F36   ; LD ($FFFF),A
mapst 00F44   ; LD ($FFFF),A
mapst 014B0   ; LD ($FFFF),A
mapst 014E3   ; LD ($FFFF),A
mapst 014F1   ; LD ($FFFF),A
mapst 01529   ; LD ($FFFF),A
mapst 01754   ; LD ($FFFF),A
mapst 01762   ; LD ($FFFF),A
mapst 0183F   ; LD ($FFFF),A
mapst 0184D   ; LD ($FFFF),A
mapst 01BAE   ; LD ($FFFF),A
mapst 02081   ; LD ($FFFF),A
mapst 0307F   ; LD ($FFFF),A
mapst 03783   ; LD ($FFFF),A
mapst 03D39   ; LD ($FFFF),A
mapst 03E6B   ; LD ($FFFF),A

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Rocky (World).cht, "Infinite Health P1": RAM $C1C3 is Rocky's health in the fight, $2F at
# the start; the code holds it there, so a hit never knocks him down
poke "Infinite health"
ar 00C1-C32F
endpoke

# Rocky (World).cht, "Takes You Straight To Round 15": RAM $C05F is the round number minus 1;
# the code holds it, so the fight stays in that round. Proved with $00 to $0E (the screen
# shows round 01 to 15)
poke "Start round"
ar 00C0-5F??
endpoke

# Rocky (World).cht, "Referee Doesn't Count to 10": RAM $C08E is the referee's count after a
# knockdown; the code holds it at 1, so Rocky is never counted out
poke "No count out"
ar 00C0-8E01
endpoke

# Rocky (World).cht, "99 Hits (Training)": RAM $C0AC is the hit counter of the training
# screen; the code holds it at 99
poke "99 hits in training"
ar 00C0-AC99
endpoke

# Rocky (World).cht, "Move Rocky To The Far Left": RAM $C1C2 is Rocky's position in the ring;
# the code holds it at 0, so he stays in the left corner
poke "Rocky far left"
ar 00C1-C200
endpoke

page 0 rect spr tla tlb tls pfill arect
; Each entry turns interrupts off, runs on the page's own stack and writes VRAM with
; jt_vwrite, then puts the stack and the interrupt state back as they were at the site.
;
; rect: in place of the rectangle writer $0292: B rows of C bytes from HL to the VRAM address
; in DE, rows $40 apart. One jt_vwrite call writes them all. Return as $0292 does: HL and DE
; past the last row, B = 0, C kept, A = the high byte of the last row's address.
rect:   call enter
        push bc
        ld a,b                  ; runs = rows
        ld b,c                  ; bytes a run = row length
        ld c,a
        ld ixl,b                ; source step = row length
        ld ixh,0
        ld iy,$40
        xor a                   ; the source as the game sees it
        call jt_vwrite
        pop bc
        push bc
.adv:   push bc                 ; HL += rows * length, DE += rows * $40
        ld b,0
        add hl,bc
        ex de,hl
        ld bc,$40
        add hl,bc
        ex de,hl
        pop bc
        djnz .adv
        pop bc
        ld b,0
        ld a,e                  ; A = high byte of DE - $40
        sub $40
        ld a,d
        sbc a,0
        jp leave

; spr: in place of $0768-$0789, which writes the sprite table from RAM through the RAM routine
; $C002 (32 OUTI): 64 bytes from $C100 to VRAM $3F00, then 128 bytes from $C140 to $3F80.
; Return as that code does: HL = $C1C0, DE = $7F80, C = $BE, A = $7F.
spr:    call enter
        ld ix,0
        ld iy,0
        ld hl,$C100
        ld de,$3F00
        ld bc,$4001             ; 64 bytes, one run
        xor a
        call jt_vwrite
        ld hl,$C140
        ld de,$3F80
        ld bc,$8001             ; 128 bytes, one run
        xor a
        call jt_vwrite
        ld hl,$C1C0
        ld de,$7F80
        ld c,$BE
        ld a,$7F
        jp leave

; tla, tlb, tls: in place of the tile upload of $079A at $07AD, $07F9 and $080E. The list at
; ($C096) is a bank byte, then ($C09B) tile numbers. Bit 7 of the bank byte picks the tile
; base: $A000 or $8000 for tla and tlb, $C200 or ($C054) for tls. The bank goes to $FFFF
; through the runtime, as the game's LD ($FFFF),A at $07C2 does. Each tile is 32 bytes from
; the base + 32 * tile number; the tiles go one after the other from VRAM $0000 (tla, tls)
; or $0400 (tlb), 16 through the RAM routine $C002 and the rest through $0800 in the game.
; Here a run of up to 8 consecutive tile numbers goes in one jt_vwrite call.
; The list is read through jt_peek: state $11 has it at $3C6B, under the code page.
; Return as $079A does: $C09C = 0, A = 0.
tla:    call enter
        ld de,$0000
        jr tlab
tlb:    call enter
        ld de,$0400
tlab:   ld (v_vr),de
        ld hl,($C096)
        call jt_peek            ; the list can be in $2000-$3FFF
        inc hl
        ld de,$8000
        bit 7,a
        jr z,tlup
        ld de,$A000
        jr tlup
tls:    call enter
        ld de,$0000
        ld (v_vr),de
        ld hl,($C096)
        call jt_peek            ; the list can be in $2000-$3FFF
        inc hl
        ld de,($C054)
        bit 7,a
        jr z,tlup
        ld de,$C200
tlup:   res 7,a
        rst $10                 ; LD ($FFFF),A through the runtime
        db $13, $FF
        ld (v_base),de
        ld a,($C09B)            ; 16 tiles, then ($C09B) - 16 (0 is 256, as DJNZ counts)
        sub 16
        ld e,a
        ld d,0
        or a
        jr nz,.cnt
        inc d
.cnt:   ld a,e
        add a,16
        ld e,a
        jr nc,.cn2
        inc d
.cn2:   ld (v_n),de
        ld ix,32
        ld iy,32
.tile:  ld c,8                  ; C = the most tiles in one call: 8, or fewer if fewer are left
        ld a,(v_n+1)
        or a
        jr nz,.lim
        ld a,(v_n)
        cp 8
        jr nc,.lim
        ld c,a
.lim:   call jt_peek            ; the first tile number
        ld (v_t),a
        ld b,1                  ; B = tiles in this call: the run of consecutive numbers
.la:    ld a,b
        cp c
        jr nc,.go
        push hl
        ld e,b
        ld d,0
        add hl,de
        call jt_peek
        pop hl
        ld e,a
        ld a,(v_t)
        add a,b
        jr c,.go                ; no run across tile 255
        cp e
        jr nz,.go
        inc b
        jr .la
.go:    ld a,b
        ld (v_k),a
        push hl
        ld a,(v_t)              ; source = base + 32 * first tile
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,(v_base)
        add hl,de
        ld de,(v_vr)
        ld a,b                  ; 32 bytes a tile (8 tiles: 0, which is 256)
        add a,a
        add a,a
        add a,a
        add a,a
        add a,a
        ld b,a
        ld c,1
        xor a
        call jt_vwrite
        ld hl,(v_vr)            ; the next VRAM address
        ld a,(v_k)
        ld b,a
        ld de,32
.vr:    add hl,de
        djnz .vr
        ld (v_vr),hl
        pop hl
        ld a,(v_k)              ; past the tiles in the list
        ld e,a
        ld d,0
        add hl,de
        push hl
        ld hl,(v_n)
        or a
        sbc hl,de
        ld (v_n),hl
        ld a,h
        or l
        pop hl
        jr nz,.tile
        xor a
        ld ($C09C),a
        jp leave
;
; pfill: in place of $02C9: B rows of 4 bytes to the VRAM address in DE; byte n of a row is
; H when bit n of L is set, else 0 (a tile row in one colour, L the colour, H the pixels).
; Return as $02C9 does: B = 0, C, DE, HL kept, A = the last byte.
pfill:  call enter
        push bc
        push de
        ld de,v_buf
        ld c,b                  ; rows (0 is 256)
.row:   ld b,4
        push hl
.bit:   xor a
        rr l
        jr nc,.z
        ld a,h
.z:     ld (de),a
        inc de
        djnz .bit
        pop hl
        dec c
        jr nz,.row
        ld (v_a),a
        pop de
        pop bc
        push bc
        push hl
        ld c,b                  ; runs = rows
        ld b,4
        ld hl,v_buf
        ld ix,4
        ld iy,4
        ld a,1                  ; the source in the page
        call jt_vwrite
        pop hl
        pop bc
        ld b,0
        ld a,(v_a)
        jp leave

; arect: in place of $0273: B rows of C cells to the VRAM address in DE, rows $40 apart; a
; cell is a byte from HL, then the byte at $C044. Rows are built in v_buf and written with
; one jt_vwrite call each (C is below 128 at every call in the cart). Return as $0273 does:
; HL past the last cell, D with bit 6 set and DE past the last row, B = 0, C kept,
; A = ($C044).
arect:  call enter
        set 6,d
.row:   push bc
        push de
        ld de,v_buf
        ld b,c
.cell:  call jt_peek
        ld (de),a
        inc de
        ld a,($C044)
        ld (de),a
        inc de
        inc hl
        djnz .cell
        pop de
        pop bc
        push bc
        push hl
        ld a,c
        add a,a
        ld b,a                  ; 2C bytes, one run
        ld c,1
        ld hl,v_buf
        ld ix,0
        ld iy,0
        ld a,1
        call jt_vwrite
        ex de,hl
        ld bc,$40
        add hl,bc
        ex de,hl
        pop hl
        pop bc
        djnz .row
        ld a,($C044)
        jp leave

; enter: interrupts off, the interrupt state kept, the page's stack; IX and IY kept.
; leave: the game's stack and IX and IY back, interrupts on again if they were on at the
; site (EI just before the RET).
enter:  ld (v_a),a
        ld a,i                  ; P/V = the interrupt state
        di
        ld a,0
        jp po,.ie
        inc a
.ie:    ld (v_ie),a
        ld (v_hl),hl
        pop hl                  ; the return into the entry
        ld (v_sp),sp
        ld sp,v_stk
        push ix
        push iy
        push hl
        ld hl,(v_hl)
        ld a,(v_a)
        ret
leave:  pop iy
        pop ix
        ld (v_a),a
        ld a,(v_ie)
        or a
        ld a,(v_a)
        ld sp,(v_sp)
        ret z
        ei
        ret

v_a:    db 0
v_ie:   db 0
v_hl:   dw 0
v_vr:   dw 0
v_base: dw 0
v_n:    dw 0
v_t:    db 0
v_k:    db 0
v_sp:   dw 0
        ds 64
v_stk:
v_buf:  ds 1024
endpage
