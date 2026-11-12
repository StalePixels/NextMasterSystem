# Fire & Forget II (Europe), CRC32 F6AD7B1D, 256K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the vector. The game starts at
#   $0003. The game has no RST $00 and no jump to $0000 of its own.
# - The road and the sky bands scroll line by line. The frame handler ($390A) writes
#   register 10 = $17; the line interrupt handler (copied from ROM $3B38 to $CD77) then
#   sets register 8 and register 10 for eight bands from the tables at $DD08 and $DD00,
#   and from line 143 register 8 on every line from the table at $DE00. The rastercode
#   routine works out the same 192 values from RAM once a frame, only while ($C807) is 0
#   (the road screen); a table on the other screens stops the start-up. The sites of the
#   copied code are patched in the ROM source and keep their plain inline code.
# - Object handlers: $098A calls through the table at $09A4 (8-byte records). Its
#   targets $0F78, $0FC6, $0FF9, $1035, $106B, $16DA and $16EA, scanned with --entry,
#   hold no I/O and no mapper store.
# - $31B7 is the return of the string printer $31A7 (inline strings).
# - The power-on LDIR at $008E writes $00, $00, $01, $02 to $FFFC-$FFFF, the mapping the
#   runtime starts with: left as it is.
# - Unused code (no call, jump or address word in code names it): the VRAM fill at $38DF
#   ($38E6 and $38ED to the byte scan), the sprite end at $3B31 ($3B33) and the PSG write
#   at $40A9 ($40AE, $40B8).
# - Banks 2-15 hold data only: no call or jump goes into slot 2. The byte scan rows there
#   are data (bank 2 is the music).
# - A life lost ($0620) flashes the screen white: $0634 turns the display off with border
#   colour 2, $0642 calls $3513, which flips the palette bit of 384 name table entries from
#   VRAM $3A80 (a read and a write of each), $0645 waits 16,400 passes of DEC DE; LD A,E;
#   OR D; JR NZ (26 cycles a pass, about 1,870 lines of 228 cycles), and after a frame wait
#   $0651 writes border colour 1 and $0655 turns the display on. On the Master System the
#   writes come below the picture, and the screen is white for whole frames. On the Next the
#   delay loop ran about 8 times faster, $3513 took about 5 frames through the runtime, and
#   the frame handler before each write ends in the next picture: the flash had the wrong
#   length, and its first and last frames were half drawn. $0634 and $0651 jump to offw and
#   onw, in the unused bytes at $003C-$0065, which far-call page 0 wbot (wait for the Next's
#   line to leave the picture, line 192 or more) before the game's own writes. $063C
#   far-calls page 0 flip in place of the call to $3513, and $0645 far-calls page 0 dly,
#   which waits until the Next's line counter has run 1,870 lines. Interrupts are off from
#   $0633 to $064D; onw turns them off for the wait, and the game's RST $20 turns them on.
# - The message box shows the distance digits in row 1 (VRAM $395C-$3965) only with message 0.
#   The frame handler's message writer ($2F03, from $3AF1) writes a new message's four rows
#   of 7 cells (from $2F2B, through $2EC1 and $2EA8) below the picture; message 0's row 1 is
#   spaces, and the game writes the digits at $3373 in its next step. On the Master System
#   that comes before the picture reaches row 1. On the Next the writer's 28 cells through
#   the runtime ran on to line 18 of the next picture, the digits came later still, and they
#   were blank for one frame at each new message 0. $2F2B far-calls page 0 msg, which writes
#   the four rows with one jt_vwrite call and, for message 0, the digits from $CD60-$CD62 in
#   row 1 in place of the spaces, as $3373 writes them.
name Fire & Forget II
cart F6AD7B1D
hz 50		; No-Intro region Europe
# No free RST vector: $0000-$0002 (DI; IM 1) becomes the vector,
# the game starts at $0003 (the framework does DI and IM 2).
vector 00 io
start 0003
# The life-lost flash (see the header): the display writes wait below the picture, $3513
# runs in page code, the delay loop runs by the Next's line count.
asm 00634 4   ; LD DE,$81A0 : RST $10 (display off, interrupts off)
    jp offw
endasm
asm 0063C 9   ; LD DE,$3A80 : LD BC,$0180 : CALL $3513
    rst $00
    db far_io, pg_flip, ent_flip
endasm
asm 00645 8   ; LD DE,$4010 : DEC DE : LD A,E : OR D : JR NZ,$0648
    rst $00
    db far_io, pg_dly, ent_dly
    ld de,0                  ; DE and A as the loop leaves them, Z set
    xor a
endasm
asm 00651 8   ; LD DE,$8701 : RST $20 : LD DE,$81E0 : RST $20 (border 1, display on)
    jp onw
endasm
asm 02F2B 24  ; LD C,$01 ... RET: the message writer's four rows (see the header)
    rst $00
    db far_io, pg_msg, ent_msg
    ret
endasm
label offw 0003C
label onw 00047
asm 0003C 11  ; unused bytes after the interrupt vector: offw
    rst $00
    db far_io, pg_wbot, ent_wbot
    ld de,$81A0
    rst $10
    jp $0638
endasm
asm 00047 16  ; unused bytes: onw
    di
    rst $00
    db far_io, pg_wbot, ent_wbot
    ld de,$8701
    rst $10                  ; border 1, interrupts still off
    ld de,$81E0
    rst $20                  ; DI : display on : EI, as at $0658
    jp $0659
endasm
site 00011   ; OUT ($BF),A
site 00014   ; OUT ($BF),A
site 00022   ; OUT ($BF),A
site 00025   ; OUT ($BF),A
site 00268   ; OUT ($7F),A
site 003C4   ; IN A,($DC)
site 02CA8   ; IN A,($DC)
site 02CC4   ; IN A,($DC)
site 02D47   ; OUT ($BE),A
site 02D4B   ; OUT ($BE),A
site 02EBA   ; OUT ($BE),A
site 02EBE   ; OUT ($BE),A
site 031CC   ; OUT ($BE),A
site 031D0   ; OUT ($BE),A
site 031D7   ; OUT ($BE),A
site 031DB   ; OUT ($BE),A
site 031F2   ; OUT ($BE),A
site 031F6   ; OUT ($BE),A
site 031FD   ; OUT ($BE),A
site 03201   ; OUT ($BE),A
site 03211   ; OUT ($BE),A
site 03215   ; OUT ($BE),A
site 03233   ; OUT ($BF),A
site 03236   ; OUT ($BF),A
site 0323A   ; OUT ($BE),A
site 0323E   ; OUT ($BE),A
site 03249   ; OUT ($BF),A
site 0324C   ; OUT ($BF),A
site 03250   ; OUT ($BE),A
site 03254   ; OUT ($BE),A
site 0325C   ; OUT ($BF),A
site 0325F   ; OUT ($BF),A
site 03263   ; OUT ($BE),A
site 03267   ; OUT ($BE),A
site 0327B   ; OUT ($BE),A
site 0327F   ; OUT ($BE),A
site 03283   ; OUT ($BE),A
site 03287   ; OUT ($BE),A
site 03292   ; OUT ($BE),A
site 03296   ; OUT ($BE),A
site 0329A   ; OUT ($BE),A
site 0329E   ; OUT ($BE),A
site 032BB   ; OUT ($BF),A
site 032BE   ; OUT ($BF),A
site 032C2   ; OUT ($BE),A
site 032C6   ; OUT ($BE),A
site 032D1   ; OUT ($BF),A
site 032D4   ; OUT ($BF),A
site 032D8   ; OUT ($BE),A
site 032DC   ; OUT ($BE),A
site 032E4   ; OUT ($BF),A
site 032E7   ; OUT ($BF),A
site 032EB   ; OUT ($BE),A
site 032EF   ; OUT ($BE),A
site 03303   ; OUT ($BE),A
site 03307   ; OUT ($BE),A
site 0330B   ; OUT ($BE),A
site 0330F   ; OUT ($BE),A
site 0331A   ; OUT ($BE),A
site 0331E   ; OUT ($BE),A
site 03322   ; OUT ($BE),A
site 03326   ; OUT ($BE),A
site 03343   ; OUT ($BF),A
site 03346   ; OUT ($BF),A
site 0334A   ; OUT ($BE),A
site 0334E   ; OUT ($BE),A
site 0335D   ; OUT ($BF),A
site 03360   ; OUT ($BF),A
site 03364   ; OUT ($BE),A
site 03368   ; OUT ($BE),A
site 03387   ; OUT ($BE),A
site 0338B   ; OUT ($BE),A
site 03392   ; OUT ($BE),A
site 03396   ; OUT ($BE),A
site 033A6   ; OUT ($BE),A
site 033AA   ; OUT ($BE),A
site 033BB   ; OUT ($BE),A
site 033BF   ; OUT ($BE),A
site 033CA   ; OUT ($BE),A
site 033CE   ; OUT ($BE),A
site 03487   ; IN A,($DC)
site 03518   ; IN A,($BE)
site 03521   ; OUT ($BE),A
site 03560   ; IN A,($7E)
site 0356D   ; OUT ($BE),A
site 03595   ; OUT ($BE),A
site 03628   ; OUT (C),A
site 0362E   ; OUT (C),A
site 03646   ; OUT (C),A
site 03649   ; OUT (C),E
site 0372A   ; OUT ($BE),A
site 03733   ; OUT ($BE),A
site 03737   ; OUT ($BE),A
site 0373D   ; OUT ($BE),A
site 03741   ; OUT ($BE),A
site 03747   ; OUT ($BE),A
site 0374B   ; OUT ($BE),A
site 03750   ; OUT ($BE),A
site 03754   ; OUT ($BE),A
site 0375A   ; OUT ($BE),A
site 0375E   ; OUT ($BE),A
site 03764   ; OUT ($BE),A
site 03768   ; OUT ($BE),A
site 0376D   ; OUT ($BE),A
site 03771   ; OUT ($BE),A
site 03777   ; OUT ($BE),A
site 0377B   ; OUT ($BE),A
site 03781   ; OUT ($BE),A
site 03785   ; OUT ($BE),A
site 03851   ; OUT (C),A
site 03853   ; OUT (C),B
site 03864   ; OUT (C),A
site 03869   ; OUT (C),B
site 03884   ; OUT (C),A
site 03886   ; OUT (C),E
site 038D3   ; OUT ($BE),A
site 0390C   ; IN A,($BF)
site 03912   ; IN A,($DD)
site 0391E   ; OUT ($BF),A
site 03922   ; OUT ($BF),A
site 03926   ; OUT ($BF),A
site 0392D   ; OUT ($BF),A
# The frame handler turns the display off at $3936 (register 1 = $A0) before its sprite
# and tile uploads, for VRAM access speed, and on again at $3A2E. On the Master System both
# writes come below the picture; on the Next the handler runs into the next picture and the
# off write blanks its top lines. The Next needs no display off for VRAM speed: the write
# is left out.
asm 03936 8   ; LD A,$A0 : OUT ($BF),A : LD A,$81 : OUT ($BF),A
    nop
endasm
site 03953   ; OUTI
site 03955   ; OUTI
site 03964   ; OUTI
site 0396C   ; OUT (C),A
site 0398E   ; OUTI
site 03990   ; OUTI
site 03992   ; OUTI
site 03994   ; OUTI
site 03996   ; OUTI
site 03998   ; OUTI
site 0399A   ; OUTI
site 0399C   ; OUTI
site 0399E   ; OUTI
site 039A0   ; OUTI
site 039A2   ; OUTI
site 039A4   ; OUTI
site 039A6   ; OUTI
site 039A8   ; OUTI
site 039AA   ; OUTI
site 039AC   ; OUTI
site 039AE   ; OUTI
site 039B0   ; OUTI
site 039B2   ; OUTI
site 039B4   ; OUTI
site 039B6   ; OUTI
site 039B8   ; OUTI
site 039BA   ; OUTI
site 039BC   ; OUTI
site 039BE   ; OUTI
site 039C0   ; OUTI
site 039C2   ; OUTI
site 039C4   ; OUTI
site 039C6   ; OUTI
site 039C8   ; OUTI
site 039CA   ; OUTI
site 039CC   ; OUTI
site 039D9   ; OUT ($BF),A
site 039DD   ; OUT ($BF),A
site 039E4   ; OUTI
site 039E6   ; OUTI
site 039E8   ; OUTI
site 039EA   ; OUTI
site 039EC   ; OUTI
site 039EE   ; OUTI
site 039F0   ; OUTI
site 039F2   ; OUTI
site 039F4   ; OUTI
site 039F6   ; OUTI
site 039F8   ; OUTI
site 039FA   ; OUTI
site 039FC   ; OUTI
site 039FE   ; OUTI
site 03A00   ; OUTI
site 03A02   ; OUTI
site 03A04   ; OUTI
site 03A06   ; OUTI
site 03A08   ; OUTI
site 03A0A   ; OUTI
site 03A0C   ; OUTI
site 03A0E   ; OUTI
site 03A10   ; OUTI
site 03A12   ; OUTI
site 03A14   ; OUTI
site 03A16   ; OUTI
site 03A18   ; OUTI
site 03A1A   ; OUTI
site 03A1C   ; OUTI
site 03A1E   ; OUTI
site 03A20   ; OUTI
site 03A22   ; OUTI
site 03A30   ; OUT ($BF),A
site 03A34   ; OUT ($BF),A
site 03AA1   ; OUTI
site 03AA3   ; OUTI
site 03AA5   ; OUTI
site 03AA7   ; OUTI
site 03AA9   ; OUTI
site 03AAB   ; OUTI
site 03AAD   ; OUTI
site 03AAF   ; OUTI
site 03AB1   ; OUTI
site 03AB3   ; OUTI
site 03AB5   ; OUTI
site 03AB7   ; OUTI
site 03AB9   ; OUTI
site 03ABB   ; OUTI
site 03ABD   ; OUTI
site 03ABF   ; OUTI
site 03AC1   ; OUTI
site 03AC3   ; OUTI
site 03AC5   ; OUTI
site 03AC7   ; OUTI
site 03AC9   ; OUTI
site 03ACB   ; OUTI
site 03ACD   ; OUTI
site 03ACF   ; OUTI
site 03AD1   ; OUTI
site 03AD3   ; OUTI
site 03AD5   ; OUTI
site 03AD7   ; OUTI
site 03AD9   ; OUTI
site 03ADB   ; OUTI
site 03ADD   ; OUTI
site 03ADF   ; OUTI
# The frame handler waits at $3B05 for V counter $E0-$F2, below the picture, before it
# writes CRAM entries 12-15 (the road stripes, shown only on lines 176-191). On the Next its
# work before the wait ends past that range in most frames, and the wait would run into the
# next frame: one game step in 4 frames, not 2 as on a Master System. The cave does not
# wait; the writes come below the picture or early in the next one, above line 176.
asm 03B05 6   ; IN A,($7E) : CP $E0 : JR C,$3B05
    nop
endasm
site 03B18   ; OUT ($BF),A
site 03B1C   ; OUT ($BF),A
site 03B1F   ; OUT ($BE),A
site 03B23   ; OUT ($BE),A
site 03B27   ; OUT ($BE),A
site 03B2B   ; OUT ($BE),A
site 03B38   ; IN A,($7E)
site 03B45   ; OUT ($BF),A
site 03B49   ; OUT ($BF),A
site 03B5B   ; OUT ($BF),A
site 03B5F   ; OUT ($BF),A
site 03B66   ; OUT ($BF),A
site 03B6A   ; OUT ($BF),A
# The line interrupt handler at $CD77 is copied from ROM $3B38-$3B6F; its I/O is patched
# in the ROM source. With the raster hook its interrupts are not delivered.
plain 03B45
plain 03B49
plain 03B5B
plain 03B5F
plain 03B66
plain 03B6A
rastercode fire-and-forget-ii-raster.asm
site 03BD6   ; OUT ($7F),A
site 03DBE   ; OUT ($7F),A
site 03DFB   ; OUT ($7F),A
site 03E05   ; OUT ($7F),A
site 03E5E   ; OUT ($7F),A
site 03EF2   ; OUT ($7F),A
site 03EF6   ; OUT ($7F),A
site 03F5F   ; OUT ($7F),A
site 0407C   ; OUT ($7F),A
site 0407F   ; OUT ($7F),A
site 040A2   ; OTIR
site 040C4   ; OTIR
site 040C6   ; IN A,($7E)
site 040D6   ; OTIR
mapldk 001D2   # LD HL,$FFFC; LD (HL),$00
maphl 001D8   # LD (HL),$00, HL = $FFFD
maphl 001DB   # LD (HL),$01, HL = $FFFE
maphl 001DE   # LD (HL),$02, HL = $FFFF
mapst 0355C   ; LD ($FFFF),A
mapst 03704   ; LD ($FFFF),A
mapst 0378F   ; LD ($FFFF),A
mapst 037C9   ; LD ($FFFF),A
mapst 037D1   ; LD ($FFFF),A
mapst 037DF   ; LD ($FFFF),A
mapst 037ED   ; LD ($FFFF),A
mapst 037FB   ; LD ($FFFF),A
mapst 03828   ; LD ($FFFF),A
mapst 03989   ; LD ($FFFF),A
mapst 03A28   ; LD ($FFFF),A
mapst 03A4B   ; LD ($FFFF),A
mapst 03AE5   ; LD ($FFFF),A
mapst 03D2C   ; LD ($FFFF),A
mapst 03D6E   ; LD ($FFFF),A
mapst 03E46   ; LD ($FFFF),A
mapst 03E7F   ; LD ($FFFF),A

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Fire _ Forget II (Europe).cht, "Infinite Lives" (also the Action Replay file): RAM $CE7F is
# the life count; held at 5 the count never falls, also when the fuel runs out
poke "Infinite lives"
ar 00CE-7F05
endpoke

# Fire _ Forget II (Europe).cht, "Infinite Fuel" (also the Action Replay file): RAM $CD56 is
# the fuel, $20 at most; held at $1F it never runs out
poke "Infinite fuel"
ar 00CD-561F
endpoke

# Fire _ Forget II (Europe).cht, "Infinite Flying" (also the Action Replay file): RAM $CD57 is
# the flying gauge (the K gauge); it falls while the car is airborne and a flight ends when it
# reaches 0. Held at $24 the gauge stays full and flights go on
poke "Infinite flying"
ar 00CD-5724
endpoke

# Fire _ Forget II (Europe).cht, "Infinite Rockets" (also the Action Replay file): RAM $CD5E is
# the rocket count; held at $0D it never falls
poke "Infinite rockets"
ar 00CD-5E0D
endpoke

page 0 wbot dly flip msg
; wbot: waits until the Next draws line 192 or later, below the picture (NextRegs $1E and $1F).
; dly: waits until the Next's line counter has run 1,870 lines (16,400 passes of 26 cycles at
; 228 cycles a line, the delay loop at $0645), modulo 311 lines, the 50 Hz frame.
; flip: in place of LD DE,$3A80; LD BC,$0180; CALL $3513, which flips bit 4 (the palette
; select) of the 384 name table entries from VRAM $3A80, one VRAM read and one write each
; (about 5 frames through the runtime). flip takes the 768 bytes from the VRAM copy, flips
; the second byte of each entry and writes them back with one jt_vwrite call. It returns
; BC = 0, DE = $7D81, A = 0 and Z as $3513 leaves them; the VDP address is past the last
; byte, as after $3513's last write. Runtime internals used: SHADOW_PAGE (28; VRAM
; $2000-$3FFF is page 29).
; All three are called with interrupts off and keep them off, and run on the page's own
; stack. wbot and dly keep BC, DE and HL; A and F change.
wbot:   ld (gsp),sp
        ld sp,stk_top
        push bc
        push hl
wb1:    call rdln
        ld a,h
        or a
        jr nz,wb_x              ; lines 256-310
        ld a,l
        cp 192
        jr c,wb1
wb_x:   pop hl
        pop bc
        ld sp,(gsp)
        ret

dly:    ld (gsp),sp
        ld sp,stk_top
        push bc
        push de
        push hl
        call rdln
        ld (lprev),hl
        ld hl,1870
        ld (left),hl
dl1:    call rdln
        ld de,(lprev)
        ld (lprev),hl
        or a
        sbc hl,de               ; the lines since the last read
        jr nc,dl2
        ld de,311
        add hl,de
dl2:    ex de,hl
        ld hl,(left)
        or a
        sbc hl,de
        jr c,dl3
        jr z,dl3
        ld (left),hl
        jr dl1
dl3:    pop hl
        pop de
        pop bc
        ld sp,(gsp)
        ret

flip:   ld (gsp),sp
        ld sp,stk_top
        push hl
        push ix
        push iy
        ld bc,$243B             ; the page in slot 0
        ld a,$50
        out (c),a
        inc b
        in a,(c)
        ld (m0),a
        db $ED,$91,$50,29       ; nextreg $50,29: VRAM $2000-$3FFF at $0000
        ld hl,$1A80
        ld de,vbuf
        ld bc,768
        ldir
        ld a,(m0)
        db $ED,$92,$50          ; nextreg $50,a
        ld hl,vbuf+1
        ld de,384
fl1:    ld a,(hl)
        xor $10
        ld (hl),a
        inc hl
        inc hl
        dec de
        ld a,d
        or e
        jr nz,fl1
        ld hl,vbuf
        ld de,$3A80
        ld bc,$0003             ; 3 runs of 256 bytes
        ld ix,256
        ld iy,256
        ld a,1                  ; the source is in this page
        call jt_vwrite
        pop iy
        pop ix
        pop hl
        ld sp,(gsp)
        ld bc,0
        ld de,$7D81
        xor a
        ret

; msg: in place of $2F2B-$2F42, which writes the message at HL (28 characters) into the message
; box, rows 1-4, columns 13-19 of the name table at $3900, a cell for each character as $2EA8
; gives it (space $BC, below 'A' + $A5, else + $9E; attribute $08). For message 0 (($C162) = 0)
; row 1 gets the distance digits in columns 14-18, as $3373 writes them: the nibbles of $CD60,
; $CD61 and the high nibble of $CD62, each + $0B. One jt_vwrite call writes the 56 bytes.
; Returns HL past the text, BC = 5, DE = $0D04, A = 5 with Z and NC, and ($C15F) = $7A1A, as
; the loop leaves them. Called with interrupts off (the frame handler); runs on the page's own
; stack. The text is in $2000-$3FFF: read with jt_peek.
msg:    ld (gsp),sp
        ld sp,stk_top
        push ix
        push iy
        ld de,mbuf
        ld b,28
ms1:    call jt_peek
        inc hl
        cp $20
        jr nz,ms2
        ld a,$BC
        jr ms4
ms2:    cp $41
        jr nc,ms3
        add a,$A5
        jr ms4
ms3:    add a,$9E
ms4:    ld (de),a
        inc de
        ld a,$08
        ld (de),a
        inc de
        djnz ms1
        push hl
        ld a,($C162)
        or a
        jr nz,ms6
        ld hl,$CD60
        ld de,mbuf+2            ; row 1, column 14
        ld b,2
ms5:    call dhi
        ld a,(hl)
        and $0F
        call dput
        inc hl
        djnz ms5
        call dhi
ms6:    ld hl,mbuf
        ld de,$395A             ; row 1, column 13
        ld bc,$0E04             ; 4 runs of 14 bytes
        ld ix,14
        ld iy,64
        ld a,1                  ; the source is in this page
        call jt_vwrite
        ld hl,$7A1A             ; the last cursor, row 4, as $2EC1 keeps it
        ld ($C15F),hl
        pop hl
        pop iy
        pop ix
        ld sp,(gsp)
        ld bc,5
        ld de,$0D04
        ld a,5
        cp 5
        ret
dhi:    ld a,(hl)
        rrca
        rrca
        rrca
        rrca
        and $0F
dput:   add a,$0B
        ld (de),a
        inc de
        inc de
        ret

; rdln: HL = the line the Next draws (0-310), read until two reads of the low byte agree.
; Changes A, F, BC.
rdln:   ld bc,$243B
r_a:    ld a,$1F
        out (c),a
        inc b
        in l,(c)
        dec b
        ld a,$1E
        out (c),a
        inc b
        in h,(c)
        dec b
        ld a,$1F
        out (c),a
        inc b
        in a,(c)
        dec b
        cp l
        jr nz,r_a
        ld a,h
        and 1
        ld h,a
        ret

left:   dw 0
lprev:  dw 0
gsp:    dw 0
m0:     db 0
        ds 32
stk_top:
vbuf:   ds 768
mbuf:   ds 56
endpage
