# Altered Beast (USA, Europe, Brazil) (En), CRC32 BBA2FE98, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: the JP $021F at $0000 becomes the io vector, and the game starts at
#   $021F. The game has no RST $00 and no jump or call to $0000 of its own.
# - $08DE is a list of 14 JPs, read by the JP (HL) at $08DD with the index ($C0DF) - 1. The
#   scanner does not resolve it. Its routines hold the mapper stores at $0B0E, $0B2F and $0B3D.
# - $004B (a VRAM read address set: OUT ($BF) at $004C and $0050) is code that nothing in the
#   cart names. Its sites are patched, at no cost.
# - The title's wave sets H scroll on each line from line 30 to line 168, from line
#   interrupts on every line (register 10 = 0), through the line handler $07B8. The
#   rastercode routine altered-beast-raster.asm works out each line's H from the game's
#   table at $C2AC, so the game gets no line events while the wave runs. The title ($0306)
#   waits at $0316 until the line handler has counted 112 events in a picture and set $C21A
#   to 2; that wait becomes the store of 2.
# - $1518 uploads 40 tiles (1,280 bytes from $C800) to VRAM $0020 or $0520 in turn, and
#   $154C 1,536 bytes of name table from $D980 to $3880, each with OUTI loops with interrupts
#   off. Through the runtime $1518 cost about 400,000 cycles a call, and the frames with it
#   ran over. Page 0 tup and ntup write each block with one jt_vwrite call. The runtime
#   still converts the 40 tiles at once (tw_check), about 300,000 cycles, and some frames
#   with an upload run to about 130%. Writing only the changed tiles cost more.
# - $161F builds each sprite tile in RAM at $C800 from a tile it reads back from VRAM
#   (32 IN A,($BE) a tile) and the sprite's rows with a mask. Through the runtime each read
#   cost about 850 cycles, and frames with many tiles ran over. Page 0 vrd does the 8-row
#   loop with the bytes from the VRAM copy. The loop's I/O sites ($167F-$1744) stay patched
#   but no longer run.
# - No priority: the name table cells with the priority bit are the status rows 0-1 and rows
#   24-25, below the 192-line picture (V scroll is always 0), and the sprites stay below
#   the status rows.
# - No hsplit: the only register 8 writes in the picture are the title's wave, which the
#   rastercode routine draws.
# - Bytes that look like I/O in banks 4, 5, 7 and 15 are data (verdict false): code runs
#   in slot 2 only from bank 12, the sound driver.
# - The FM unit: the game looks for it at $05A4 (ports $3E and $F2) and plays its music on
#   the PSG when it is not there. The FM driver in bank 12 is patched like the rest.
name Altered Beast
cart BBA2FE98
hz any		; No-Intro regions USA, Europe, Brazil
rastercode altered-beast-raster.asm
vector 00 io
start 021F
asm 00220 2   ; IM 1 -> IM 2
    im 2
endasm
asm 00316 7   ; the wait for $C21A >= 2 (set by the line handler at event 112)
    ld a,2
    ld ($C21A),a
endasm
asm 01529 35  ; DI, CALL $0041 and the five OUTI loops of $1518 (1,280 bytes from $C800), through page 0 (tup)
    rst $00
    db far_io, pg_tup, ent_tup
    ei
    ret
endasm
asm 0166B 6   ; LD B,8; LD A,($C0ED); RRCA: the 8-row loop of $161F (VRAM reads), through page 0 (vrd)
    rst $00
    db far_io, pg_vrd, ent_vrd
    ei
    ret
endasm
asm 0155C 40  ; DI, CALL $0041 and the OUTI loops of $154C (1,536 bytes from $D980), through page 0 (ntup)
    rst $00
    db far_io, pg_ntup, ent_ntup
    ei
    ret
endasm
site 0004C   ; OUT ($BF),A (unused routine $004B)
site 00050   ; OUT ($BF),A (unused routine $004B)
site 00042   ; OUT ($BF),A
site 00048   ; OUT ($BF),A
site 00091   ; OUT ($BF),A
site 00096   ; OUT ($BF),A
site 0009D   ; OUT ($BE),A
site 000C8   ; OUT ($BF),A
site 000CD   ; OUT ($BF),A
site 000D5   ; OUT ($BF),A
site 000DA   ; OUT ($BF),A
mapst 0020C   ; LD ($FFFF),A
mapst 00217   ; LD ($FFFF),A
site 0022A   ; OUT ($DF),A
site 00295   ; IN A,($DC)
site 002FC   ; OUT ($BF),A
site 00301   ; OUT ($BF),A
mapst 00339   ; LD ($FFFF),A
site 003F3   ; OUT ($BF),A
site 003F8   ; OUT ($BF),A
site 00560   ; OUT (C),A
site 00563   ; OUT (C),A
site 0056C   ; IN A,($BF)
site 00575   ; OTIR
site 00586   ; OUT (C),A
site 005A9   ; OUT ($3E),A
site 005B1   ; OUT ($F2),A
site 005B4   ; IN A,($F2)
site 005C6   ; OUT ($F2),A
site 005CE   ; OUT ($3E),A
site 005E7   ; IN A,($BF)
site 00610   ; OUT ($BF),A
site 00615   ; OUT ($BF),A
site 0062E   ; IN A,($DD)
mapst 0065F   ; LD ($FFFF),A
mapst 00666   ; LD ($FFFF),A
site 00673   ; IN A,($DC)
mapst 006B6   ; LD ($FFFF),A
mapst 006DA   ; LD ($FFFF),A
site 00706   ; OUT ($BF),A
site 0070A   ; OUT ($BF),A
site 00711   ; OUTI
site 00721   ; OUT ($BE),A
site 0075C   ; OUT ($BE),A
site 00786   ; OUT ($BE),A
site 007A4   ; OUT ($BE),A
site 007AA   ; OUT ($BE),A
site 007B2   ; OUT ($BE),A
site 007B8   ; IN A,($BF)
site 007D6   ; OUT ($BF),A
site 007DA   ; OUT ($BF),A
site 007E2   ; OUT ($BF),A
site 007E6   ; OUT ($BF),A
site 007EA   ; OUT ($BF),A
site 007EE   ; OUT ($BF),A
site 007F2   ; OUT ($BF),A
site 007F6   ; OUT ($BF),A
site 00837   ; IN A,($DC)
mapst 00B0E   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 00B2F   # LD ($FFFF),A; after LD A,$0D; 32 bytes of valid code before it
mapst 00B3D   # LD ($FFFF),A; after LD A,$0D; 32 bytes of valid code before it
mapst 00C8E   ; LD ($FFFF),A
mapst 00CAD   ; LD ($FFFF),A
mapst 00CD6   ; LD ($FFFF),A
site 00CF5   ; OUTI
site 00CFB   ; OUTI
site 00D02   ; OUTI
mapst 00DFB   ; LD ($FFFF),A
mapst 00F3A   ; LD ($FFFF),A
mapst 01117   ; LD ($FFFF),A
mapst 011A5   ; LD ($FFFF),A
mapst 011C1   ; LD ($FFFF),A
site 011DB   ; OUT ($BE),A
site 011E0   ; OUT ($BE),A
site 011F1   ; OUT ($BE),A
mapst 011FF   ; LD ($FFFF),A
site 0121C   ; OUT ($BE),A
mapst 01278   ; LD ($FFFF),A
mapst 0128E   ; LD ($FFFF),A
mapst 012D8   ; LD ($FFFF),A
mapst 01313   ; LD ($FFFF),A
mapst 0137E   ; LD ($FFFF),A
mapst 015AA   ; LD ($FFFF),A
site 0160D   ; OUTI
site 01617   ; OUTI
site 01631   ; OUT ($BF),A
site 0163D   ; OUT ($BF),A
site 0167F   ; IN A,($BE)
site 01686   ; IN A,($BE)
site 0168D   ; IN A,($BE)
site 01694   ; IN A,($BE)
site 0169D   ; IN A,($BE)
site 016A2   ; IN A,($BE)
site 016A7   ; IN A,($BE)
site 016AC   ; IN A,($BE)
site 016B5   ; IN A,($BE)
site 016BB   ; IN A,($BE)
site 016C1   ; IN A,($BE)
site 016C7   ; IN A,($BE)
site 016DC   ; IN A,($BE)
site 016EA   ; IN A,($BE)
site 016F8   ; IN A,($BE)
site 01706   ; IN A,($BE)
site 0170F   ; IN A,($BE)
site 01714   ; IN A,($BE)
site 01719   ; IN A,($BE)
site 0171E   ; IN A,($BE)
site 01727   ; IN A,($BE)
site 01730   ; IN A,($BE)
site 0173A   ; IN A,($BE)
site 01744   ; IN A,($BE)
mapst 0175C   ; LD ($FFFF),A
site 0177B   ; OUT ($BF),A
site 01782   ; OUT ($BF),A
site 01789   ; OUTI
mapst 01AF5   ; LD ($FFFF),A
mapst 01BAF   ; LD ($FFFF),A
mapst 023B8   ; LD ($FFFF),A
mapst 0267B   ; LD ($FFFF),A
mapst 02719   ; LD ($FFFF),A
site 02967   ; OUT ($BE),A
site 02977   ; OUT ($BE),A
mapst 029A7   ; LD ($FFFF),A
mapst 0300C   ; LD ($FFFF),A
mapst 03401   ; LD ($FFFF),A
mapst 03448   ; LD ($FFFF),A
mapst 03941   ; LD ($FFFF),A
mapst 03F06   ; LD ($FFFF),A
mapst 04244   ; LD ($FFFF),A
mapst 042AF   ; LD ($FFFF),A
mapst 044B0   ; LD ($FFFF),A
mapst 0451F   ; LD ($FFFF),A
mapst 05481   ; LD ($FFFF),A
mapst 0548B   ; LD ($FFFF),A
mapst 06126   ; LD ($FFFF),A
mapst 06134   ; LD ($FFFF),A
site 06567   ; OUT ($BE),A
site 0656C   ; OUT ($BE),A
site 0658D   ; OUT ($BE),A
site 06592   ; OUT ($BE),A
site 06597   ; OUT ($BE),A
site 0659C   ; OUT ($BE),A
site 065B5   ; OUT ($BE),A
site 065BA   ; OUT ($BE),A
site 065BF   ; OUT ($BE),A
site 065C4   ; OUT ($BE),A
site 065E5   ; OUT ($BE),A
site 065EA   ; OUT ($BE),A
site 06656   ; OUT ($BE),A
site 0665B   ; OUT ($BE),A
mapst 066EB   ; LD ($FFFF),A
site 0676D   ; OUT ($BE),A
site 06772   ; OUT ($BE),A
site 067A2   ; OUT ($BE),A
site 067A7   ; OUT ($BE),A
mapst 0699E   ; LD ($FFFF),A
site 069DD   ; OUT ($BE),A
site 069E3   ; OUT ($BE),A
site 06A31   ; OUT ($BE),A
site 06A36   ; OUT ($BE),A
site 3012D   ; OUT ($F0),A
site 30136   ; OUT ($F1),A
site 3014E   ; OUT ($7F),A
site 3015E   ; OUT (C),D
site 30164   ; OUT ($F1),A
site 30192   ; OUT ($7F),A
site 30196   ; OUT ($7F),A
site 301C3   ; OTIR
site 301D1   ; OTIR
site 301DB   ; OUT ($F0),A
site 301E1   ; OUT ($F1),A
site 301ED   ; OUTI
site 301F3   ; OUTI
site 3024D   ; OUT ($7F),A
site 30251   ; OUT ($7F),A
site 302E9   ; OUT ($7F),A
site 302ED   ; OUT ($7F),A
site 30320   ; OUT ($7F),A
site 30324   ; OUT ($7F),A
site 30328   ; OUT ($7F),A
site 3032B   ; OUT ($7F),A
site 30391   ; OUT ($F0),A
site 30398   ; OUT ($F1),A
site 303A0   ; OUT ($F0),A
site 303A6   ; OUT ($F1),A
site 304A7   ; OUT ($F0),A
site 304B1   ; OUT (C),L
site 304BA   ; OUT ($F0),A
site 304D5   ; OUT (C),H
site 304DD   ; OUT ($F0),A
site 304EB   ; OUT ($F1),A
site 304F7   ; OUT ($F0),A
site 30500   ; OUT ($F1),A
site 306C6   ; OUT ($F0),A
site 306CD   ; OUT ($F1),A
site 306D4   ; OUT ($F0),A
site 306DD   ; OUT (C),A
site 306E2   ; OUT ($F0),A
site 306E8   ; OUTI
site 30741   ; OUT ($7F),A
site 307B4   ; OUT ($7F),A
site 307DB   ; OUT ($7F),A
site 307E6   ; OUT ($7F),A
site 307ED   ; OUT ($7F),A
site 30894   ; OUTI
site 30896   ; OUTI
site 30898   ; OUTI
site 3089A   ; OUTI
site 3089C   ; OUTI
site 3089E   ; OUTI
site 308A0   ; OUTI
site 308A2   ; OUTI
site 308A4   ; OUTI
site 308A6   ; OUTI
site 308A8   ; OUTI
site 308B2   ; OUT (C),D
site 308B8   ; OUT ($F1),A
site 308F7   ; OUT ($7F),A
site 3094D   ; OUT ($7F),A
site 3098C   ; OUT ($7F),A
site 309EE   ; OUT ($7F),A
site 30A0E   ; OUT ($7F),A
site 30A5A   ; OUT ($7F),A
site 30A64   ; OUT ($7F),A
site 30AAC   ; OUT ($7F),A
site 32D5F   ; OUT ($7F),A
site 32D62   ; OUT ($F2),A
site 32D6B   ; OUT ($F2),A
site 32D88   ; OUT ($7F),A
page 0 tup ntup vrd
; tup and ntup: in place of the DI, the CALL $0041 (VRAM address DE) and the OUTI loops of
; $1518 (1,280 bytes from $C800 to $0020 or $0520) and $154C (1,408 bytes from $D980 to
; $3880, name table rows 2-23). At the call: HL = the source, DE = the VRAM address,
; interrupts on. Return with interrupts off (the cave does EI and RET), HL past the block,
; B = 0, C = $BE and A = D OR $40, as the game's code leaves them; DE, IX and IY kept.
; ntup also writes rows 24-25 from v_r24. They are below the picture and no game code reads
; them; status row cells there (values 0-3) keep the runtime's transparent value scan
; (pal_scan, which reads all 28 rows) off the values of the status rows. Without them the
; status rows show value 0 transparent, the sky blue, while the health slot is red.
tup:    di
        ld (v_sp),sp
        ld sp,v_stk
        push ix
        push iy
        ld bc,$0005             ; 5 runs of 256 bytes
        ld ix,256
        ld iy,256
        xor a                   ; the source as the game sees it
        call jt_vwrite          ; keeps BC, DE and HL
        ld a,h                  ; HL past the block
        add a,5
        ld h,a
        jr vend
ntup:   di
        ld (v_sp),sp
        ld sp,v_stk
        push ix
        push iy
        ld bc,$800B             ; rows 2-23: 11 runs of 128 bytes
        ld ix,128
        ld iy,128
        xor a                   ; the source as the game sees it
        call jt_vwrite
        ld hl,v_r24             ; rows 24-25: one run of 128 bytes from the page
        ld de,$3E00
        ld b,$80
        ld c,1
        ld a,c                  ; the source as mapped now
        call jt_vwrite
        ld hl,$DF00             ; HL past the block
        ld de,$3880
vend:   pop iy
        pop ix
        ld sp,(v_sp)
        ld bc,$00BE
        ld a,d
        or $40
        ret
; vrd: in place of the 8-row loop of $161F at $166B ($166B-$1750). The loop builds one tile in
; RAM at DE from the tile in VRAM (the read address is set at $1631) and 8 rows of 4 bytes at
; HL: the first byte of a row is a mask C, $FF for the VRAM row as it is, $00 for the three
; bytes after it and a 0, else (VRAM AND C) OR the byte for planes 0-2 and VRAM AND C for
; plane 3. With bit 0 of $C0ED (the hero turned round) every byte from HL goes through the
; bit-reverse table at $0100 first. Through the runtime the 32 reads cost about 850 cycles
; each, and up to 70 tiles a frame ran past the frame. vrd takes the 32 bytes from the VRAM
; copy (pages 28-29) and leaves vdp_addr, vdp_rbuf and vdp_latch as the 32 reads do
; (rd_vdata). Entered with interrupts off (DI at $162F); returns with them off (the cave
; does EI and RET), HL and DE past the rows and B = 0 as the loop leaves them, IX, IY and
; the alternate registers kept. Runtime internals used: vdp_addr, vdp_rbuf, vdp_latch,
; SHADOW_PAGE (28).
vrd:    ld (v_sp),sp
        ld sp,v_stk
        push ix
        ld (v_hl),hl
        ld bc,$243B             ; the page in slot 0
        ld a,$50
        out (c),a
        inc b
        in a,(c)
        ld (v_m0),a
        ld hl,(vdp_addr)        ; the 32 reads into vbuf
        ld a,(vdp_rbuf)
        ld c,a
        ld ix,vbuf
        ld b,32
0:      ld (ix+0),c
        inc ix
        ld a,h
        rlca
        rlca
        rlca
        and 1
        add a,28
        db $ED,$92,$50          ; nextreg $50,a
        push hl
        ld a,h
        and $1F
        ld h,a
        ld c,(hl)
        pop hl
        inc hl
        res 6,h
        djnz 0B
        ld (vdp_addr),hl
        ld a,c
        ld (vdp_rbuf),a
        xor a
        ld (vdp_latch),a
        ld a,(v_m0)
        db $ED,$92,$50          ; nextreg $50,a
        ld a,($C0ED)            ; the mirror flag
        and 1
        ld (v_mir),a
        jr z,1F
        ld a,(r_ok)             ; the first time: the game's table at $0100 into rtab
        or a
        jr nz,1F
        ld hl,$0100
        ld bc,rtab
2:      call jt_peek
        ld (bc),a
        inc hl
        inc c
        jr nz,2B
        ld a,1
        ld (r_ok),a
1:      ld hl,(v_hl)
        ld ix,vbuf
        ld b,8
3:      call get                ; the mask
        ld c,a
        inc a
        jr z,5F
        dec a
        jr z,6F
        call mix                ; (VRAM AND C) OR byte, planes 0-2
        call mix
        call mix
        ld a,(ix+0)             ; plane 3: VRAM AND C
        inc ix
        and c
        ld (de),a
        inc de
        jr 7F
5:      ld c,4                  ; $FF: the VRAM row
4:      ld a,(ix+0)
        inc ix
        ld (de),a
        inc de
        dec c
        jr nz,4B
        inc hl
        inc hl
        inc hl
        jr 7F
6:      call get                ; $00: the three bytes and a 0
        ld (de),a
        inc de
        call get
        ld (de),a
        inc de
        call get
        ld (de),a
        inc de
        xor a
        ld (de),a
        inc de
        inc ix
        inc ix
        inc ix
        inc ix
7:      djnz 3B
        pop ix
        ld sp,(v_sp)
        ret
; get: A = the next byte at HL (through rtab when mirrored), HL + 1
get:    call jt_peek
        inc hl
        push hl
        ld h,a
        ld a,(v_mir)
        or a
        ld a,h
        jr z,8F
        ld h,high rtab
        ld l,a
        ld a,(hl)
8:      pop hl
        ret
; mix: one plane byte, (VRAM AND C) OR the next byte at HL
mix:    call get
        ld (v_t),a
        ld a,(ix+0)
        inc ix
        and c
        push hl
        ld hl,v_t
        or (hl)
        pop hl
        ld (de),a
        inc de
        ret
v_hl:   dw 0
v_r24:  dup 21                  ; status row cells, sprite palette: tiles $1AD, $1BC, $1BE
        dw $09AD, $09BC, $09BE
        edup
        dw $09AD
v_m0:   db 0
v_mir:  db 0
v_t:    db 0
r_ok:   db 0
vbuf:   ds 32
v_sp:   dw 0
        ds 64
v_stk:
        align 256
rtab:   ds 256
endpage

# Altered Beast (USA, Europe, Brazil).cht and Altered Beast (USA, Europe) (Action Replay).cht,
# "Infinite Lives P1": RAM $C08F is the number of lives
poke "Infinite lives"
ar 00C0-8F09
endpoke

# Altered Beast (USA, Europe, Brazil).cht and Altered Beast (USA, Europe) (Action Replay).cht,
# "Infinite Health P1": RAM $C090 is the energy, $0C when full
poke "Infinite energy"
ar 00C0-900C
endpoke

# Altered Beast (USA, Europe, Brazil).cht, "Invulnerability": RAM $C261 held at $74; enemy hits
# no longer lower the energy
poke "Invincibility"
ar 00C2-6174
endpoke

# Altered Beast (USA, Europe, Brazil).cht, "5 Hits Instead Of 3": RAM $C087 set to 1 raises the
# energy to $14, five hits of 4 instead of three
poke "5 hits to die"
ar 00C0-8701
endpoke

# Altered Beast (USA, Europe, Brazil).cht, "Level Select [Replace ? To Select Level]" and
# Altered Beast (USA, Europe) (Action Replay).cht, "Level Select": RAM $C08D is the round
# number from 0; 00 to 03 start rounds 1 to 4
poke "Start round"
ar 00C0-8D??
endpoke

# Altered Beast (USA, Europe, Brazil).cht, "Start with ? Lives": the load of the starting
# lives count, 2 in the cart
poke "Start lives"
gg ??4-6BF-E62
endpoke
