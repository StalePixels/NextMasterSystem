# Line of Fire (Europe, Brazil) (En), CRC32 CB09F355, 512K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output with a 600 s reference I/O log, then
# decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the vector, and the game starts at
#   $0003. No code path uses RST $00; the game's RSTs are $08, $18 and $20.
# - The main loop at $02D2 takes the bank for slot 2 from the table at $0447 and the state
#   routine from the table at $0433, both indexed by the state ($C400, 0-9). The scanner
#   reads one entry of each. The spec covers the scan with the state routines ($8000 in
#   banks 4, 5, 6, 7 and $14; $2BE0, $2CD3, $5C9F, $5FF7) and the routine starts that the
#   byte scan found ($00A2, $01BA, $0261, $053F, $0A01, $0D49, $1101, 9:$87B8) as entries.
# - $02E5 builds three routines in RAM: 128 OUTI and a RET at $C110-$C210, 128 OUTD and a
#   RET at $C211, 192 LDI and a RET at $D180. The game calls into the OUTI routine at $C110
#   (128 bytes), $C190 (64), $C1B0 (48) and $C1D0 (32), always with C = $BE. Code in RAM
#   cannot be patched. The calls of $C110 and $C190 are in the sprite table upload and the
#   tile streamer, which are page code (below); each call of $C1B0 or $C1D0 calls a cave in
#   the zero bytes at $0050-$0059 instead, which writes the same bytes through the
#   runtime's OTIR. A cave leaves B at 0 where the RAM routine leaves B less the count; no
#   caller reads B or the flags after it.
# - $1693-$17D3 is a ROM run of 64 OUTI, each after PUSH AF; OR A; POP AF (a delay for the
#   VDP). The game calls it at $1693 (64 bytes, from the tile streamer), $16E3 (48) and
#   $1733 (32); the calls of $16E3 and $1733 go to the caves. The OUTI sites stay patched.
# - A play step is two frames: the main loop waits at $04C0 with A = 1 (the frame handler
#   then takes its display frame: VDP registers, sprites, palette) and at $04C2 with A = $FF
#   (the streamer frame: sprites and the tile streamer $3AC1). The handler ($00B3, from
#   $0038) reads the request in $C401.
# - The display frame turns the display off at $00D6 and on again at $00F8 with
#   ($C5E1) | $40, in the vertical blank, so a Master System never shows it off. On the Next
#   the on write costs the runtime about 33,000 cycles after an off write and about 7,500
#   without one. The off write is skipped (JR at $00D6); the on write stays, so register 1
#   ends each frame as before.
# - Page 0 replaces the two big VDP writers of the frame handler with jt_vwrite calls:
#   spr the sprite table upload $162E-$1683, tstr the tile streamer $3AD2-$3AE9. Through the
#   runtime's traps the handler ran late into the picture, and in those frames the right
#   status panel (register 0 bit 7, the columns locked against V scroll) scrolled with the
#   play area and the play area showed name table rows 28-31 at the wrap line: the copper
#   list for the lock is rebuilt in the vertical blank work, with the copper stopped.
#   The streamer writes about 700 bytes of sprite tiles each streamer frame and changes
#   them in few frames; tstr writes only the tiles that changed, because a whole write
#   made the runtime convert the tiles at its end and start the vertical blank work late.
name Line of Fire
cart CB09F355
hz 50		; No-Intro regions Europe, Brazil
vector 00 io
start 0003
asm 00050 10  ; caves: the RAM OUTI routine entered at $C1B0 and $C1D0
    ld b,$30            ; $0050: 48 bytes
    rst $00
    db $B3
    ret
    ld b,$20            ; $0055: 32 bytes
    rst $00
    db $B3
    ret
endasm
asm 000D6 2   ; the display-off write of the frame handler ($00D6-$00E0) -> JR $00E1
    jr $00E1
endasm
asm 0162E 9   ; the sprite table upload $162E-$1683 -> page 0 spr, then the palette upload
    rst $00       ; at $1684 only when the palette changed
    db far_io, pg_spr, ent_spr
    or a
    ret z
    jp $1684
endasm
asm 03AD2 5   ; the tile streamer $3AD2-$3AE9 -> page 0 tstr
    rst $00
    db far_io, pg_tstr, ent_tstr
    ret
endasm
asm 00A52 3   ; CALL $C1D0 -> CALL the cave
    call $0055
endasm
asm 01459 3   ; CALL $C1D0 -> CALL the cave
    call $0055
endasm
asm 0168F 3   ; CALL $C1D0 -> CALL the cave
    call $0055
endasm
asm 0181B 3   ; CALL $C1D0 -> CALL the cave
    call $0055
endasm
asm 01830 3   ; CALL $1733 -> CALL the cave
    call $0055
endasm
asm 025C3 3   ; CALL $16E3 -> CALL the cave
    call $0050
endasm
asm 025D8 3   ; CALL $16E3 -> CALL the cave
    call $0050
endasm
asm 025F3 3   ; CALL $16E3 -> CALL the cave
    call $0050
endasm
asm 02608 3   ; CALL $16E3 -> CALL the cave
    call $0050
endasm
asm 02627 3   ; CALL $C1B0 -> CALL the cave
    call $0050
endasm
asm 0263C 3   ; CALL $C1B0 -> CALL the cave
    call $0050
endasm
asm 02651 3   ; CALL $C1B0 -> CALL the cave
    call $0050
endasm
asm 02666 3   ; CALL $C1B0 -> CALL the cave
    call $0050
endasm
site 0003D   ; IN A,($BF)
site 000A3   ; OUT ($BF),A
site 000A7   ; OUT ($BF),A
site 000AB   ; OUT ($BF),A
site 000AF   ; OUT ($BF),A
site 000DB   ; OUT ($BF),A
site 000DF   ; OUT ($BF),A
site 000FD   ; OUT ($BF),A
site 00101   ; OUT ($BF),A
site 00117   ; IN A,($DD)
site 00124   ; OUT ($BF),A
site 00128   ; OUT ($BF),A
site 00146   ; OUT ($BF),A
site 0014A   ; OUT ($BF),A
site 00151   ; OUT ($BF),A
site 00155   ; OUT ($BF),A
site 00164   ; OUT ($BF),A
site 00168   ; OUT ($BF),A
site 00190   ; OUT ($BF),A
site 00194   ; OUT ($BF),A
site 00198   ; OUT ($BF),A
site 0019C   ; OUT ($BF),A
site 001A0   ; OUT ($BF),A
site 001A4   ; OUT ($BF),A
site 001A9   ; OUT ($BF),A
site 001AD   ; OUT ($BF),A
site 001B3   ; OUT ($BF),A
site 001B7   ; OUT ($BF),A
site 001C3   ; OUT ($BF),A
site 001C7   ; OUT ($BF),A
site 001D2   ; OUT ($BF),A
site 001D6   ; OUT ($BF),A
site 001F1   ; OUT ($BF),A
site 001F5   ; OUT ($BF),A
site 00229   ; OUT ($BF),A
site 0022D   ; OUT ($BF),A
site 00231   ; OUT ($BF),A
site 00235   ; OUT ($BF),A
site 00239   ; OUT ($BF),A
site 0023D   ; OUT ($BF),A
site 00245   ; OUT ($BF),A
site 00249   ; OUT ($BF),A
site 00251   ; OUT ($BF),A
site 00255   ; OUT ($BF),A
site 0025A   ; OUT ($BF),A
site 0025E   ; OUT ($BF),A
site 0026D   ; OUT ($BF),A
site 00271   ; OUT ($BF),A
site 00281   ; OUT ($BF),A
site 00285   ; OUT ($BF),A
site 00313   ; IN A,($BF)
site 00317   ; OUT ($BF),A
site 0031B   ; OUT ($BF),A
site 00368   ; OUT ($F2),A
site 0036D   ; OUT ($3E),A
site 00371   ; OUT ($3F),A
site 003C9   ; IN A,($BF)
site 003CB   ; IN A,($BF)
site 003D7   ; IN A,($BF)
site 00413   ; OUT ($3F),A
site 00415   ; IN A,($DD)
site 0041F   ; OUT ($3F),A
site 00421   ; IN A,($DD)
site 004F2   ; OUT ($BF),A
site 004F6   ; OUT ($BF),A
site 00515   ; OUT ($BF),A
site 00519   ; OUT ($BF),A
site 00536   ; OUT ($BF),A
site 0053A   ; OUT ($BF),A
site 00546   ; OUT ($BF),A
site 0054A   ; OUT ($BF),A
site 0054F   ; IN A,($DC)
site 0056E   ; IN A,($DD)
site 00962   ; IN A,($DC)
site 009B8   ; OUT ($BE),A
site 009C0   ; OUT ($BE),A
site 009E9   ; OUT ($BE),A
site 009ED   ; OUT ($BE),A
site 00A22   ; OUT ($BE),A
site 00A29   ; OUT ($BE),A
site 00A7C   ; OUT ($BE),A
site 00A7F   ; OUT ($BE),A
site 00B11   ; OUT ($BF),A
site 00B15   ; OUT ($BF),A
site 00B19   ; OUT ($BF),A
site 00B1D   ; OUT ($BF),A
site 00C06   ; OUT ($BF),A
site 00C09   ; OUT ($BF),A
site 00C0E   ; OUT ($BE),A
site 00C16   ; OUT ($BE),A
site 00C20   ; OUT ($BF),A
site 00C23   ; OUT ($BF),A
site 00C28   ; OUT ($BE),A
site 00C30   ; OUT ($BE),A
site 00C52   ; OUT ($BF),A
site 00C55   ; OUT ($BF),A
site 00C5A   ; OUT ($BE),A
site 00C62   ; OUT ($BE),A
site 00C6B   ; OUT ($BE),A
site 00C73   ; OUT ($BE),A
site 00C7C   ; OUT ($BE),A
site 00C84   ; OUT ($BE),A
site 00C8E   ; OUT ($BF),A
site 00C91   ; OUT ($BF),A
site 00C96   ; OUT ($BE),A
site 00C9E   ; OUT ($BE),A
site 00CA7   ; OUT ($BE),A
site 00CAF   ; OUT ($BE),A
site 00CB8   ; OUT ($BE),A
site 00CC0   ; OUT ($BE),A
site 00D5F   ; OUT ($BF),A
site 00D62   ; OUT ($BF),A
site 00D65   ; OUT ($BE),A
site 00D6D   ; OUT ($BE),A
site 00D75   ; OUT ($BE),A
site 00D7D   ; OUT ($BE),A
site 00D85   ; OUT ($BE),A
site 00D8D   ; OUT ($BE),A
site 00D95   ; OUT ($BE),A
site 00D9D   ; OUT ($BE),A
site 00DA5   ; OUT ($BE),A
site 00DAD   ; OUT ($BE),A
site 00DC5   ; OUT ($BF),A
site 00DC8   ; OUT ($BF),A
site 00DCB   ; OUT ($BE),A
site 00DD2   ; OUT ($BE),A
site 00DDA   ; OUT ($BE),A
site 00DE1   ; OUT ($BE),A
site 00DE9   ; OUT ($BE),A
site 00DF0   ; OUT ($BE),A
site 00DF8   ; OUT ($BE),A
site 00DFF   ; OUT ($BE),A
site 00E07   ; OUT ($BE),A
site 00E0E   ; OUT ($BE),A
site 00E16   ; OUT ($BE),A
site 00E1D   ; OUT ($BE),A
site 010AE   ; OUT ($BE),A
site 010B6   ; OUT ($BE),A
site 01107   ; OUT ($BE),A
site 0110E   ; OUT ($BE),A
site 011A7   ; OUT ($3F),A
site 011FB   ; OUT ($BE),A
site 011FF   ; OUT ($BE),A
site 01220   ; OUT ($BE),A
site 01227   ; OUT ($BE),A
site 01244   ; OUT ($BE),A
site 0124B   ; OUT ($BE),A
site 01450   ; OUT ($BF),A
site 01453   ; OUT ($BF),A
site 015DB   ; IN A,($BF)
site 015E6   ; OUT ($BF),A
site 015E9   ; OUT ($BF),A
site 015EF   ; OUT ($BE),A
site 015FC   ; OUT ($BE),A
site 0161A   ; OUT ($BF),A
site 0161D   ; OUT ($BF),A
site 01669   ; OTDR
site 0167C   ; OUTI
site 0167E   ; OUTD
site 01696   ; OUTI
site 0169B   ; OUTI
site 016A0   ; OUTI
site 016A5   ; OUTI
site 016AA   ; OUTI
site 016AF   ; OUTI
site 016B4   ; OUTI
site 016B9   ; OUTI
site 016BE   ; OUTI
site 016C3   ; OUTI
site 016C8   ; OUTI
site 016CD   ; OUTI
site 016D2   ; OUTI
site 016D7   ; OUTI
site 016DC   ; OUTI
site 016E1   ; OUTI
site 016E6   ; OUTI
site 016EB   ; OUTI
site 016F0   ; OUTI
site 016F5   ; OUTI
site 016FA   ; OUTI
site 016FF   ; OUTI
site 01704   ; OUTI
site 01709   ; OUTI
site 0170E   ; OUTI
site 01713   ; OUTI
site 01718   ; OUTI
site 0171D   ; OUTI
site 01722   ; OUTI
site 01727   ; OUTI
site 0172C   ; OUTI
site 01731   ; OUTI
site 01736   ; OUTI
site 0173B   ; OUTI
site 01740   ; OUTI
site 01745   ; OUTI
site 0174A   ; OUTI
site 0174F   ; OUTI
site 01754   ; OUTI
site 01759   ; OUTI
site 0175E   ; OUTI
site 01763   ; OUTI
site 01768   ; OUTI
site 0176D   ; OUTI
site 01772   ; OUTI
site 01777   ; OUTI
site 0177C   ; OUTI
site 01781   ; OUTI
site 01786   ; OUTI
site 0178B   ; OUTI
site 01790   ; OUTI
site 01795   ; OUTI
site 0179A   ; OUTI
site 0179F   ; OUTI
site 017A4   ; OUTI
site 017A9   ; OUTI
site 017AE   ; OUTI
site 017B3   ; OUTI
site 017B8   ; OUTI
site 017BD   ; OUTI
site 017C2   ; OUTI
site 017C7   ; OUTI
site 017CC   ; OUTI
site 017D1   ; OUTI
site 017E0   ; OUT ($BE),A
site 017E3   ; OUT ($BE),A
site 017FE   ; OUT ($BE),A
site 01801   ; OUT ($BE),A
site 025B9   ; OUT ($BF),A
site 025BC   ; OUT ($BF),A
site 025CE   ; OUT ($BF),A
site 025D1   ; OUT ($BF),A
site 025E9   ; OUT ($BF),A
site 025EC   ; OUT ($BF),A
site 025FE   ; OUT ($BF),A
site 02601   ; OUT ($BF),A
site 0261F   ; OUT ($BF),A
site 02622   ; OUT ($BF),A
site 02632   ; OUT ($BF),A
site 02635   ; OUT ($BF),A
site 02647   ; OUT ($BF),A
site 0264A   ; OUT ($BF),A
site 0265C   ; OUT ($BF),A
site 0265F   ; OUT ($BF),A
site 039B9   ; OUT ($BF),A
site 039BE   ; OUT ($BF),A
site 039C0   ; IN A,($BE)
site 039C5   ; IN A,($BE)
site 04283   ; OUT ($BF),A
site 04286   ; OUT ($BF),A
site 0428C   ; IN A,($BE)
site 18147   ; OUT ($BE),A
site 1814F   ; OUT ($BE),A
site 1818C   ; OUT ($BE),A
site 18194   ; OUT ($BE),A
site 241B0   ; OUT ($7F),A
site 242D6   ; OUT ($7F),A
site 24468   ; OTIR
site 24580   ; OUT ($7F),A
site 2458A   ; OUT ($7F),A
site 245A7   ; OUT ($7F),A
site 246AB   ; OUT ($7F),A
site 24737   ; OUT ($7F),A
site 247D9   ; OUT ($7F),A
site 247E2   ; OUT ($7F),A
site 247F2   ; OUT ($7F),A
site 2486E   ; OUT ($7F),A
mapst 00077   ; LD ($FFFF),A
mapst 00130   ; LD ($FFFF),A
mapst 00137   ; LD ($FFFF),A
mapst 002D9   ; LD ($FFFF),A
mapldk 0031D   # LD HL,$FFFC; LD (HL),$80
maphl 00323   # LD (HL),$00, HL = $FFFD
maphl 00326   # LD (HL),$01, HL = $FFFE
maphl 00329   # LD (HL),$02, HL = $FFFF
mapst 004B3   ; LD ($FFFF),A
mapst 004BC   ; LD ($FFFF),A
mapst 00997   ; LD ($FFFF),A
mapst 0099D   ; LD ($FFFF),A
mapst 009A8   ; LD ($FFFF),A
mapst 009D2   ; LD ($FFFF),A
mapst 009DD   ; LD ($FFFF),A
mapst 009FD   ; LD ($FFFF),A
mapst 00A0B   ; LD ($FFFF),A
mapst 00A3A   ; LD ($FFFF),A
mapst 00A45   ; LD ($FFFF),A
mapst 00A5C   ; LD ($FFFF),A
mapst 00A6A   ; LD ($FFFF),A
mapst 00A8F   ; LD ($FFFF),A
mapst 00A99   ; LD ($FFFF),A
mapst 00AB4   ; LD ($FFFF),A
mapst 00BA4   ; LD ($FFFF),A
mapst 00BAB   ; LD ($FFFF),A
mapst 00F19   ; LD ($FFFF),A
mapst 00F4A   ; LD ($FFFF),A
mapst 00F82   ; LD ($FFFF),A
mapst 00FA0   ; LD ($FFFF),A
mapst 01026   ; LD ($FFFF),A
mapst 0144C   ; LD ($FFFF),A
mapst 0145E   ; LD ($FFFF),A
mapst 02789   ; LD ($FFFF),A
mapst 029AC   ; LD ($FFFF),A
mapst 02CFC   ; LD ($FFFF),A
mapst 02D09   ; LD ($FFFF),A
mapst 02D4A   ; LD ($FFFF),A
mapst 02D57   ; LD ($FFFF),A
mapst 02DB6   ; LD ($FFFF),A
mapst 02E05   ; LD ($FFFF),A
mapst 02E18   ; LD ($FFFF),A
mapst 02E28   ; LD ($FFFF),A
mapst 02E38   ; LD ($FFFF),A
mapst 02E3E   ; LD ($FFFF),A
mapst 02E51   ; LD ($FFFF),A
mapst 02E61   ; LD ($FFFF),A
mapst 02E71   ; LD ($FFFF),A
mapst 02E81   ; LD ($FFFF),A
mapst 02E91   ; LD ($FFFF),A
mapst 02EA1   ; LD ($FFFF),A
mapst 02EA7   ; LD ($FFFF),A
mapst 02EBA   ; LD ($FFFF),A
mapst 02ECA   ; LD ($FFFF),A
mapst 02EDA   ; LD ($FFFF),A
mapst 02F0B   ; LD ($FFFF),A
mapst 02F1B   ; LD ($FFFF),A
mapst 02F21   ; LD ($FFFF),A
mapst 02F34   ; LD ($FFFF),A
mapst 02F5A   ; LD ($FFFF),A
mapst 02F6A   ; LD ($FFFF),A
mapst 02F9B   ; LD ($FFFF),A
mapst 02FAB   ; LD ($FFFF),A
mapst 02FBB   ; LD ($FFFF),A
mapst 02FCB   ; LD ($FFFF),A
mapst 02FD1   ; LD ($FFFF),A
mapst 02FE4   ; LD ($FFFF),A
mapst 0300A   ; LD ($FFFF),A
mapst 03025   ; LD ($FFFF),A
mapst 03035   ; LD ($FFFF),A
mapst 03045   ; LD ($FFFF),A
mapst 03055   ; LD ($FFFF),A
mapst 03065   ; LD ($FFFF),A
mapst 0306B   ; LD ($FFFF),A
mapst 0307E   ; LD ($FFFF),A
mapst 030A4   ; LD ($FFFF),A
mapst 030BF   ; LD ($FFFF),A
mapst 030CF   ; LD ($FFFF),A
mapst 030DF   ; LD ($FFFF),A
mapst 030E5   ; LD ($FFFF),A
mapst 03ACF   ; LD ($FFFF),A
mapst 03FE5   ; LD ($FFFF),A
mapst 0400E   ; LD ($FFFF),A
mapst 04036   ; LD ($FFFF),A
mapst 04058   ; LD ($FFFF),A
mapst 04083   ; LD ($FFFF),A
mapst 04099   ; LD ($FFFF),A
mapst 0412A   ; LD ($FFFF),A
mapst 04157   ; LD ($FFFF),A
mapst 0415D   ; LD ($FFFF),A
mapst 04191   ; LD ($FFFF),A
mapst 05CC0   ; LD ($FFFF),A
mapst 05CD0   ; LD ($FFFF),A
mapst 05CEB   ; LD ($FFFF),A
mapst 05D7D   ; LD ($FFFF),A
mapst 05E1E   ; LD ($FFFF),A
mapst 05EB7   ; LD ($FFFF),A
mapst 05F7C   ; LD ($FFFF),A
mapst 05FF3   ; LD ($FFFF),A
mapst 06018   ; LD ($FFFF),A
mapst 06028   ; LD ($FFFF),A

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Line of Fire (Europe, Brazil).cht and Line of Fire (Europe) (Action Replay).cht,
# "Infinite Lives": RAM $CB81 is the lives counter
poke "Infinite lives"
ar 00CB-8109
endpoke

# Line of Fire (Europe, Brazil).cht, "Infinite Continues": RAM $CB93 is the continues counter
poke "Infinite continues"
ar 00CB-9309
endpoke

# Line of Fire (Europe, Brazil).cht, "Infinite Missiles": RAM $CB94-$CB96 are the three
# decimal digits of the missile count
poke "Infinite missiles"
ar 00CB-9409
ar 00CB-9509
ar 00CB-9609
endpoke

# Line of Fire (Europe, Brazil).cht, "Infinite Health": RAM $C618 is the life bar; $30 is full
poke "Infinite health"
ar 00C6-1830
endpoke

# Line of Fire (Europe, Brazil).cht, "Invulnerability": RAM $C614 is a timer that starts at $32
# with each new life and counts down; held at $32 the player takes no damage
poke "Invincibility"
ar 00C6-1432
endpoke

page 0 spr tstr
; Each entry turns interrupts off, runs on the page's own stack and writes VRAM with
; jt_vwrite, then puts the stack and the interrupt state back as they were at the site.
;
; spr: in place of $162E-$1683; returns A = 0 when the palette upload at $1684 can be
; left out (palchk). The sprite buffer is at ($CC05), one page higher when ($C41E)
; is not $FF ($1622). In frames with bit 1 of ($C40E) set: the 64 Y bytes to VRAM $3F00 and
; the 128 X and tile bytes from buffer + $40 to $3F80, in order. In the other frames the
; sprites go in the reverse order (the game's flicker): the Y bytes from buffer + $3F down to
; buffer + 0 ($1658, OTDR), and the X and tile pairs from buffer + $BE down to buffer + $40,
; each pair in its own order ($166B, OUTI then OUTD). Nothing after $1684 reads the registers.
spr:    call enter
        ld hl,($CC05)
        ld a,($C41E)
        cp $FF
        jr z,.base
        inc h
.base:  ld ix,0
        ld iy,0
        ld a,($C40E)
        and 2
        jr z,.rev
        ld de,$3F00
        ld bc,$4001             ; 64 bytes, one run
        xor a                   ; the source as the game sees it
        call jt_vwrite
        ld de,$40
        add hl,de
        ld de,$3F80
        ld bc,$8001             ; 128 bytes, one run
        xor a
        call jt_vwrite
        jr palchk
.rev:   push hl
        ld de,$3F
        add hl,de               ; buffer + $3F
        ld de,v_buf
        ld b,64
.ry:    ld a,(hl)
        ld (de),a
        dec hl
        inc de
        djnz .ry
        pop hl
        push hl
        ld bc,$BE
        add hl,bc               ; buffer + $BE
        ld b,64
.rx:    ld a,(hl)
        ld (de),a
        inc hl
        inc de
        ld a,(hl)
        ld (de),a
        inc de
        dec hl
        dec hl
        dec hl
        djnz .rx
        pop hl
        ld hl,v_buf
        ld de,$3F00
        ld bc,$4001
        ld a,1                  ; the source in the page
        call jt_vwrite
        ld hl,v_buf+64
        ld de,$3F80
        ld bc,$8001
        ld a,1
        call jt_vwrite
; palchk: A = 0 when the 32 palette bytes at $C5C0 are those of the last upload, else A = 1
; and the copy is updated. The palette upload at $1684 is the game's only CRAM writer.
palchk: ld hl,$C5C0
        ld de,v_pal
        ld b,32
        ld a,(v_pv)
        or a
        jr z,.new
.cmp:   ld a,(de)
        cp (hl)
        jr nz,.new
        inc hl
        inc de
        djnz .cmp
        xor a
        jp leave
.new:   ld hl,$C5C0
        ld de,v_pal
        ld bc,32
        ldir
        ld a,1
        ld (v_pv),a
        jp leave

; tstr: in place of $3AD2-$3AE9: to VRAM $0380, D runs of 64 bytes from HL (D = 0 is 256;
; the game's CALL $C190 loop), then 2 runs more (the two CALL $1693), all one after the
; other in the source and in VRAM: N = 2 * D + 4 tiles. Slot 2 holds the bank the game put
; there at $3ACF. The game writes the same bytes again in most frames, so tstr writes only
; the tiles that differ from the runtime's VRAM copy, one jt_vwrite for each group of
; changed tiles (dwr), and leaves the VDP state as the game's whole write would. Under 512
; tile bytes the runtime converts the tiles in the once-a-frame work, after the copper list
; for the locked panel, and not at the end of the write, which then delays that list.
; A block that dwr cannot take (D = 0 or over 100, a source below $4000, which slot 0 or
; this page would hide) is written whole. Return as $3AE9 does: HL past the last byte,
; D = 0, C = $BE. Runtime internals used: cur_mmu, vdp_addr, vdp_code, vdp_latch,
; vdp_rbuf and the VRAM copy (SHADOW_PAGE, pages 28-29), in dwr.
tstr:   call enter
        ld a,d
        ld (v_r),a
        or a
        jr z,.full
        cp 101
        jr nc,.full
        ld a,h
        cp $40
        jr c,.full
        ld a,d                  ; N = 2 * D + 4
        add a,a
        add a,4
        ld c,a
        ld b,0
        push hl
        push bc
        ld de,$0380
        xor a                   ; the source as the game sees it
        ld (vl_a),a
        ld a,32
        ld (dw_u),a
        xor a                   ; a run for each group of changed tiles
        ld (dw_g),a
        call dwr
        pop hl                  ; HL past the last byte: source + 32 * N
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        pop de
        add hl,de
        jr .ret
.full:  ld ix,64
        ld iy,64
        ld c,d                  ; runs (0 is 256)
        ld b,64
        ld de,$0380
        xor a
        call jt_vwrite
        push hl                 ; HL, DE += runs * 64
        ld a,(v_r)
        ld l,a
        ld h,0
        or a
        jr nz,.r1
        inc h
.r1:    add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ex de,hl                ; DE = runs * 64
        pop hl
        add hl,de
        push hl
        ld hl,$0380
        add hl,de
        ex de,hl                ; DE = $0380 + runs * 64
        pop hl
        ld bc,$4002             ; 2 runs of 64
        xor a
        call jt_vwrite
        ld de,128
        add hl,de
.ret:   ld d,0
        ld c,$BE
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

; dwr: BC units of (dw_u) bytes from HL to VRAM from DE, writing only the runs of units that
; differ from the VRAM copy (pages 28-29, the runtime's SHADOW_PAGE, mapped into slot 0).
; A run goes on over up to (dw_g) unchanged units. The source is at $4000 or above, or in
; this page (vl_a); the block is inside one 8K page of VRAM. Leaves the VDP state as the
; game's writes of the whole block would: the address after it, code 1, the latch clear,
; the read buffer the last byte. Interrupts off. Changes every register.
dwr:    ld (dw_n),bc
        ld (dw_vr),de
        ld a,d
        rlca
        rlca
        rlca
        and 1
        add a,28
        ld (dw_pg),a
        ld a,d
        and $1F
        ld d,a                  ; DE = the VRAM copy at slot 0
        xor a
        ld (dw_in),a
        call dw_map
.unit:  push hl
        push de
        ld a,(dw_u)
        ld b,a
.cmp:   ld a,(de)
        cp (hl)
        jr nz,.diff
        inc hl
        inc de
        djnz .cmp
        pop de                  ; the unit is unchanged
        pop hl
        ld a,(dw_in)
        or a
        jr z,.adv
        ld a,(dw_gc)
        inc a
        ld (dw_gc),a
        ld c,a
        ld a,(dw_g)
        cp c
        jr nc,.adv
        call dw_flush           ; more than (dw_g) unchanged units: the run ends
        jr .adv
.diff:  pop de
        pop hl
        ld a,(dw_in)
        or a
        jr nz,.ext
        inc a
        ld (dw_in),a
        ld (dw_rs),hl
        ld (dw_rd),de
.ext:   xor a
        ld (dw_gc),a
        ld a,(dw_u)             ; the run ends after this unit
        add a,l
        ld c,a
        ld a,h
        adc a,0
        ld b,a
        ld (dw_re),bc
.adv:   ld a,(dw_u)
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        ld a,(dw_u)
        add a,e
        ld e,a
        adc a,d
        sub e
        ld d,a
        ld bc,(dw_n)
        dec bc
        ld (dw_n),bc
        ld a,b
        or c
        jr nz,.unit
        ld a,(dw_in)
        or a
        call nz,dw_flush
        ld a,(cur_mmu+0)        ; the game's page back in slot 0
        db $ED,$92,$50          ; nextreg $50,a
        ld a,(dw_vr+1)          ; the address after the block
        and $20
        add a,d
        and $3F
        ld d,a
        ld (vdp_addr),de
        dec hl
        ld a,(hl)
        ld (vdp_rbuf),a
        ld a,1
        ld (vdp_code),a
        xor a
        ld (vdp_latch),a
        ret
; dw_flush: write the open run from (dw_rs) to (dw_re), then map the VRAM copy again. Keeps
; DE, HL.
dw_flush:
        push de
        push hl
        xor a
        ld (dw_in),a
        ld a,(cur_mmu+0)
        db $ED,$92,$50          ; nextreg $50,a
        ld hl,(dw_re)
        ld de,(dw_rs)
        or a
        sbc hl,de
        ld b,h
        ld c,l
        ld hl,(dw_rd)           ; slot 0 offset to the VRAM address
        ld a,(dw_vr+1)
        and $20
        or h
        ld d,a
        ld e,l
        ld hl,(dw_rs)
        ld a,(dw_u)
        cp 32
        jr nz,.lin
        ld a,c                  ; tiles: BC / 32 runs of 32 bytes in one call, so the
        srl b                   ; once-a-frame work cannot run between two parts
        rra
        srl b
        rra
        srl b
        rra
        srl b
        rra
        srl b
        rra
        ld c,a
        ld b,32
        ld ix,32
        ld iy,32
        ld a,(vl_a)
        call jt_vwrite
        jr .done
.lin:   call vlin
.done:  pop hl
        pop de
dw_map: ld a,(dw_pg)
        db $ED,$92,$50          ; nextreg $50,a
        ret

; vlin: BC bytes (1 to 65535) from HL to VRAM from DE, with jt_vwrite (vl_a: 0 the source
; as the game sees it, 1 this page). Changes AF, BC, DE, HL, IX, IY.
vlin:   ld a,c
        ld (vl_c),a
        ld a,b
        or a
        jr z,.rest
        ld c,b                  ; B runs of 256 bytes
        ld b,0
        ld ix,256
        ld iy,256
        ld a,(vl_a)
        call jt_vwrite
        ld a,h
        add a,c
        ld h,a
        ld a,d
        add a,c
        ld d,a
.rest:  ld a,(vl_c)
        or a
        ret z
        ld b,a
        ld c,1
        ld ix,0
        ld iy,0
        ld a,(vl_a)
        jp jt_vwrite

dw_n:   dw 0
dw_vr:  dw 0
dw_pg:  db 0
dw_u:   db 0
dw_g:   db 0
dw_gc:  db 0
dw_in:  db 0
dw_rs:  dw 0
dw_rd:  dw 0
dw_re:  dw 0
vl_c:   db 0
vl_a:   db 0

v_a:    db 0
v_ie:   db 0
v_r:    db 0
v_pv:   db 0
v_pal:  ds 32
v_hl:   dw 0
v_sp:   dw 0
        ds 64
v_stk:
v_buf:  ds 192
endpage
