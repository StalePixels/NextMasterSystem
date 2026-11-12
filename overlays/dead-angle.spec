# Dead Angle (USA, Europe, Brazil) (En), CRC32 E2F7193E, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the vector, and the game starts at
#   $0003 (JP $0082). The game uses no RST $00.
# - The interrupt handler at $0112 runs a state routine from the table at $00E9 (state in
#   $C010) before it writes the palette. In play the foreground ($1757) draws the background
#   into RAM, waits for 14 interrupts ($C091), then sets state 6. States 6 and 7 write the
#   new tiles into the tile set not shown (bit 0 of $C08E picks it), state 8 writes the whole
#   name table; then state 5 again. Through the runtime these uploads cost far more than on
#   a Master System, so five of them are far calls into page 0:
#   - $28EC, the outline of the player (30 tiles, written when its pose changes, from the
#     interrupt): OUTI and three OUT ($BE),A in turn, about 500,000 cycles a call. With it
#     in every pass the handler filled the frame and the foreground never ran again (a lock-up
#     in the attract mode at game frame 1331).
#   - $1C2E, state 8's name table: it ran on into the next picture, which showed new rows at
#     the top and old rows below for one frame of every step.
#   - $1BCF and $1C13, states 6 and 7's tiles, and $0306, the sprite table every frame:
#     frame overruns.
#   Tile bytes go through the runtime's OTIR: about 41 cycles a byte, plus the tile conversion
#   that every 512 tile bytes start in the handler (a 256-byte OTIR that starts one costs
#   about 95,000 cycles). jt_vwrite costs more than 300 cycles a byte for tiles but writes
#   name table entries and the sprite table fast.
# - $1778, the foreground's wait for state 6: a far call writes the tiles of states 6 and 7
#   there, one run a pass of the loop, so that states 6 and 7 end inside their frames and the
#   hit flash ends as on a Master System (page 0, tiles).
# - $0C70, the game-over screen's name table blocks: the game's copy runs with interrupts on and
#   through the runtime the frame interrupt moved the VDP address in the middle of it; a far
#   call writes each block with interrupts off (page 0, ntrow).
# - Register 10 is $FF ($03D3), so the line handler at $0222 (register 8 = 0) does not run
#   on a Master System.
# - $0100-$0111 is the end of the state table at $00C1 and a word table; the scanner reaches
#   it through the pointer stored at $519C, and the LD (BC),A rows there are data.
# - The RETs at $1B8D, $1B8F, $1BB8, $3260, $3262 and $328F return past their caller's inline
#   bytes (EX (SP),HL adds to the return address); the code they return to is on the static paths.
# - The FM driver in bank 15 writes ports $F0-$F2 with no FM test; its sites are patched like
#   the rest.
name Dead Angle
cart E2F7193E
hz any		; No-Intro regions USA, Europe, Brazil
vector 00 io
start 0003
asm 00306 4   ; LD A,$00; OUT ($BF),A: the sprite table upload ($0306-$032C) as one far call
    rst $00
    db far_io, pg_sat, ent_sat
endasm
asm 0030A 1   ; LD A,$7F: the RET after the far call
    ret
endasm
asm 00C70 6   ; LD BC,$0100; CALL $022D: the game-over screen's name table rows as one far call
    rst $00
    db far_io, pg_ntrow, ent_ntrow
    nop
    nop
endasm
asm 01778 5   ; LD B,$0E; LD A,($C0A4): the foreground's wait for state 6, one tile run a pass
    rst $00
    db far_io, pg_tiles, ent_tiles
    nop
endasm
asm 01BCF 7   ; LD HL,$D000; CALL $2294; LD B,$00: state 6's tile writes ($1BCF-$1BF4) as one far call
    rst $00
    db far_io, pg_tiles6, ent_tiles6
    jp $1bf5
endasm
asm 01C13 6   ; LD HL,$D820; CALL $2294: state 7's tile writes as one far call
    rst $00
    db far_io, pg_tiles7, ent_tiles7
endasm
asm 01C2E 7   ; XOR A; OUT ($BF),A; LD A,$78; OUT ($BF),A: the name table upload ($1C2E-$224D) as one far call
    rst $00
    db far_io, pg_names, ent_names
    jp $224e
endasm
asm 028EC 5   ; LD HL,($C316); LD C,$BE: the outline tile writes ($28EC-$3072) as a far call and RET
    rst $00
    db far_io, pg_outline, ent_outline
    ret
endasm
page 0 outline names sat tiles6 tiles7 tiles ntrow
; The player's outline: 240 bytes from ($C316) (bank 9 in slot 2) as bit plane 0 of 30 tiles,
; planes 1-3 zero, as $28EC-$3072 writes them after the game has set the VDP address ($1C40).
; The bytes are expanded into buf and written with four OTIRs through the runtime, its block
; path: the game's OUTI and OUT ($BE),A in turn trap one by one, about 500,000 cycles a call.
; Registers as the game's code leaves them: HL past the source, B = $10, C = $BE, A = 0.
outline:
    push de
    ld hl,($c316)
    ld de,buf
    ld b,240
.x: ldi                 ; plane 0 from the source (slot 2, outside this page)
    inc bc              ; LDI counted BC down: keep B as the loop count
    xor a
    ld (de),a
    inc de
    ld (de),a
    inc de
    ld (de),a
    inc de
    djnz .x
    push hl
    ld hl,buf
    ld c,$be
    ld b,240
    rst $00
    db $b3              ; OTIR
    ld b,240
    rst $00
    db $b3
    ld b,240
    rst $00
    db $b3
    ld b,240
    rst $00
    db $b3
    pop hl
    pop de
    ld bc,$10be
    xor a
    ret
;
; State 8: the name table, 1536 bytes from $C800 to VRAM $3800, as $1C2E-$224D writes it.
; The game's unrolled OUTIs took more than a frame through the runtime, so the new table
; showed from the middle of a picture. Two jt_vwrite calls in the fast form (whole entries in
; one row and one column group): columns 0-7 and 8-31 of the 24 rows; they end before the
; next picture. Registers as the game's code leaves them: HL = $CE00, BC = $00BE, A = $78.
names:
    push ix
    push iy
    push de
    ld hl,$c800
    ld de,$3800
    ld bc,$1018         ; 16 bytes (columns 0-7) in each of 24 rows
    ld ix,64
    ld iy,64
    xor a
    call jt_vwrite
    ld hl,$c810
    ld de,$3810
    ld bc,$3018         ; 48 bytes (columns 8-31) in each of 24 rows
    xor a
    call jt_vwrite
    pop de
    pop iy
    pop ix
    ld hl,$ce00
    ld bc,$00be
    ld a,$78
    ret
;
; Every frame: the sprite table, 64 bytes from $C100 to VRAM $3F00 and 128 bytes from $C180
; to $3F80, as $0306-$032C writes it. Registers as the game's code leaves them:
; HL = $C200, BC = $00BE, A = $7F.
sat:
    push ix
    push iy
    push de
    ld hl,$c100
    ld de,$3f00
    ld bc,$4001         ; one run of 64 bytes
    ld ix,64
    ld iy,64
    xor a
    call jt_vwrite
    ld hl,$c180
    ld de,$3f80
    ld bc,$8001         ; one run of 128 bytes
    ld ix,128
    ld iy,128
    xor a
    call jt_vwrite
    pop de
    pop iy
    pop ix
    ld hl,$c200
    ld bc,$00be
    ld a,$7f
    ret
;
; The game-over screen ($0C44): 256 bytes of name table from HL (a row block of the copy at
; $C800) to VRAM DE (a row block at $3800, with the write code). The game's $022D sets the
; address with RST $08, which turns interrupts on, and writes the bytes with OUTI. On a Master
; System the copy ends long before the frame interrupt; through the runtime it ran into it, the
; interrupt's sprite table write moved the VDP address, and the last 40 bytes of every block
; went to VRAM $0000 (dashes across the screen, the top rows blue). jt_vwrite writes the block
; with interrupts off. Registers as $022D leaves them: HL past the source, BC = $00BE, A = 0,
; Z set; DE kept. Interrupts stay as the caller had them (off; $0C76 turns them on).
ntrow:
    ld (gsp),sp
    ld sp,stk
    push ix
    push iy
    push hl
    ld bc,$0001         ; one run of 256 bytes
    ld ix,256
    ld iy,256
    xor a
    call jt_vwrite
    pop hl
    inc h               ; HL past the 256 bytes
    pop iy
    pop ix
    ld sp,(gsp)
    ld bc,$00be
    xor a
    ret
;
; States 6 and 7: the background tiles that the game draws in RAM, 2880 bytes from $D000 to
; the tile set that is not shown ($0020 when bit 0 of $C08E is set, else $0B60). The game
; writes 2080 of them in state 6 ($1BCF-$1BF4) and the other 800 in state 7 (the call of
; $2294 at $1C16). Through the runtime each 512 tile bytes are converted in the handler that
; writes them, and the sprite work of each vertical blank takes up to about 200,000 cycles in
; play: state 6 took more than a frame, the foreground missed its wait at $002C for state 7,
; and the hit flash ($C066, counted down and the palette restored only in passes where the
; foreground waits) stayed white for a whole game step. No split of the bytes between the
; two states keeps both inside their frames in busy scenes.
; So the foreground writes them while it waits for state 6 ($1778-$1793, after the drawing of
; $32D2 has stepped $C08E and filled $D000-$DB3F): tiles, one run of up to 256 bytes each
; pass of the loop. States 6 and 7 write what is left, up to byte 1536 and to the end.
; up_off counts the bytes written for the step whose $C08E value is up_tag; a step with
; another value starts at 0, and state 7 ends a step (up_base = 0).
;
; tiles: the far call at $1778. Interrupts off for the run (on the page's stack), then the
; game's state back. Returns as the game's two instructions: B = $0E, A = ($C0A4); keeps C,
; DE, HL, IX and IY.
tiles:
    ld a,i              ; P/V = IFF2
    di
    ld a,$fb            ; EI
    jp pe,.on
    xor a               ; NOP
.on:
    ld (.ei),a
    ld (gsp),sp
    ld sp,stk
    push hl
    push de
    push bc
    call wr_chk
    ld hl,(up_off)
    ld de,256
    add hl,de
    ex de,hl            ; DE = up_off + 256
    ld hl,2880
    or a
    sbc hl,de
    jr nc,.t
    ld de,2880
.t:
    call wr_lp
    pop bc
    pop de
    pop hl
    ld sp,(gsp)
    ld b,$0e
    ld a,($c0a4)
.ei:
    nop                 ; EI when the game had interrupts on
    ret
;
; tiles6 and tiles7: the far calls at $1BCF and $1C13, in the interrupt handler. Registers as
; the game's code leaves them: C = $BE; B = 0 after state 6 (HL is loaded again at $1BF5);
; HL = $DB40 and B - 32 after state 7. A and DE kept.
tiles6:
    ld (gsp),sp
    ld sp,stk
    push af
    push de
    call wr_chk
    ld de,1536
    call wr_lp
    pop de
    pop af
    ld sp,(gsp)
    ld bc,$00be
    ret
tiles7:
    ld (gsp),sp
    ld sp,stk
    push af
    push de
    ld a,b
    sub 32
    push af
    call wr_chk
    ld de,2880
    call wr_lp
    ld hl,0
    ld (up_base),hl     ; the step is written
    pop af
    ld b,a
    pop de
    pop af
    ld sp,(gsp)
    ld hl,$db40
    ld c,$be
    ret
;
; wr_chk: start the count again when $C08E is not the value of the bytes counted, or no step
; is open, and take the tile set from its bit 0.
wr_chk:
    ld hl,(up_base)
    ld a,h
    or l
    ld a,($c08e)
    jr z,.new
    ld hl,up_tag
    cp (hl)
    ret z
.new:
    ld (up_tag),a
    ld hl,0
    ld (up_off),hl
    rrca
    ld hl,$4000+$0020   ; VRAM write address of the set
    jr c,.b
    ld hl,$4000+$0b60
.b:
    ld (up_base),hl
    ret
;
; wr_lp: write the bytes from up_off up to byte DE, with the VDP address set for each run of
; up to 256 bytes (one OTIR).
wr_lp:
    ld hl,(up_off)
    ld a,l
    sub e
    ld a,h
    sbc a,d
    ret nc
    push de
    ex de,hl            ; DE = up_off
    ld hl,(up_base)
    add hl,de
    ld c,$bf
    ld a,l
    rst $00
    db $79              ; OUT (C),A: the VDP address, low byte
    ld a,h
    rst $00
    db $79              ; high byte with the write code
    pop hl
    push hl
    or a
    sbc hl,de           ; bytes left before DE
    ld b,0              ; 256
    ld a,h
    or a
    jr nz,.n
    ld b,l
.n:
    ld hl,$d000
    add hl,de
    ld c,$be
    rst $00
    db $b3              ; OTIR: B bytes, 256 for 0
    ld de,-$d000
    add hl,de
    ld (up_off),hl
    pop de
    jr wr_lp
up_off:
    dw 0
up_base:
    dw 0
up_tag:
    db 0
gsp:
    dw 0
    ds 96
stk:
buf:
    ds 960
endpage
site 00011   ; OUT ($BF),A
site 00014   ; OUT ($BF),A
site 00113   ; IN A,($BF)
site 00119   ; IN A,($DD)
site 00194   ; IN A,($DD)
site 001A4   ; OUT ($BF),A
site 001A7   ; OUT ($BF),A
site 001AC   ; OUTI
site 001BA   ; OUT ($BF),A
site 001BE   ; OUT ($BF),A
site 001C5   ; OUT (C),A
site 001D8   ; OUT ($BF),A
site 001DC   ; OUT ($BF),A
site 001E1   ; OUT ($BE),A
site 00223   ; OUT ($BF),A
site 00227   ; OUT ($BF),A
site 00237   ; OUTI
site 00254   ; OUT ($BE),A
site 002B8   ; OUT ($BE),A
site 002BD   ; OUT ($BE),A
site 002C8   ; OUTI
site 002CE   ; OUT (C),A
site 002DA   ; OUTI
site 002E0   ; OUT (C),A
site 002F5   ; OUTI
site 00330   ; IN A,($DC)
site 00338   ; IN A,($DC)
site 0033D   ; IN A,($DD)
site 00352   ; OTIR
site 00C7E   ; OUT ($BF),A
site 00C82   ; OUT ($BF),A
site 00C91   ; OUT ($BF),A
site 00C95   ; OUT ($BF),A
site 014F2   ; OUT ($BE),A
site 014F9   ; OUT ($BE),A
site 01BBF   ; OUT ($BF),A
site 01BC3   ; OUT ($BF),A
site 01BC9   ; OUT ($BF),A
site 01BCD   ; OUT ($BF),A
site 01C03   ; OUT ($BF),A
site 01C07   ; OUT ($BF),A
site 01C0D   ; OUT ($BF),A
site 01C11   ; OUT ($BF),A
site 02296   ; OUTI
site 02298   ; OUTI
site 0229A   ; OUTI
site 0229C   ; OUTI
site 0229E   ; OUTI
site 022A0   ; OUTI
site 022A2   ; OUTI
site 022A4   ; OUTI
site 022A6   ; OUTI
site 022A8   ; OUTI
site 022AA   ; OUTI
site 022AC   ; OUTI
site 022AE   ; OUTI
site 022B0   ; OUTI
site 022B2   ; OUTI
site 022B4   ; OUTI
site 022B6   ; OUTI
site 022B8   ; OUTI
site 022BA   ; OUTI
site 022BC   ; OUTI
site 022BE   ; OUTI
site 022C0   ; OUTI
site 022C2   ; OUTI
site 022C4   ; OUTI
site 022C6   ; OUTI
site 022C8   ; OUTI
site 022CA   ; OUTI
site 022CC   ; OUTI
site 022CE   ; OUTI
site 022D0   ; OUTI
site 022D2   ; OUTI
site 022D4   ; OUTI
site 022D6   ; OUTI
site 022D8   ; OUTI
site 022DA   ; OUTI
site 022DC   ; OUTI
site 022DE   ; OUTI
site 022E0   ; OUTI
site 022E2   ; OUTI
site 022E4   ; OUTI
site 022E6   ; OUTI
site 022E8   ; OUTI
site 022EA   ; OUTI
site 022EC   ; OUTI
site 022EE   ; OUTI
site 022F0   ; OUTI
site 022F2   ; OUTI
site 022F4   ; OUTI
site 022F6   ; OUTI
site 022F8   ; OUTI
site 022FA   ; OUTI
site 022FC   ; OUTI
site 022FE   ; OUTI
site 02300   ; OUTI
site 02302   ; OUTI
site 02304   ; OUTI
site 02306   ; OUTI
site 02308   ; OUTI
site 0230A   ; OUTI
site 0230C   ; OUTI
site 0230E   ; OUTI
site 02310   ; OUTI
site 02312   ; OUTI
site 02314   ; OUTI
site 02316   ; OUTI
site 02318   ; OUTI
site 0231A   ; OUTI
site 0231C   ; OUTI
site 0231E   ; OUTI
site 02320   ; OUTI
site 02322   ; OUTI
site 02324   ; OUTI
site 02326   ; OUTI
site 02328   ; OUTI
site 0232A   ; OUTI
site 0232C   ; OUTI
site 0232E   ; OUTI
site 02330   ; OUTI
site 02332   ; OUTI
site 02334   ; OUTI
site 02336   ; OUTI
site 02338   ; OUTI
site 0233A   ; OUTI
site 0233C   ; OUTI
site 0233E   ; OUTI
site 02340   ; OUTI
site 02342   ; OUTI
site 02344   ; OUTI
site 02346   ; OUTI
site 02348   ; OUTI
site 0234A   ; OUTI
site 0234C   ; OUTI
site 0234E   ; OUTI
site 02350   ; OUTI
site 02352   ; OUTI
site 02354   ; OUTI
site 02356   ; OUTI
site 02358   ; OUTI
site 0235A   ; OUTI
site 0235C   ; OUTI
site 0235E   ; OUTI
site 02360   ; OUTI
site 02362   ; OUTI
site 02364   ; OUTI
site 02366   ; OUTI
site 02368   ; OUTI
site 0236A   ; OUTI
site 0236C   ; OUTI
site 0236E   ; OUTI
site 02370   ; OUTI
site 02372   ; OUTI
site 02374   ; OUTI
site 02376   ; OUTI
site 02378   ; OUTI
site 0237A   ; OUTI
site 0237C   ; OUTI
site 0237E   ; OUTI
site 02380   ; OUTI
site 02382   ; OUTI
site 02384   ; OUTI
site 02386   ; OUTI
site 02388   ; OUTI
site 0238A   ; OUTI
site 0238C   ; OUTI
site 0238E   ; OUTI
site 02390   ; OUTI
site 02392   ; OUTI
site 02394   ; OUTI
site 02396   ; OUTI
site 02398   ; OUTI
site 0239A   ; OUTI
site 0239C   ; OUTI
site 0239E   ; OUTI
site 023A0   ; OUTI
site 023A2   ; OUTI
site 023A4   ; OUTI
site 023A6   ; OUTI
site 023A8   ; OUTI
site 023AA   ; OUTI
site 023AC   ; OUTI
site 023AE   ; OUTI
site 023B0   ; OUTI
site 023B2   ; OUTI
site 023B4   ; OUTI
site 023B6   ; OUTI
site 023B8   ; OUTI
site 023BA   ; OUTI
site 023BC   ; OUTI
site 023BE   ; OUTI
site 023C0   ; OUTI
site 023C2   ; OUTI
site 023C4   ; OUTI
site 023C6   ; OUTI
site 023C8   ; OUTI
site 023CA   ; OUTI
site 023CC   ; OUTI
site 023CE   ; OUTI
site 023D0   ; OUTI
site 023D2   ; OUTI
site 023D4   ; OUTI
site 023D6   ; OUTI
site 023D8   ; OUTI
site 023DA   ; OUTI
site 023DC   ; OUTI
site 023DE   ; OUTI
site 023E0   ; OUTI
site 023E2   ; OUTI
site 023E4   ; OUTI
site 023E6   ; OUTI
site 023E8   ; OUTI
site 023EA   ; OUTI
site 023EC   ; OUTI
site 023EE   ; OUTI
site 023F0   ; OUTI
site 023F2   ; OUTI
site 023F4   ; OUTI
site 023F6   ; OUTI
site 023F8   ; OUTI
site 023FA   ; OUTI
site 023FC   ; OUTI
site 023FE   ; OUTI
site 02400   ; OUTI
site 02402   ; OUTI
site 02404   ; OUTI
site 02406   ; OUTI
site 02408   ; OUTI
site 0240A   ; OUTI
site 0240C   ; OUTI
site 0240E   ; OUTI
site 02410   ; OUTI
site 02412   ; OUTI
site 02414   ; OUTI
site 02416   ; OUTI
site 02418   ; OUTI
site 0241A   ; OUTI
site 0241C   ; OUTI
site 0241E   ; OUTI
site 02420   ; OUTI
site 02422   ; OUTI
site 02424   ; OUTI
site 02426   ; OUTI
site 02428   ; OUTI
site 0242A   ; OUTI
site 0242C   ; OUTI
site 0242E   ; OUTI
site 02430   ; OUTI
site 02432   ; OUTI
site 02434   ; OUTI
site 02436   ; OUTI
site 02438   ; OUTI
site 0243A   ; OUTI
site 0243C   ; OUTI
site 0243E   ; OUTI
site 02440   ; OUTI
site 02442   ; OUTI
site 02444   ; OUTI
site 02446   ; OUTI
site 02448   ; OUTI
site 0244A   ; OUTI
site 0244C   ; OUTI
site 0244E   ; OUTI
site 02450   ; OUTI
site 02452   ; OUTI
site 02454   ; OUTI
site 02456   ; OUTI
site 02458   ; OUTI
site 0245A   ; OUTI
site 0245C   ; OUTI
site 0245E   ; OUTI
site 02460   ; OUTI
site 02462   ; OUTI
site 02464   ; OUTI
site 02466   ; OUTI
site 02468   ; OUTI
site 0246A   ; OUTI
site 0246C   ; OUTI
site 0246E   ; OUTI
site 02470   ; OUTI
site 02472   ; OUTI
site 02474   ; OUTI
site 02476   ; OUTI
site 02478   ; OUTI
site 0247A   ; OUTI
site 0247C   ; OUTI
site 0247E   ; OUTI
site 02480   ; OUTI
site 02482   ; OUTI
site 02484   ; OUTI
site 02486   ; OUTI
site 02488   ; OUTI
site 0248A   ; OUTI
site 0248C   ; OUTI
site 0248E   ; OUTI
site 02490   ; OUTI
site 02492   ; OUTI
site 02494   ; OUTI
site 02496   ; OUTI
site 02498   ; OUTI
site 0249A   ; OUTI
site 0249C   ; OUTI
site 0249E   ; OUTI
site 024A0   ; OUTI
site 024A2   ; OUTI
site 024A4   ; OUTI
site 024A6   ; OUTI
site 024A8   ; OUTI
site 024AA   ; OUTI
site 024AC   ; OUTI
site 024AE   ; OUTI
site 024B0   ; OUTI
site 024B2   ; OUTI
site 024B4   ; OUTI
site 024B6   ; OUTI
site 024B8   ; OUTI
site 024BA   ; OUTI
site 024BC   ; OUTI
site 024BE   ; OUTI
site 024C0   ; OUTI
site 024C2   ; OUTI
site 024C4   ; OUTI
site 024C6   ; OUTI
site 024C8   ; OUTI
site 024CA   ; OUTI
site 024CC   ; OUTI
site 024CE   ; OUTI
site 024D0   ; OUTI
site 024D2   ; OUTI
site 024D4   ; OUTI
site 024D6   ; OUTI
site 024D8   ; OUTI
site 024DA   ; OUTI
site 024DC   ; OUTI
site 024DE   ; OUTI
site 024E0   ; OUTI
site 024E2   ; OUTI
site 024E4   ; OUTI
site 024E6   ; OUTI
site 024E8   ; OUTI
site 024EA   ; OUTI
site 024EC   ; OUTI
site 024EE   ; OUTI
site 024F0   ; OUTI
site 024F2   ; OUTI
site 024F4   ; OUTI
site 024F6   ; OUTI
site 024F8   ; OUTI
site 024FA   ; OUTI
site 024FC   ; OUTI
site 024FE   ; OUTI
site 02500   ; OUTI
site 02502   ; OUTI
site 02504   ; OUTI
site 02506   ; OUTI
site 02508   ; OUTI
site 0250A   ; OUTI
site 0250C   ; OUTI
site 0250E   ; OUTI
site 02510   ; OUTI
site 02512   ; OUTI
site 02514   ; OUTI
site 02516   ; OUTI
site 02518   ; OUTI
site 0251A   ; OUTI
site 0251C   ; OUTI
site 0251E   ; OUTI
site 02520   ; OUTI
site 02522   ; OUTI
site 02524   ; OUTI
site 02526   ; OUTI
site 02528   ; OUTI
site 0252A   ; OUTI
site 0252C   ; OUTI
site 0252E   ; OUTI
site 02530   ; OUTI
site 02532   ; OUTI
site 02534   ; OUTI
site 02536   ; OUTI
site 02538   ; OUTI
site 0253A   ; OUTI
site 0253C   ; OUTI
site 0253E   ; OUTI
site 02540   ; OUTI
site 02542   ; OUTI
site 02544   ; OUTI
site 02546   ; OUTI
site 02548   ; OUTI
site 0254A   ; OUTI
site 0254C   ; OUTI
site 0254E   ; OUTI
site 02550   ; OUTI
site 02552   ; OUTI
site 02554   ; OUTI
site 02556   ; OUTI
site 02558   ; OUTI
site 0255A   ; OUTI
site 0255C   ; OUTI
site 0255E   ; OUTI
site 02560   ; OUTI
site 02562   ; OUTI
site 02564   ; OUTI
site 02566   ; OUTI
site 02568   ; OUTI
site 0256A   ; OUTI
site 0256C   ; OUTI
site 0256E   ; OUTI
site 02570   ; OUTI
site 02572   ; OUTI
site 02574   ; OUTI
site 02576   ; OUTI
site 02578   ; OUTI
site 0257A   ; OUTI
site 0257C   ; OUTI
site 0257E   ; OUTI
site 02580   ; OUTI
site 02582   ; OUTI
site 02584   ; OUTI
site 02586   ; OUTI
site 02588   ; OUTI
site 0258A   ; OUTI
site 0258C   ; OUTI
site 0258E   ; OUTI
site 02590   ; OUTI
site 02592   ; OUTI
site 02594   ; OUTI
site 02596   ; OUTI
site 02598   ; OUTI
site 0259A   ; OUTI
site 0259C   ; OUTI
site 0259E   ; OUTI
site 025A0   ; OUTI
site 025A2   ; OUTI
site 025A4   ; OUTI
site 025A6   ; OUTI
site 025A8   ; OUTI
site 025AA   ; OUTI
site 025AC   ; OUTI
site 025AE   ; OUTI
site 025B0   ; OUTI
site 025B2   ; OUTI
site 025B4   ; OUTI
site 025B6   ; OUTI
site 025B8   ; OUTI
site 025BA   ; OUTI
site 025BC   ; OUTI
site 025BE   ; OUTI
site 025C0   ; OUTI
site 025C2   ; OUTI
site 025C4   ; OUTI
site 025C6   ; OUTI
site 025C8   ; OUTI
site 025CA   ; OUTI
site 025CC   ; OUTI
site 025CE   ; OUTI
site 025D0   ; OUTI
site 025D2   ; OUTI
site 025D4   ; OUTI
site 025D6   ; OUTI
site 025D8   ; OUTI
site 025DA   ; OUTI
site 025DC   ; OUTI
site 025DE   ; OUTI
site 025E0   ; OUTI
site 025E2   ; OUTI
site 025E4   ; OUTI
site 025E6   ; OUTI
site 025E8   ; OUTI
site 025EA   ; OUTI
site 025EC   ; OUTI
site 025EE   ; OUTI
site 025F0   ; OUTI
site 025F2   ; OUTI
site 025F4   ; OUTI
site 025F6   ; OUTI
site 025F8   ; OUTI
site 025FA   ; OUTI
site 025FC   ; OUTI
site 025FE   ; OUTI
site 02600   ; OUTI
site 02602   ; OUTI
site 02604   ; OUTI
site 02606   ; OUTI
site 02608   ; OUTI
site 0260A   ; OUTI
site 0260C   ; OUTI
site 0260E   ; OUTI
site 02610   ; OUTI
site 02612   ; OUTI
site 02614   ; OUTI
site 02616   ; OUTI
site 02618   ; OUTI
site 0261A   ; OUTI
site 0261C   ; OUTI
site 0261E   ; OUTI
site 02620   ; OUTI
site 02622   ; OUTI
site 02624   ; OUTI
site 02626   ; OUTI
site 02628   ; OUTI
site 0262A   ; OUTI
site 0262C   ; OUTI
site 0262E   ; OUTI
site 02630   ; OUTI
site 02632   ; OUTI
site 02634   ; OUTI
site 02636   ; OUTI
site 02638   ; OUTI
site 0263A   ; OUTI
site 0263C   ; OUTI
site 0263E   ; OUTI
site 02640   ; OUTI
site 02642   ; OUTI
site 02644   ; OUTI
site 02646   ; OUTI
site 02648   ; OUTI
site 0264A   ; OUTI
site 0264C   ; OUTI
site 0264E   ; OUTI
site 02650   ; OUTI
site 02652   ; OUTI
site 02654   ; OUTI
site 02656   ; OUTI
site 02658   ; OUTI
site 0265A   ; OUTI
site 0265C   ; OUTI
site 0265E   ; OUTI
site 02660   ; OUTI
site 02662   ; OUTI
site 02664   ; OUTI
site 02666   ; OUTI
site 02668   ; OUTI
site 0266A   ; OUTI
site 0266C   ; OUTI
site 0266E   ; OUTI
site 02670   ; OUTI
site 02672   ; OUTI
site 02674   ; OUTI
site 02676   ; OUTI
site 02678   ; OUTI
site 0267A   ; OUTI
site 0267C   ; OUTI
site 0267E   ; OUTI
site 02680   ; OUTI
site 02682   ; OUTI
site 02684   ; OUTI
site 02686   ; OUTI
site 02688   ; OUTI
site 0268A   ; OUTI
site 0268C   ; OUTI
site 0268E   ; OUTI
site 02690   ; OUTI
site 02692   ; OUTI
site 02694   ; OUTI
site 02696   ; OUTI
site 02698   ; OUTI
site 0269A   ; OUTI
site 0269C   ; OUTI
site 0269E   ; OUTI
site 026A0   ; OUTI
site 026A2   ; OUTI
site 026A4   ; OUTI
site 026A6   ; OUTI
site 026A8   ; OUTI
site 026AA   ; OUTI
site 026AC   ; OUTI
site 026AE   ; OUTI
site 026B0   ; OUTI
site 026B2   ; OUTI
site 026B4   ; OUTI
site 026B6   ; OUTI
site 026B8   ; OUTI
site 026BA   ; OUTI
site 026BC   ; OUTI
site 026BE   ; OUTI
site 026C0   ; OUTI
site 026C2   ; OUTI
site 026C4   ; OUTI
site 026C6   ; OUTI
site 026C8   ; OUTI
site 026CA   ; OUTI
site 026CC   ; OUTI
site 026CE   ; OUTI
site 026D0   ; OUTI
site 026D2   ; OUTI
site 026D4   ; OUTI
site 026D6   ; OUTI
site 026D8   ; OUTI
site 026DA   ; OUTI
site 026DC   ; OUTI
site 026DE   ; OUTI
site 026E0   ; OUTI
site 026E2   ; OUTI
site 026E4   ; OUTI
site 026E6   ; OUTI
site 026E8   ; OUTI
site 026EA   ; OUTI
site 026EC   ; OUTI
site 026EE   ; OUTI
site 026F0   ; OUTI
site 026F2   ; OUTI
site 026F4   ; OUTI
site 026F6   ; OUTI
site 026F8   ; OUTI
site 026FA   ; OUTI
site 026FC   ; OUTI
site 026FE   ; OUTI
site 02700   ; OUTI
site 02702   ; OUTI
site 02704   ; OUTI
site 02706   ; OUTI
site 02708   ; OUTI
site 0270A   ; OUTI
site 0270C   ; OUTI
site 0270E   ; OUTI
site 02710   ; OUTI
site 02712   ; OUTI
site 02714   ; OUTI
site 02716   ; OUTI
site 02718   ; OUTI
site 0271A   ; OUTI
site 0271C   ; OUTI
site 0271E   ; OUTI
site 02720   ; OUTI
site 02722   ; OUTI
site 02724   ; OUTI
site 02726   ; OUTI
site 02728   ; OUTI
site 0272A   ; OUTI
site 0272C   ; OUTI
site 0272E   ; OUTI
site 02730   ; OUTI
site 02732   ; OUTI
site 02734   ; OUTI
site 02736   ; OUTI
site 02738   ; OUTI
site 0273A   ; OUTI
site 0273C   ; OUTI
site 0273E   ; OUTI
site 02740   ; OUTI
site 02742   ; OUTI
site 02744   ; OUTI
site 02746   ; OUTI
site 02748   ; OUTI
site 0274A   ; OUTI
site 0274C   ; OUTI
site 0274E   ; OUTI
site 02750   ; OUTI
site 02752   ; OUTI
site 02754   ; OUTI
site 02756   ; OUTI
site 02758   ; OUTI
site 0275A   ; OUTI
site 0275C   ; OUTI
site 0275E   ; OUTI
site 02760   ; OUTI
site 02762   ; OUTI
site 02764   ; OUTI
site 02766   ; OUTI
site 02768   ; OUTI
site 0276A   ; OUTI
site 0276C   ; OUTI
site 0276E   ; OUTI
site 02770   ; OUTI
site 02772   ; OUTI
site 02774   ; OUTI
site 02776   ; OUTI
site 02778   ; OUTI
site 0277A   ; OUTI
site 0277C   ; OUTI
site 0277E   ; OUTI
site 02780   ; OUTI
site 02782   ; OUTI
site 02784   ; OUTI
site 02786   ; OUTI
site 02788   ; OUTI
site 0278A   ; OUTI
site 0278C   ; OUTI
site 0278E   ; OUTI
site 02790   ; OUTI
site 02792   ; OUTI
site 02794   ; OUTI
site 02796   ; OUTI
site 02798   ; OUTI
site 0279A   ; OUTI
site 0279C   ; OUTI
site 0279E   ; OUTI
site 027A0   ; OUTI
site 027A2   ; OUTI
site 027A4   ; OUTI
site 027A6   ; OUTI
site 027A8   ; OUTI
site 027AA   ; OUTI
site 027AC   ; OUTI
site 027AE   ; OUTI
site 027B0   ; OUTI
site 027B2   ; OUTI
site 027B4   ; OUTI
site 027B6   ; OUTI
site 027B8   ; OUTI
site 027BA   ; OUTI
site 027BC   ; OUTI
site 027BE   ; OUTI
site 027C0   ; OUTI
site 027C2   ; OUTI
site 027C4   ; OUTI
site 027C6   ; OUTI
site 027C8   ; OUTI
site 027CA   ; OUTI
site 027CC   ; OUTI
site 027CE   ; OUTI
site 027D0   ; OUTI
site 027D2   ; OUTI
site 027D4   ; OUTI
site 027D6   ; OUTI
site 027D8   ; OUTI
site 027DA   ; OUTI
site 027DC   ; OUTI
site 027DE   ; OUTI
site 027E0   ; OUTI
site 027E2   ; OUTI
site 027E4   ; OUTI
site 027E6   ; OUTI
site 027E8   ; OUTI
site 027EA   ; OUTI
site 027EC   ; OUTI
site 027EE   ; OUTI
site 027F0   ; OUTI
site 027F2   ; OUTI
site 027F4   ; OUTI
site 027F6   ; OUTI
site 027F8   ; OUTI
site 027FA   ; OUTI
site 027FC   ; OUTI
site 027FE   ; OUTI
site 02800   ; OUTI
site 02802   ; OUTI
site 02804   ; OUTI
site 02806   ; OUTI
site 02808   ; OUTI
site 0280A   ; OUTI
site 0280C   ; OUTI
site 0280E   ; OUTI
site 02810   ; OUTI
site 02812   ; OUTI
site 02814   ; OUTI
site 02816   ; OUTI
site 02818   ; OUTI
site 0281A   ; OUTI
site 0281C   ; OUTI
site 0281E   ; OUTI
site 02820   ; OUTI
site 02822   ; OUTI
site 02824   ; OUTI
site 02826   ; OUTI
site 02828   ; OUTI
site 0282A   ; OUTI
site 0282C   ; OUTI
site 0282E   ; OUTI
site 02830   ; OUTI
site 02832   ; OUTI
site 02834   ; OUTI
site 02836   ; OUTI
site 02838   ; OUTI
site 0283A   ; OUTI
site 0283C   ; OUTI
site 0283E   ; OUTI
site 02840   ; OUTI
site 02842   ; OUTI
site 02844   ; OUTI
site 02846   ; OUTI
site 02848   ; OUTI
site 0284A   ; OUTI
site 0284C   ; OUTI
site 0284E   ; OUTI
site 02850   ; OUTI
site 02852   ; OUTI
site 02854   ; OUTI
site 02856   ; OUTI
site 02858   ; OUTI
site 0285A   ; OUTI
site 0285C   ; OUTI
site 0285E   ; OUTI
site 02860   ; OUTI
site 02862   ; OUTI
site 02864   ; OUTI
site 02866   ; OUTI
site 02868   ; OUTI
site 0286A   ; OUTI
site 0286C   ; OUTI
site 0286E   ; OUTI
site 02870   ; OUTI
site 02872   ; OUTI
site 02874   ; OUTI
site 02876   ; OUTI
site 02878   ; OUTI
site 0287A   ; OUTI
site 0287C   ; OUTI
site 0287E   ; OUTI
site 02880   ; OUTI
site 02882   ; OUTI
site 02884   ; OUTI
site 02886   ; OUTI
site 02888   ; OUTI
site 0288A   ; OUTI
site 0288C   ; OUTI
site 0288E   ; OUTI
site 02890   ; OUTI
site 02892   ; OUTI
site 02894   ; OUTI
site 02896   ; OUTI
site 02898   ; OUTI
site 0289A   ; OUTI
site 0289C   ; OUTI
site 0289E   ; OUTI
site 028A0   ; OUTI
site 028A2   ; OUTI
site 028A4   ; OUTI
site 028A6   ; OUTI
site 028A8   ; OUTI
site 028AA   ; OUTI
site 028AC   ; OUTI
site 028AE   ; OUTI
site 028B0   ; OUTI
site 028B2   ; OUTI
site 028B4   ; OUTI
site 028B6   ; OUTI
site 028B8   ; OUTI
site 028BA   ; OUTI
site 028BC   ; OUTI
site 028BE   ; OUTI
site 028C0   ; OUTI
site 028C2   ; OUTI
site 028C4   ; OUTI
site 028C6   ; OUTI
site 028C8   ; OUTI
site 028CA   ; OUTI
site 028CC   ; OUTI
site 028CE   ; OUTI
site 028D0   ; OUTI
site 028D2   ; OUTI
site 028D4   ; OUTI
site 028E6   ; OUT ($BF),A
site 028EA   ; OUT ($BF),A
site 03082   ; OUT ($BF),A
site 03086   ; OUT ($BF),A
site 030A5   ; OUT ($BF),A
site 030A9   ; OUT ($BF),A
site 030CE   ; OUT ($BF),A
site 030D2   ; OUT ($BF),A
site 030E8   ; OUT ($BE),A
site 030EC   ; OUT ($BE),A
site 030F0   ; OUT ($BE),A
site 030F4   ; OUT ($BE),A
site 03109   ; OUT ($BF),A
site 0310D   ; OUT ($BF),A
site 03115   ; OUTI
site 062C0   ; IN L,(C)
site 062C4   ; IN H,(C)
site 3C101   ; OUT ($F0),A
site 3C10A   ; OUT ($F1),A
site 3C123   ; OUT ($7F),A
site 3C133   ; OUT (C),D
site 3C139   ; OUT ($F1),A
site 3C16C   ; OTIR
site 3C17A   ; OTIR
site 3C184   ; OUT ($F0),A
site 3C18A   ; OUT ($F1),A
site 3C1A2   ; OUTI
site 3C1A8   ; OUTI
site 3C298   ; OUT ($7F),A
site 3C29C   ; OUT ($7F),A
site 3C2C4   ; OUT ($7F),A
site 3C2C8   ; OUT ($7F),A
site 3C2CC   ; OUT ($7F),A
site 3C2CF   ; OUT ($7F),A
site 3C338   ; OUT ($F0),A
site 3C33F   ; OUT ($F1),A
site 3C347   ; OUT ($F0),A
site 3C34D   ; OUT ($F1),A
site 3C440   ; OUT ($F0),A
site 3C44A   ; OUT (C),L
site 3C453   ; OUT ($F0),A
site 3C46E   ; OUT (C),H
site 3C476   ; OUT ($F0),A
site 3C484   ; OUT ($F1),A
site 3C490   ; OUT ($F0),A
site 3C499   ; OUT ($F1),A
site 3C66A   ; OUT ($7F),A
site 3C6EB   ; OUT ($7F),A
site 3C712   ; OUT ($7F),A
site 3C717   ; OUT ($7F),A
site 3C743   ; OUT ($F0),A
site 3C751   ; OUT ($F1),A
site 3C762   ; OUT ($F0),A
site 3C7F6   ; OUTI
site 3C7F8   ; OUTI
site 3C7FA   ; OUTI
site 3C7FC   ; OUTI
site 3C7FE   ; OUTI
site 3C800   ; OUTI
site 3C802   ; OUTI
site 3C804   ; OUTI
site 3C806   ; OUTI
site 3C808   ; OUTI
site 3C80A   ; OUTI
site 3C814   ; OUT (C),D
site 3C81A   ; OUT ($F1),A
site 3C85C   ; OUT ($7F),A
site 3C8B2   ; OUT ($7F),A
site 3C8F1   ; OUT ($7F),A
site 3C944   ; OUT ($7F),A
site 3C964   ; OUT ($7F),A
site 3C9B0   ; OUT ($7F),A
site 3C9BA   ; OUT ($7F),A
site 3CA02   ; OUT ($7F),A
site 3E173   ; OUT ($7F),A
site 3E176   ; OUT ($F2),A
site 3E190   ; OUT ($7F),A
site 3E1A1   ; OUT ($F2),A
mapsthl 00085   ; LD ($FFFC),HL
mapsthl 0008B   ; LD ($FFFE),HL
mapst 0017A   ; LD ($FFFF),A
mapst 00182   ; LD ($FFFF),A
mapst 0018E   ; LD ($FFFF),A
mapst 00203   ; LD ($FFFF),A
mapst 003C0   ; LD ($FFFF),A
mapst 003FF   ; LD ($FFFF),A
mapst 0040D   ; LD ($FFFF),A
mapst 00501   ; LD ($FFFF),A
mapst 008AF   ; LD ($FFFF),A
mapst 00961   ; LD ($FFFF),A
mapst 0097B   ; LD ($FFFF),A
mapst 00BD7   ; LD ($FFFF),A
mapst 00DA4   ; LD ($FFFF),A
mapst 00E16   ; LD ($FFFF),A
mapst 00E68   ; LD ($FFFF),A
mapst 00F62   ; LD ($FFFF),A
mapst 00FA0   ; LD ($FFFF),A
mapst 011AA   ; LD ($FFFF),A
mapst 015C1   ; LD ($FFFF),A
mapst 015D0   ; LD ($FFFF),A
mapst 015E1   ; LD ($FFFF),A
mapst 017E2   ; LD ($FFFF),A
mapst 018AF   ; LD ($FFFF),A
mapst 01905   ; LD ($FFFF),A
mapst 01A78   ; LD ($FFFF),A
mapst 01ACE   ; LD ($FFFF),A
mapst 0228E   ; LD ($FFFF),A
mapst 028E1   ; LD ($FFFF),A
mapst 0307D   ; LD ($FFFF),A
mapst 030A0   ; LD ($FFFF),A
mapst 030C9   ; LD ($FFFF),A
mapst 03104   ; LD ($FFFF),A
mapst 03188   ; LD ($FFFF),A
mapst 031F6   ; LD ($FFFF),A
mapst 05429   ; LD ($FFFF),A
mapst 001F2   # LD ($FFFF),A; after LD A,$0F; JP/CALL target from $1AF0B $2E9D9 $3DF8A; 32 bytes of valid code before it
mapst 00217   # LD ($FFFF),A; after LD A,$0F; 32 bytes of valid code before it

# Dead Angle (USA, Europe, Brazil).cht, "Infinite Lives": RAM $C01C is the number of lives
poke "Infinite lives"
ar 00C0-1C09
endpoke

# Dead Angle (USA, Europe, Brazil).cht, "Infinite Health": the code writes $C9 (RET) over
# the first byte of the routine at $5C36 in bank 1 that lowers the energy bar
poke "Infinite health"
gg C9C-36A-809
endpoke

# Dead Angle (USA, Europe, Brazil).cht, "Infinite Time - Minutes" and "Infinite Time -
# Seconds": RAM $C069 is the minutes and $C068 the seconds of the clock, held at 99:99.
# The clock digits on the screen look odd while the codes are on
poke "Infinite time"
ar 00C0-6999
ar 00C0-6899
endpoke

# Dead Angle (USA, Europe, Brazil).cht, "Infinite Machine Gun rounds": RAM $C683 is the
# machine gun's rounds, held at 38
poke "Machine gun ammo"
ar 00C6-8338
endpoke
