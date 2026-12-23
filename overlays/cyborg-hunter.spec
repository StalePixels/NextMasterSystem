# Cyborg Hunter (USA, Europe, Brazil) (En), CRC32 908E7524, 128K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the io vector, and the game starts at
#   $0003. The game has no RST $00 and no jump or call to $0000 of its own.
# - The mapper stores $7827, $7B5B, $7B7D, $7BCB and $7BDB, which no scanned path reaches,
#   are real code: $7825 is called from $7677, and $7B56 is a screen load that runs on into
#   $7B80. A rescan with $7825, $7ADD and $7B24 as entry points finds no other I/O site.
# - The scan's stores into $0000-$BFFF at $3030-$3090 and $7344 are in movement data ($3010
#   and $733C, stored as pointers at $6E83 and $078D) read as code; they need no line.
# - In play the frame event writes register 8 = 0 for the radar and status lines, and the
#   line event of line 79 (register 10 = $4F) writes register 8 from $C018 for the play area
#   below ($0453). hsplit gives the play area its own map columns; without it the play
#   area's right column showed the map columns of H 0.
# - Through the runtime the register 8 write of $0453 landed 3-4 lines late, and a write in
#   line 80 itself leaves part of line 80 at the old H: hsplit moves the copper's map switch
#   column only for the lines below the write. The five places that write register 10 = $4F
#   write $4A, so the event comes at line 74, and the cave at $0453 far-calls page 2 hw1 and
#   hw2, which hold the second byte of the write until the Next draws line 79.
# - The frame interrupt routine's tile upload $1B85-$2045 (18 tiles, unrolled OUTI and OUT
#   ($BE),A) runs with interrupts off. Through the traps it took about 8 Next lines a tile, so
#   the line event came up to 36 lines late and the play area's split with it. A cave at $1B85
#   far-calls page 3 tup, which writes the tiles with jt_vwrite, and goes on at $2046. The
#   sites $1B93-$2044 stay patched, but nothing reaches them.
# - $0487 is the Sega planar RLE tile unpacker (jr-z form), with RST $28 setting the VRAM
#   address before every data byte: three traps a byte. The library page rle_tiles does the
#   4-plane entry $0487. Its cave covers the entry $0489, where two callers ($5ABB, $7B9A)
#   come with B planes from 1 to 4; they call the $FF filler at $0053 instead, which does
#   $0489's three instructions and jumps to $048C. The game's interrupt code writes only
#   $FFFF, as rle_tiles needs.
# - $04BE copies BC bytes from HL to the VRAM address in DE with an OUTI loop ($04C8-$04D1).
#   Screen loads copy up to 4K a call this way, and one call took about 117,000 cycles a 256
#   bytes (frames up to 117%). Page 1 vcopy copies with jt_vwrite, 256 bytes a call.
# - The intro is paced by two busy loops: $0BD2-$0BD8 waits ($D50E) x 26 cycles after each
#   typed character, and $0880-$088A waits B x 340,763 cycles between the robot's steps. On
#   the Next they ran about three times faster, and the intro music went on over the title.
#   Both far-call page 2, which waits the loop's time in the Next's lines (NextRegs $1E and
#   $1F; a line is 1824 cycles at 28 MHz, 65.1 us, the time of 233 cycles at the NTSC
#   Master System's 3.58 MHz). The reference's interrupt code adds about 8.5% to each loop's
#   time (sg1000m3: $1580 units 151,000-159,000 cycles, a step 364,000-373,000), so the line
#   counts carry that share. Interrupts stay as the game has them: the game's interrupt code
#   does not write $FFFD.
name Cyborg Hunter
cart 908E7524
hz any		; No-Intro regions USA, Europe, Brazil
vector 00 io
start 0003
hsplit
poke 000CD 4F 4A     ; register 10 at the frame event in play ($00CC)
poke 00203 4F 4A     ; register 10 in the state handler $01F4
poke 00223 4F 4A     ; register 10 in the state handler $0222
poke 0024E 4F 4A     ; register 10 in the state handler $024D
poke 0027F 4F 4A     ; register 10 in the state handler $027E
asm 00487 5          ; LD B,4 : EX AF,AF' : LD A,B : EX AF,AF': the routine is rle_tiles
    rst $00
    db far_io, pg_rle_tiles, ent_rle_tiles
    ret
endasm
asm 00053 6          ; $FF filler: the entry $0489 with B planes, moved here
    ex af,af'
    ld a,b
    ex af,af'
    jp $048C
endasm
asm 05ABB 3          ; CALL $0489
    call $0053
endasm
asm 07B9A 3          ; CALL $0489
    call $0053
endasm
asm 004C6 12         ; LD C,$BE and the copy loop $04C8-$04D1 (its site $04C8)
    rst $00
    db far_io, pg_vcopy, ent_vcopy
    ret
endasm
asm 00BD2 8          ; LD HL,($D50E) and the busy loop $0BD5-$0BD8: page 2 twait
    ld hl,($D50E)
    rst $00
    db far_io, pg_twait, ent_twait
endasm
asm 00880 12         ; LD DE,$FFFF and the busy loop $0883-$088A, then RET: page 2 dwait
    rst $00
    db far_io, pg_dwait, ent_dwait
    ret
endasm
asm 00453 27         ; the line event's register 8 write $0453-$046D: page 2 hw1 and hw2
    rst $00
    db far_io, pg_hw1, ent_hw1
    jr nz,$046E
    rst $00
    db 5                    ; OUT ($BF),A: the play area's H
    rst $00
    db far_io, pg_hw2, ent_hw2
    rst $00
    db 5                    ; OUT ($BF),A: register 8
    ld a,$7F
    rst $00
    db 5                    ; OUT ($BF),A
    ld a,$8A
    rst $00
    db 5                    ; OUT ($BF),A: register 10
endasm
asm 01B85 14         ; the tile upload's VRAM address $0000, LD C,$BE, XOR A, LD HL,($D440): page 3 tup
    rst $00
    db far_io, pg_tup, ent_tup
    jp $2046
endasm
libpage 0 rle_tiles  ; overlays/lib/rle_tiles.asm
page 1 vcopy
; vcopy: the copy loop of $04BE, run after its RST $28 has set the VRAM address in DE. It
; copies from HL: first B bytes (0 means 256), then 256 bytes A - 1 more times (A = 0 means
; 256 times), as the OUTI loop $04C8-$04D1 does, with one jt_vwrite call a block. The source
; is read as the game sees it. Runs on the game's stack with the game's interrupt state, so
; the frame interrupt can come between the blocks, as during the game's loop; the block count
; is kept on the stack, not in the page, because the game's interrupt code also calls $04BE.
; Leaves HL after the last byte, DE as it was, B = 0, C = $BE, A = 0 and Z set, as the loop
; ends.
vcopy:  push ix
        push iy
        push de
        ld ix,256
        ld iy,256
vc_blk: push af         ; the blocks left, this one included
        ld c,1          ; one run of B bytes
        xor a
        call jt_vwrite
        ld a,b
        or a
        jr z,vc_256
        ld c,b
        ld b,0
        add hl,bc
        ex de,hl
        add hl,bc
        ex de,hl
        jr vc_next
vc_256: inc h
        inc d
vc_next:
        pop af
        ld b,0          ; the next blocks are 256 bytes
        dec a
        jr nz,vc_blk
        pop de
        pop iy
        pop ix
        ld bc,$00BE
        xor a
        ret
endpage
page 2 twait dwait hw1 hw2
; twait: in place of $0BD5-$0BD8, HL x 26 cycles. Waits HL / 8 - HL / 256 lines (HL x 26 x
; 1.085 / 233, the reference's interrupt share included). Returns HL = 0, A = 0, Z set and no
; carry, as the loop leaves them; keeps BC, DE, IX, IY.
; dwait: in place of $0880-$088A, B x 340,763 cycles. Waits B x 1585 lines (B = 0 is 256, as
; DJNZ). Returns B = 0, DE = HL = $FFFF and no carry, as the loop leaves them.
; Both run on the game's stack with the game's interrupt state: the game's handler can run
; between the line reads, and its time counts, as on the Master System.
twait:  call getie
        push de
        ld a,h                  ; A = HL / 256
        srl h
        rr l
        srl h
        rr l
        srl h
        rr l                    ; HL = HL / 8
        ld e,a
        ld d,0
        or a
        sbc hl,de
        pop de
        call lwait
        ld hl,0
        xor a
        ret

dwait:  call getie
dw_l:   ld hl,1585
        call lwait
        djnz dw_l
        ld de,$FFFF
        ld h,d
        ld l,e
        or a
        ret

; getie: ie = 1 when the game has interrupts on (IFF2), else 0; flines = the lines in the
; Next's frame, 264 at 60 Hz (NextReg $05 bit 2) and 311 at 50 Hz. Keeps BC, DE, HL.
getie:  ld a,i
        ld a,0
        jp po,gi1
        inc a
gi1:    ld (ie),a
        push bc
        push hl
        di
        ld bc,$243B
        ld a,$05
        out (c),a
        inc b
        in a,(c)
        ld hl,311
        and 4
        jr z,gi2
        ld hl,264
gi2:    ld (flines),hl
        call ie_on
        pop hl
        pop bc
        ret

; lwait: waits HL lines (none for 0), counted from the Next's line register, so the time of
; interrupts taken in the wait counts. Keeps BC, DE; changes AF, HL.
lwait:  ld a,h
        or l
        ret z
        push bc
        push de
        ld (left),hl
        call rdln
        ld (lprev),hl
lw_l:   call rdln
        ld de,(lprev)
        ld (lprev),hl
        or a
        sbc hl,de               ; the lines since the last read
        jr nc,lw_p
        ld de,(flines)
        add hl,de
lw_p:   ex de,hl
        ld hl,(left)
        or a
        sbc hl,de
        jr c,lw_x
        jr z,lw_x
        ld (left),hl
        jr lw_l
lw_x:   pop de
        pop bc
        ret

; hw1: $0453-$045F up to the first OUT. With ($C04C) not 0, returns NZ, and the cave goes on
; at $046E as the game does; else sets ($C04C) to 1 and returns Z with A = ($C018), the play
; area's H.
hw1:    ld a,($C04C)
        or a
        ret nz
        inc a
        ld ($C04C),a
        ld a,($C018)
        cp a
        ret

; hw2: in the line event, between the two bytes of the register 8 write. Waits while the
; Next draws lines 63-78 and returns A = $88 when it draws line 79 (or later), so the write
; lands in line 79: line 79 keeps the old H, and hsplit moves the copper's map switch column
; from line 80 on. A write in line 80 left line 80's columns between the old and the new switch
; column at the old H. Runs with interrupts off, as the game's handler. Keeps BC, DE, HL.
hw2:    push bc
        push hl
hw_l:   call rdl0
        ld a,h
        or a
        jr nz,hw_x
        ld a,l
        cp 79
        jr nc,hw_x
        cp 79 - 16
        jr nc,hw_l
hw_x:   pop hl
        pop bc
        ld a,$88
        ret

; rdln: HL = the line the Next draws (0 to the frame's last), read twice until both reads
; agree, with interrupts off for the reads only. Changes AF, BC.
rdln:   di
        call rdl0
        jr ie_on

; rdl0: rdln without the interrupt state.
rdl0:   ld bc,$243B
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

ie_on:  ld a,(ie)
        or a
        ret z
        ei
        ret

left:   dw 0
lprev:  dw 0
flines: dw 0
ie:     db 0
endpage
page 3 tup
; tup: the tile upload $1B85-$2045 of the frame routine $1B77, after its bank 3 write. 18 tiles
; of 24 bytes, from the pointers at $D440-$D463, go to VRAM $0000-$023F, each tile row as its
; three source bytes and a 0. The tiles are built in t_buf, read as the game sees them (with
; jt_peek for a source in $2000-$3FFF), and written with one jt_vwrite call of three runs of 192
; bytes: runs of 3 bytes cost the runtime as much as the traps. The game's interrupt code runs
; this with interrupts off. Returns HL after the last tile's source, B as the 432 OUTI leave it,
; C = $BE, A = 0, and DE, IX and IY as they were, for the game's $2046.
tup:    ld (t_ix),ix
        ld (t_iy),iy
        ld (t_de),de
        ld a,b
        sub 432 & $FF
        ld (t_b),a
        ld de,t_buf
        ld ix,$D440             ; the tile pointers
        ld a,18
tu_t:   ld (t_n),a
        ld l,(ix+0)
        ld h,(ix+1)             ; the tile's source
        inc ix
        inc ix
        ld a,h
        and $E0
        cp $20
        jr z,tu_pk              ; in the page's slot
        ld a,8
tu_r:   ldi
        ldi
        ldi
        ex de,hl
        ld (hl),0
        ex de,hl
        inc de
        dec a
        jr nz,tu_r
        jr tu_nx
tu_pk:  ld b,8
tu_pr:  ld c,3
tu_pb:  call jt_peek
        ld (de),a
        inc hl
        inc de
        dec c
        jr nz,tu_pb
        xor a
        ld (de),a
        inc de
        djnz tu_pr
tu_nx:  ld a,(t_n)
        dec a
        jr nz,tu_t
        ld (t_end),hl
        ld hl,t_buf
        ld de,0
        ld bc,$C003             ; 3 runs of 192 bytes
        ld ix,192
        ld iy,192
        ld a,1                  ; the source in this page
        call jt_vwrite
        ld hl,(t_end)
        ld de,(t_de)
        ld ix,(t_ix)
        ld iy,(t_iy)
        ld a,(t_b)
        ld b,a
        ld c,$BE
        xor a
        ret

t_ix:   dw 0
t_iy:   dw 0
t_de:   dw 0
t_end:  dw 0
t_b:    db 0
t_n:    db 0
t_buf:  ds 576
endpage
site 0002A   ; OUT ($BF),A
site 0002D   ; OUT ($BF),A
site 00039   ; IN A,($BF)
site 000BF   ; OUT ($BF),A
site 000C3   ; OUT ($BF),A
site 000CE   ; OUT ($BF),A
site 000D2   ; OUT ($BF),A
site 001F5   ; OUT ($BF),A
site 001F9   ; OUT ($BF),A
site 00204   ; OUT ($BF),A
site 00208   ; OUT ($BF),A
site 00224   ; OUT ($BF),A
site 00228   ; OUT ($BF),A
site 0022E   ; OUT ($BF),A
site 00232   ; OUT ($BF),A
site 0024F   ; OUT ($BF),A
site 00253   ; OUT ($BF),A
site 00259   ; OUT ($BF),A
site 0025D   ; OUT ($BF),A
site 00280   ; OUT ($BF),A
site 00284   ; OUT ($BF),A
site 0028A   ; OUT ($BF),A
site 0028E   ; OUT ($BF),A
site 002B0   ; OUT ($BF),A
site 002B4   ; OUT ($BF),A
site 002BA   ; OUTI
site 002CA   ; OUT ($BF),A
site 002CE   ; OUT ($BF),A
site 002D4   ; OTIR
site 002D8   ; OUT ($BF),A
site 002DC   ; OUT ($BF),A
site 002E3   ; OTIR
site 002F0   ; OUT ($BF),A
site 002F4   ; OUT ($BF),A
site 002F9   ; OUT ($BE),A
site 00306   ; OUT ($BF),A
site 0030A   ; OUT ($BF),A
site 0030F   ; OUT ($BE),A
site 00329   ; OUT (C),E
site 0032B   ; OUT (C),D
site 0032F   ; OUT (C),A
site 00331   ; OUTI
site 00333   ; OUT (C),A
site 00335   ; OUT (C),A
site 0033B   ; OUT ($BF),A
site 0033F   ; OUT ($BF),A
site 0034A   ; OUT ($BF),A
site 0034D   ; OUT ($BF),A
site 00352   ; OUTI
site 00354   ; OUTI
site 00356   ; OUTI
site 00358   ; OUTI
site 0035A   ; OUTI
site 0035C   ; OUTI
site 0035E   ; OUTI
site 00360   ; OUTI
site 00362   ; OUTI
site 00364   ; OUTI
site 00366   ; OUTI
site 00368   ; OUTI
site 0036A   ; OUTI
site 0036C   ; OUTI
site 0036E   ; OUTI
site 00370   ; OUTI
site 00372   ; OUTI
site 00374   ; OUTI
site 00376   ; OUTI
site 00378   ; OUTI
site 0037A   ; OUTI
site 0037C   ; OUTI
site 0037E   ; OUTI
site 00380   ; OUTI
site 00382   ; OUTI
site 00384   ; OUTI
site 00386   ; OUTI
site 00388   ; OUTI
site 0038A   ; OUTI
site 0038C   ; OUTI
site 0038E   ; OUTI
site 00390   ; OUTI
site 00392   ; OUTI
site 00394   ; OUTI
site 00396   ; OUTI
site 00398   ; OUTI
site 0039A   ; OUTI
site 0039C   ; OUTI
site 0039E   ; OUTI
site 003A0   ; OUTI
site 003A2   ; OUTI
site 003A4   ; OUTI
site 003A6   ; OUTI
site 003A8   ; OUTI
site 003AA   ; OUTI
site 003AC   ; OUTI
site 003AE   ; OUTI
site 003B0   ; OUTI
site 003B2   ; OUTI
site 003B4   ; OUTI
site 003B6   ; OUTI
site 003B8   ; OUTI
site 003BA   ; OUTI
site 003BC   ; OUTI
site 003BE   ; OUTI
site 003C0   ; OUTI
site 003C2   ; OUTI
site 003C4   ; OUTI
site 003C6   ; OUTI
site 003C8   ; OUTI
site 003CA   ; OUTI
site 003CC   ; OUTI
site 003CE   ; OUTI
site 003D0   ; OUTI
site 003D2   ; OUTI
site 003D4   ; OUTI
site 003D6   ; OUTI
site 003D8   ; OUTI
site 003DA   ; OUTI
site 003DC   ; OUTI
site 003DE   ; OUTI
site 003E0   ; OUTI
site 003E2   ; OUTI
site 003E4   ; OUTI
site 003E6   ; OUTI
site 003E8   ; OUTI
site 003EA   ; OUTI
site 003EC   ; OUTI
site 003EE   ; OUTI
site 003F0   ; OUTI
site 003F2   ; OUTI
site 003F4   ; OUTI
site 003F6   ; OUTI
site 003F8   ; OUTI
site 003FA   ; OUTI
site 003FC   ; OUTI
site 003FE   ; OUTI
site 00400   ; OUTI
site 00402   ; OUTI
site 00404   ; OUTI
site 00406   ; OUTI
site 00408   ; OUTI
site 0040A   ; OUTI
site 0040C   ; OUTI
site 0040E   ; OUTI
site 00410   ; OUTI
site 00412   ; OUTI
site 00414   ; OUTI
site 00416   ; OUTI
site 00418   ; OUTI
site 0041A   ; OUTI
site 0041C   ; OUTI
site 0041E   ; OUTI
site 00420   ; OUTI
site 00422   ; OUTI
site 00424   ; OUTI
site 00426   ; OUTI
site 00428   ; OUTI
site 0042A   ; OUTI
site 0042C   ; OUTI
site 0042E   ; OUTI
site 00430   ; OUTI
site 00432   ; OUTI
site 00434   ; OUTI
site 00436   ; OUTI
site 00438   ; OUTI
site 0043A   ; OUTI
site 0043C   ; OUTI
site 0043E   ; OUTI
site 00440   ; OUTI
site 00442   ; OUTI
site 00444   ; OUTI
site 00446   ; OUTI
site 00448   ; OUTI
site 0044A   ; OUTI
site 0044C   ; OUTI
site 0044E   ; OUTI
site 00450   ; OUTI
site 00499   ; OUT ($BE),A
site 004D9   ; OUT ($BE),A
site 004DE   ; OUT ($BE),A
site 004EB   ; OUTI
site 004F1   ; OUT (C),A
site 00505   ; OUTI
site 0052A   ; OUT (C),D
site 00552   ; OUT ($BF),A
site 00555   ; OUT ($BF),A
site 00563   ; OUT ($BE),A
site 00571   ; IN A,($DC)
site 00580   ; IN A,($DC)
site 00585   ; IN A,($DD)
site 00593   ; IN A,($DD)
site 005BA   ; OUT ($3E),A
site 005C2   ; OUT ($F2),A
site 005C5   ; IN A,($F2)
site 005D7   ; OUT ($F2),A
site 005DF   ; OUT ($3E),A
site 005E7   ; OUT ($3F),A
site 005E9   ; IN A,($DD)
site 005F3   ; OUT ($3F),A
site 005F5   ; IN A,($DD)
site 005FE   ; OUT ($3F),A
site 006F9   ; OUT (C),L
site 006FB   ; OUT (C),H
site 00701   ; OUTI
site 00713   ; OUT (C),L
site 00715   ; OUT (C),H
site 0071B   ; OUTI
site 00730   ; OUT ($BF),A
site 00734   ; OUT ($BF),A
site 0073B   ; OUTI
site 007EF   ; IN A,($BF)
site 008CF   ; IN A,($BE)
site 008EF   ; OUT ($BE),A
site 00BDB   ; OUTI
site 01B93   ; OUTI
site 01B95   ; OUTI
site 01B97   ; OUTI
site 01B99   ; OUT ($BE),A
site 01B9B   ; OUTI
site 01B9D   ; OUTI
site 01B9F   ; OUTI
site 01BA1   ; OUT ($BE),A
site 01BA3   ; OUTI
site 01BA5   ; OUTI
site 01BA7   ; OUTI
site 01BA9   ; OUT ($BE),A
site 01BAB   ; OUTI
site 01BAD   ; OUTI
site 01BAF   ; OUTI
site 01BB1   ; OUT ($BE),A
site 01BB3   ; OUTI
site 01BB5   ; OUTI
site 01BB7   ; OUTI
site 01BB9   ; OUT ($BE),A
site 01BBB   ; OUTI
site 01BBD   ; OUTI
site 01BBF   ; OUTI
site 01BC1   ; OUT ($BE),A
site 01BC3   ; OUTI
site 01BC5   ; OUTI
site 01BC7   ; OUTI
site 01BC9   ; OUT ($BE),A
site 01BCB   ; OUTI
site 01BCD   ; OUTI
site 01BCF   ; OUTI
site 01BD1   ; OUT ($BE),A
site 01BD6   ; OUTI
site 01BD8   ; OUTI
site 01BDA   ; OUTI
site 01BDC   ; OUT ($BE),A
site 01BDE   ; OUTI
site 01BE0   ; OUTI
site 01BE2   ; OUTI
site 01BE4   ; OUT ($BE),A
site 01BE6   ; OUTI
site 01BE8   ; OUTI
site 01BEA   ; OUTI
site 01BEC   ; OUT ($BE),A
site 01BEE   ; OUTI
site 01BF0   ; OUTI
site 01BF2   ; OUTI
site 01BF4   ; OUT ($BE),A
site 01BF6   ; OUTI
site 01BF8   ; OUTI
site 01BFA   ; OUTI
site 01BFC   ; OUT ($BE),A
site 01BFE   ; OUTI
site 01C00   ; OUTI
site 01C02   ; OUTI
site 01C04   ; OUT ($BE),A
site 01C06   ; OUTI
site 01C08   ; OUTI
site 01C0A   ; OUTI
site 01C0C   ; OUT ($BE),A
site 01C0E   ; OUTI
site 01C10   ; OUTI
site 01C12   ; OUTI
site 01C14   ; OUT ($BE),A
site 01C19   ; OUTI
site 01C1B   ; OUTI
site 01C1D   ; OUTI
site 01C1F   ; OUT ($BE),A
site 01C21   ; OUTI
site 01C23   ; OUTI
site 01C25   ; OUTI
site 01C27   ; OUT ($BE),A
site 01C29   ; OUTI
site 01C2B   ; OUTI
site 01C2D   ; OUTI
site 01C2F   ; OUT ($BE),A
site 01C31   ; OUTI
site 01C33   ; OUTI
site 01C35   ; OUTI
site 01C37   ; OUT ($BE),A
site 01C39   ; OUTI
site 01C3B   ; OUTI
site 01C3D   ; OUTI
site 01C3F   ; OUT ($BE),A
site 01C41   ; OUTI
site 01C43   ; OUTI
site 01C45   ; OUTI
site 01C47   ; OUT ($BE),A
site 01C49   ; OUTI
site 01C4B   ; OUTI
site 01C4D   ; OUTI
site 01C4F   ; OUT ($BE),A
site 01C51   ; OUTI
site 01C53   ; OUTI
site 01C55   ; OUTI
site 01C57   ; OUT ($BE),A
site 01C5C   ; OUTI
site 01C5E   ; OUTI
site 01C60   ; OUTI
site 01C62   ; OUT ($BE),A
site 01C64   ; OUTI
site 01C66   ; OUTI
site 01C68   ; OUTI
site 01C6A   ; OUT ($BE),A
site 01C6C   ; OUTI
site 01C6E   ; OUTI
site 01C70   ; OUTI
site 01C72   ; OUT ($BE),A
site 01C74   ; OUTI
site 01C76   ; OUTI
site 01C78   ; OUTI
site 01C7A   ; OUT ($BE),A
site 01C7C   ; OUTI
site 01C7E   ; OUTI
site 01C80   ; OUTI
site 01C82   ; OUT ($BE),A
site 01C84   ; OUTI
site 01C86   ; OUTI
site 01C88   ; OUTI
site 01C8A   ; OUT ($BE),A
site 01C8C   ; OUTI
site 01C8E   ; OUTI
site 01C90   ; OUTI
site 01C92   ; OUT ($BE),A
site 01C94   ; OUTI
site 01C96   ; OUTI
site 01C98   ; OUTI
site 01C9A   ; OUT ($BE),A
site 01C9F   ; OUTI
site 01CA1   ; OUTI
site 01CA3   ; OUTI
site 01CA5   ; OUT ($BE),A
site 01CA7   ; OUTI
site 01CA9   ; OUTI
site 01CAB   ; OUTI
site 01CAD   ; OUT ($BE),A
site 01CAF   ; OUTI
site 01CB1   ; OUTI
site 01CB3   ; OUTI
site 01CB5   ; OUT ($BE),A
site 01CB7   ; OUTI
site 01CB9   ; OUTI
site 01CBB   ; OUTI
site 01CBD   ; OUT ($BE),A
site 01CBF   ; OUTI
site 01CC1   ; OUTI
site 01CC3   ; OUTI
site 01CC5   ; OUT ($BE),A
site 01CC7   ; OUTI
site 01CC9   ; OUTI
site 01CCB   ; OUTI
site 01CCD   ; OUT ($BE),A
site 01CCF   ; OUTI
site 01CD1   ; OUTI
site 01CD3   ; OUTI
site 01CD5   ; OUT ($BE),A
site 01CD7   ; OUTI
site 01CD9   ; OUTI
site 01CDB   ; OUTI
site 01CDD   ; OUT ($BE),A
site 01CE2   ; OUTI
site 01CE4   ; OUTI
site 01CE6   ; OUTI
site 01CE8   ; OUT ($BE),A
site 01CEA   ; OUTI
site 01CEC   ; OUTI
site 01CEE   ; OUTI
site 01CF0   ; OUT ($BE),A
site 01CF2   ; OUTI
site 01CF4   ; OUTI
site 01CF6   ; OUTI
site 01CF8   ; OUT ($BE),A
site 01CFA   ; OUTI
site 01CFC   ; OUTI
site 01CFE   ; OUTI
site 01D00   ; OUT ($BE),A
site 01D02   ; OUTI
site 01D04   ; OUTI
site 01D06   ; OUTI
site 01D08   ; OUT ($BE),A
site 01D0A   ; OUTI
site 01D0C   ; OUTI
site 01D0E   ; OUTI
site 01D10   ; OUT ($BE),A
site 01D12   ; OUTI
site 01D14   ; OUTI
site 01D16   ; OUTI
site 01D18   ; OUT ($BE),A
site 01D1A   ; OUTI
site 01D1C   ; OUTI
site 01D1E   ; OUTI
site 01D20   ; OUT ($BE),A
site 01D25   ; OUTI
site 01D27   ; OUTI
site 01D29   ; OUTI
site 01D2B   ; OUT ($BE),A
site 01D2D   ; OUTI
site 01D2F   ; OUTI
site 01D31   ; OUTI
site 01D33   ; OUT ($BE),A
site 01D35   ; OUTI
site 01D37   ; OUTI
site 01D39   ; OUTI
site 01D3B   ; OUT ($BE),A
site 01D3D   ; OUTI
site 01D3F   ; OUTI
site 01D41   ; OUTI
site 01D43   ; OUT ($BE),A
site 01D45   ; OUTI
site 01D47   ; OUTI
site 01D49   ; OUTI
site 01D4B   ; OUT ($BE),A
site 01D4D   ; OUTI
site 01D4F   ; OUTI
site 01D51   ; OUTI
site 01D53   ; OUT ($BE),A
site 01D55   ; OUTI
site 01D57   ; OUTI
site 01D59   ; OUTI
site 01D5B   ; OUT ($BE),A
site 01D5D   ; OUTI
site 01D5F   ; OUTI
site 01D61   ; OUTI
site 01D63   ; OUT ($BE),A
site 01D68   ; OUTI
site 01D6A   ; OUTI
site 01D6C   ; OUTI
site 01D6E   ; OUT ($BE),A
site 01D70   ; OUTI
site 01D72   ; OUTI
site 01D74   ; OUTI
site 01D76   ; OUT ($BE),A
site 01D78   ; OUTI
site 01D7A   ; OUTI
site 01D7C   ; OUTI
site 01D7E   ; OUT ($BE),A
site 01D80   ; OUTI
site 01D82   ; OUTI
site 01D84   ; OUTI
site 01D86   ; OUT ($BE),A
site 01D88   ; OUTI
site 01D8A   ; OUTI
site 01D8C   ; OUTI
site 01D8E   ; OUT ($BE),A
site 01D90   ; OUTI
site 01D92   ; OUTI
site 01D94   ; OUTI
site 01D96   ; OUT ($BE),A
site 01D98   ; OUTI
site 01D9A   ; OUTI
site 01D9C   ; OUTI
site 01D9E   ; OUT ($BE),A
site 01DA0   ; OUTI
site 01DA2   ; OUTI
site 01DA4   ; OUTI
site 01DA6   ; OUT ($BE),A
site 01DAB   ; OUTI
site 01DAD   ; OUTI
site 01DAF   ; OUTI
site 01DB1   ; OUT ($BE),A
site 01DB3   ; OUTI
site 01DB5   ; OUTI
site 01DB7   ; OUTI
site 01DB9   ; OUT ($BE),A
site 01DBB   ; OUTI
site 01DBD   ; OUTI
site 01DBF   ; OUTI
site 01DC1   ; OUT ($BE),A
site 01DC3   ; OUTI
site 01DC5   ; OUTI
site 01DC7   ; OUTI
site 01DC9   ; OUT ($BE),A
site 01DCB   ; OUTI
site 01DCD   ; OUTI
site 01DCF   ; OUTI
site 01DD1   ; OUT ($BE),A
site 01DD3   ; OUTI
site 01DD5   ; OUTI
site 01DD7   ; OUTI
site 01DD9   ; OUT ($BE),A
site 01DDB   ; OUTI
site 01DDD   ; OUTI
site 01DDF   ; OUTI
site 01DE1   ; OUT ($BE),A
site 01DE3   ; OUTI
site 01DE5   ; OUTI
site 01DE7   ; OUTI
site 01DE9   ; OUT ($BE),A
site 01DEE   ; OUTI
site 01DF0   ; OUTI
site 01DF2   ; OUTI
site 01DF4   ; OUT ($BE),A
site 01DF6   ; OUTI
site 01DF8   ; OUTI
site 01DFA   ; OUTI
site 01DFC   ; OUT ($BE),A
site 01DFE   ; OUTI
site 01E00   ; OUTI
site 01E02   ; OUTI
site 01E04   ; OUT ($BE),A
site 01E06   ; OUTI
site 01E08   ; OUTI
site 01E0A   ; OUTI
site 01E0C   ; OUT ($BE),A
site 01E0E   ; OUTI
site 01E10   ; OUTI
site 01E12   ; OUTI
site 01E14   ; OUT ($BE),A
site 01E16   ; OUTI
site 01E18   ; OUTI
site 01E1A   ; OUTI
site 01E1C   ; OUT ($BE),A
site 01E1E   ; OUTI
site 01E20   ; OUTI
site 01E22   ; OUTI
site 01E24   ; OUT ($BE),A
site 01E26   ; OUTI
site 01E28   ; OUTI
site 01E2A   ; OUTI
site 01E2C   ; OUT ($BE),A
site 01E31   ; OUTI
site 01E33   ; OUTI
site 01E35   ; OUTI
site 01E37   ; OUT ($BE),A
site 01E39   ; OUTI
site 01E3B   ; OUTI
site 01E3D   ; OUTI
site 01E3F   ; OUT ($BE),A
site 01E41   ; OUTI
site 01E43   ; OUTI
site 01E45   ; OUTI
site 01E47   ; OUT ($BE),A
site 01E49   ; OUTI
site 01E4B   ; OUTI
site 01E4D   ; OUTI
site 01E4F   ; OUT ($BE),A
site 01E51   ; OUTI
site 01E53   ; OUTI
site 01E55   ; OUTI
site 01E57   ; OUT ($BE),A
site 01E59   ; OUTI
site 01E5B   ; OUTI
site 01E5D   ; OUTI
site 01E5F   ; OUT ($BE),A
site 01E61   ; OUTI
site 01E63   ; OUTI
site 01E65   ; OUTI
site 01E67   ; OUT ($BE),A
site 01E69   ; OUTI
site 01E6B   ; OUTI
site 01E6D   ; OUTI
site 01E6F   ; OUT ($BE),A
site 01E74   ; OUTI
site 01E76   ; OUTI
site 01E78   ; OUTI
site 01E7A   ; OUT ($BE),A
site 01E7C   ; OUTI
site 01E7E   ; OUTI
site 01E80   ; OUTI
site 01E82   ; OUT ($BE),A
site 01E84   ; OUTI
site 01E86   ; OUTI
site 01E88   ; OUTI
site 01E8A   ; OUT ($BE),A
site 01E8C   ; OUTI
site 01E8E   ; OUTI
site 01E90   ; OUTI
site 01E92   ; OUT ($BE),A
site 01E94   ; OUTI
site 01E96   ; OUTI
site 01E98   ; OUTI
site 01E9A   ; OUT ($BE),A
site 01E9C   ; OUTI
site 01E9E   ; OUTI
site 01EA0   ; OUTI
site 01EA2   ; OUT ($BE),A
site 01EA4   ; OUTI
site 01EA6   ; OUTI
site 01EA8   ; OUTI
site 01EAA   ; OUT ($BE),A
site 01EAC   ; OUTI
site 01EAE   ; OUTI
site 01EB0   ; OUTI
site 01EB2   ; OUT ($BE),A
site 01EB7   ; OUTI
site 01EB9   ; OUTI
site 01EBB   ; OUTI
site 01EBD   ; OUT ($BE),A
site 01EBF   ; OUTI
site 01EC1   ; OUTI
site 01EC3   ; OUTI
site 01EC5   ; OUT ($BE),A
site 01EC7   ; OUTI
site 01EC9   ; OUTI
site 01ECB   ; OUTI
site 01ECD   ; OUT ($BE),A
site 01ECF   ; OUTI
site 01ED1   ; OUTI
site 01ED3   ; OUTI
site 01ED5   ; OUT ($BE),A
site 01ED7   ; OUTI
site 01ED9   ; OUTI
site 01EDB   ; OUTI
site 01EDD   ; OUT ($BE),A
site 01EDF   ; OUTI
site 01EE1   ; OUTI
site 01EE3   ; OUTI
site 01EE5   ; OUT ($BE),A
site 01EE7   ; OUTI
site 01EE9   ; OUTI
site 01EEB   ; OUTI
site 01EED   ; OUT ($BE),A
site 01EEF   ; OUTI
site 01EF1   ; OUTI
site 01EF3   ; OUTI
site 01EF5   ; OUT ($BE),A
site 01EFA   ; OUTI
site 01EFC   ; OUTI
site 01EFE   ; OUTI
site 01F00   ; OUT ($BE),A
site 01F02   ; OUTI
site 01F04   ; OUTI
site 01F06   ; OUTI
site 01F08   ; OUT ($BE),A
site 01F0A   ; OUTI
site 01F0C   ; OUTI
site 01F0E   ; OUTI
site 01F10   ; OUT ($BE),A
site 01F12   ; OUTI
site 01F14   ; OUTI
site 01F16   ; OUTI
site 01F18   ; OUT ($BE),A
site 01F1A   ; OUTI
site 01F1C   ; OUTI
site 01F1E   ; OUTI
site 01F20   ; OUT ($BE),A
site 01F22   ; OUTI
site 01F24   ; OUTI
site 01F26   ; OUTI
site 01F28   ; OUT ($BE),A
site 01F2A   ; OUTI
site 01F2C   ; OUTI
site 01F2E   ; OUTI
site 01F30   ; OUT ($BE),A
site 01F32   ; OUTI
site 01F34   ; OUTI
site 01F36   ; OUTI
site 01F38   ; OUT ($BE),A
site 01F3D   ; OUTI
site 01F3F   ; OUTI
site 01F41   ; OUTI
site 01F43   ; OUT ($BE),A
site 01F45   ; OUTI
site 01F47   ; OUTI
site 01F49   ; OUTI
site 01F4B   ; OUT ($BE),A
site 01F4D   ; OUTI
site 01F4F   ; OUTI
site 01F51   ; OUTI
site 01F53   ; OUT ($BE),A
site 01F55   ; OUTI
site 01F57   ; OUTI
site 01F59   ; OUTI
site 01F5B   ; OUT ($BE),A
site 01F5D   ; OUTI
site 01F5F   ; OUTI
site 01F61   ; OUTI
site 01F63   ; OUT ($BE),A
site 01F65   ; OUTI
site 01F67   ; OUTI
site 01F69   ; OUTI
site 01F6B   ; OUT ($BE),A
site 01F6D   ; OUTI
site 01F6F   ; OUTI
site 01F71   ; OUTI
site 01F73   ; OUT ($BE),A
site 01F75   ; OUTI
site 01F77   ; OUTI
site 01F79   ; OUTI
site 01F7B   ; OUT ($BE),A
site 01F80   ; OUTI
site 01F82   ; OUTI
site 01F84   ; OUTI
site 01F86   ; OUT ($BE),A
site 01F88   ; OUTI
site 01F8A   ; OUTI
site 01F8C   ; OUTI
site 01F8E   ; OUT ($BE),A
site 01F90   ; OUTI
site 01F92   ; OUTI
site 01F94   ; OUTI
site 01F96   ; OUT ($BE),A
site 01F98   ; OUTI
site 01F9A   ; OUTI
site 01F9C   ; OUTI
site 01F9E   ; OUT ($BE),A
site 01FA0   ; OUTI
site 01FA2   ; OUTI
site 01FA4   ; OUTI
site 01FA6   ; OUT ($BE),A
site 01FA8   ; OUTI
site 01FAA   ; OUTI
site 01FAC   ; OUTI
site 01FAE   ; OUT ($BE),A
site 01FB0   ; OUTI
site 01FB2   ; OUTI
site 01FB4   ; OUTI
site 01FB6   ; OUT ($BE),A
site 01FB8   ; OUTI
site 01FBA   ; OUTI
site 01FBC   ; OUTI
site 01FBE   ; OUT ($BE),A
site 01FC3   ; OUTI
site 01FC5   ; OUTI
site 01FC7   ; OUTI
site 01FC9   ; OUT ($BE),A
site 01FCB   ; OUTI
site 01FCD   ; OUTI
site 01FCF   ; OUTI
site 01FD1   ; OUT ($BE),A
site 01FD3   ; OUTI
site 01FD5   ; OUTI
site 01FD7   ; OUTI
site 01FD9   ; OUT ($BE),A
site 01FDB   ; OUTI
site 01FDD   ; OUTI
site 01FDF   ; OUTI
site 01FE1   ; OUT ($BE),A
site 01FE3   ; OUTI
site 01FE5   ; OUTI
site 01FE7   ; OUTI
site 01FE9   ; OUT ($BE),A
site 01FEB   ; OUTI
site 01FED   ; OUTI
site 01FEF   ; OUTI
site 01FF1   ; OUT ($BE),A
site 01FF3   ; OUTI
site 01FF5   ; OUTI
site 01FF7   ; OUTI
site 01FF9   ; OUT ($BE),A
site 01FFB   ; OUTI
site 01FFD   ; OUTI
site 01FFF   ; OUTI
site 02001   ; OUT ($BE),A
site 02006   ; OUTI
site 02008   ; OUTI
site 0200A   ; OUTI
site 0200C   ; OUT ($BE),A
site 0200E   ; OUTI
site 02010   ; OUTI
site 02012   ; OUTI
site 02014   ; OUT ($BE),A
site 02016   ; OUTI
site 02018   ; OUTI
site 0201A   ; OUTI
site 0201C   ; OUT ($BE),A
site 0201E   ; OUTI
site 02020   ; OUTI
site 02022   ; OUTI
site 02024   ; OUT ($BE),A
site 02026   ; OUTI
site 02028   ; OUTI
site 0202A   ; OUTI
site 0202C   ; OUT ($BE),A
site 0202E   ; OUTI
site 02030   ; OUTI
site 02032   ; OUTI
site 02034   ; OUT ($BE),A
site 02036   ; OUTI
site 02038   ; OUTI
site 0203A   ; OUTI
site 0203C   ; OUT ($BE),A
site 0203E   ; OUTI
site 02040   ; OUTI
site 02042   ; OUTI
site 02044   ; OUT ($BE),A
site 026F6   ; OUT (C),L
site 026FB   ; OUT ($BF),A
site 02700   ; OUT ($BE),A
site 02704   ; OUT ($BE),A
site 027BE   ; OUT (C),E
site 027C0   ; OUT (C),D
otir 027C3   ; OUTI
site 03B04   ; OUT ($BF),A
site 03B07   ; OUT ($BF),A
site 03B14   ; OUT ($BE),A
site 03B18   ; OUT ($BE),A
site 05350   ; OUTI
site 05352   ; OUTI
site 05358   ; OUTI
site 0535A   ; OUTI
site 0535C   ; OUTI
site 0535E   ; OUTI
site 05360   ; OUTI
site 05362   ; OUTI
site 05364   ; OUTI
site 05366   ; OUTI
site 05368   ; OUTI
site 0536A   ; OUTI
site 0536C   ; OUTI
site 0536E   ; OUTI
site 05370   ; OUTI
site 05372   ; OUTI
site 05374   ; OUTI
site 05376   ; OUTI
site 05378   ; OUTI
site 0537A   ; OUTI
site 0537C   ; OUTI
site 0537E   ; OUTI
site 05380   ; OUTI
site 05382   ; OUTI
site 05384   ; OUTI
site 05386   ; OUTI
site 05388   ; OUTI
site 0538A   ; OUTI
site 0538C   ; OUTI
site 0538E   ; OUTI
site 05390   ; OUTI
site 05392   ; OUTI
site 05394   ; OUTI
site 05396   ; OUTI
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
site 053B1   ; OUTI
site 053B3   ; OUTI
site 053B5   ; OUTI
site 053B7   ; OUTI
site 053B9   ; OUTI
site 053BB   ; OUTI
site 053BD   ; OUTI
site 053BF   ; OUTI
site 053C1   ; OUTI
site 053C3   ; OUTI
site 053C5   ; OUTI
site 053C7   ; OUTI
site 053C9   ; OUTI
site 053CB   ; OUTI
site 053CD   ; OUTI
site 053CF   ; OUTI
site 053D1   ; OUTI
site 053D3   ; OUTI
site 053D5   ; OUTI
site 053D7   ; OUTI
site 053D9   ; OUTI
site 053DE   ; OUTI
site 053E0   ; OUTI
site 053E2   ; OUTI
site 053E4   ; OUTI
site 053E6   ; OUTI
site 053E8   ; OUTI
site 053EA   ; OUTI
site 053EC   ; OUTI
site 053EE   ; OUTI
site 053F0   ; OUTI
site 053F2   ; OUTI
site 053F4   ; OUTI
site 053F6   ; OUTI
site 053F8   ; OUTI
site 053FA   ; OUTI
site 053FC   ; OUTI
site 053FE   ; OUTI
site 05400   ; OUTI
site 05402   ; OUTI
site 05404   ; OUTI
site 05406   ; OUTI
site 05408   ; OUTI
site 0540A   ; OUTI
site 0540C   ; OUTI
site 0540E   ; OUTI
site 05410   ; OUTI
site 05412   ; OUTI
site 05414   ; OUTI
site 05416   ; OUTI
site 05418   ; OUTI
site 0541A   ; OUTI
site 0541C   ; OUTI
site 05421   ; OUTI
site 05423   ; OUTI
site 05425   ; OUTI
site 05427   ; OUTI
site 05429   ; OUTI
site 0542B   ; OUTI
site 0542D   ; OUTI
site 0542F   ; OUTI
site 05431   ; OUTI
site 05433   ; OUTI
site 05435   ; OUTI
site 05437   ; OUTI
site 05439   ; OUTI
site 0543B   ; OUTI
site 0543D   ; OUTI
site 0543F   ; OUTI
site 05441   ; OUTI
site 05443   ; OUTI
site 05445   ; OUTI
site 05447   ; OUTI
site 05449   ; OUTI
site 0544B   ; OUTI
site 0544D   ; OUTI
site 0544F   ; OUTI
site 05451   ; OUTI
site 05453   ; OUTI
site 05455   ; OUTI
site 05457   ; OUTI
site 05459   ; OUTI
site 0545B   ; OUTI
site 0545D   ; OUTI
site 0545F   ; OUTI
site 05464   ; OUTI
site 05466   ; OUTI
site 05468   ; OUTI
site 0546A   ; OUTI
site 0546C   ; OUTI
site 0546E   ; OUTI
site 05470   ; OUTI
site 05472   ; OUTI
site 05474   ; OUTI
site 05476   ; OUTI
site 05478   ; OUTI
site 0547A   ; OUTI
site 0547C   ; OUTI
site 0547E   ; OUTI
site 05480   ; OUTI
site 05482   ; OUTI
site 05484   ; OUTI
site 05486   ; OUTI
site 05488   ; OUTI
site 0548A   ; OUTI
site 0548C   ; OUTI
site 0548E   ; OUTI
site 05490   ; OUTI
site 05492   ; OUTI
site 05494   ; OUTI
site 05496   ; OUTI
site 05498   ; OUTI
site 0549A   ; OUTI
site 0549C   ; OUTI
site 0549E   ; OUTI
site 054A0   ; OUTI
site 054A2   ; OUTI
site 054A7   ; OUTI
site 054A9   ; OUTI
site 054AB   ; OUTI
site 054AD   ; OUTI
site 054AF   ; OUTI
site 054B1   ; OUTI
site 054B3   ; OUTI
site 054B5   ; OUTI
site 054B7   ; OUTI
site 054B9   ; OUTI
site 054BB   ; OUTI
site 054BD   ; OUTI
site 054BF   ; OUTI
site 054C1   ; OUTI
site 054C3   ; OUTI
site 054C5   ; OUTI
site 054C7   ; OUTI
site 054C9   ; OUTI
site 054CB   ; OUTI
site 054CD   ; OUTI
site 054CF   ; OUTI
site 054D1   ; OUTI
site 054D3   ; OUTI
site 054D5   ; OUTI
site 054D7   ; OUTI
site 054D9   ; OUTI
site 054DB   ; OUTI
site 054DD   ; OUTI
site 054DF   ; OUTI
site 054E1   ; OUTI
site 054E3   ; OUTI
site 054E5   ; OUTI
site 054EA   ; OUTI
site 054EC   ; OUTI
site 054EE   ; OUTI
site 054F0   ; OUTI
site 054F2   ; OUTI
site 054F4   ; OUTI
site 054F6   ; OUTI
site 054F8   ; OUTI
site 054FA   ; OUTI
site 054FC   ; OUTI
site 054FE   ; OUTI
site 05500   ; OUTI
site 05502   ; OUTI
site 05504   ; OUTI
site 05506   ; OUTI
site 05508   ; OUTI
site 0550A   ; OUTI
site 0550C   ; OUTI
site 0550E   ; OUTI
site 05510   ; OUTI
site 05512   ; OUTI
site 05514   ; OUTI
site 05516   ; OUTI
site 05518   ; OUTI
site 0551A   ; OUTI
site 0551C   ; OUTI
site 0551E   ; OUTI
site 05520   ; OUTI
site 05522   ; OUTI
site 05524   ; OUTI
site 05526   ; OUTI
site 05528   ; OUTI
site 0552D   ; OUTI
site 0552F   ; OUTI
site 05531   ; OUTI
site 05533   ; OUTI
site 05535   ; OUTI
site 05537   ; OUTI
site 05539   ; OUTI
site 0553B   ; OUTI
site 0553D   ; OUTI
site 0553F   ; OUTI
site 05541   ; OUTI
site 05543   ; OUTI
site 05545   ; OUTI
site 05547   ; OUTI
site 05549   ; OUTI
site 0554B   ; OUTI
site 0554D   ; OUTI
site 0554F   ; OUTI
site 05551   ; OUTI
site 05553   ; OUTI
site 05555   ; OUTI
site 05557   ; OUTI
site 05559   ; OUTI
site 0555B   ; OUTI
site 0555D   ; OUTI
site 0555F   ; OUTI
site 05561   ; OUTI
site 05563   ; OUTI
site 05565   ; OUTI
site 05567   ; OUTI
site 05569   ; OUTI
site 0556B   ; OUTI
site 05570   ; OUTI
site 05572   ; OUTI
site 05574   ; OUTI
site 05576   ; OUTI
site 05578   ; OUTI
site 0557A   ; OUTI
site 0557C   ; OUTI
site 0557E   ; OUTI
site 05580   ; OUTI
site 05582   ; OUTI
site 05584   ; OUTI
site 05586   ; OUTI
site 05588   ; OUTI
site 0558A   ; OUTI
site 0558C   ; OUTI
site 0558E   ; OUTI
site 05590   ; OUTI
site 05592   ; OUTI
site 05594   ; OUTI
site 05596   ; OUTI
site 05598   ; OUTI
site 0559A   ; OUTI
site 0559C   ; OUTI
site 0559E   ; OUTI
site 055A0   ; OUTI
site 055A2   ; OUTI
site 055A4   ; OUTI
site 055A6   ; OUTI
site 055A8   ; OUTI
site 055AA   ; OUTI
site 055AC   ; OUTI
site 055AE   ; OUTI
site 055B3   ; OUTI
site 055B5   ; OUTI
site 055B7   ; OUTI
site 055B9   ; OUTI
site 055BB   ; OUTI
site 055BD   ; OUTI
site 055BF   ; OUTI
site 055C1   ; OUTI
site 055C3   ; OUTI
site 055C5   ; OUTI
site 055C7   ; OUTI
site 055C9   ; OUTI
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
site 055F6   ; OUTI
site 055F8   ; OUTI
site 055FA   ; OUTI
site 055FC   ; OUTI
site 055FE   ; OUTI
site 05600   ; OUTI
site 05602   ; OUTI
site 05604   ; OUTI
site 05606   ; OUTI
site 05608   ; OUTI
site 0560A   ; OUTI
site 0560C   ; OUTI
site 0560E   ; OUTI
site 05610   ; OUTI
site 05612   ; OUTI
site 05614   ; OUTI
site 05616   ; OUTI
site 05618   ; OUTI
site 0561A   ; OUTI
site 0561C   ; OUTI
site 0561E   ; OUTI
site 05620   ; OUTI
site 05622   ; OUTI
site 05624   ; OUTI
site 05626   ; OUTI
site 05628   ; OUTI
site 0562A   ; OUTI
site 0562C   ; OUTI
site 0562E   ; OUTI
site 05630   ; OUTI
site 05632   ; OUTI
site 05634   ; OUTI
site 05639   ; OUTI
site 0563B   ; OUTI
site 0563D   ; OUTI
site 0563F   ; OUTI
site 05641   ; OUTI
site 05643   ; OUTI
site 05645   ; OUTI
site 05647   ; OUTI
site 05649   ; OUTI
site 0564B   ; OUTI
site 0564D   ; OUTI
site 0564F   ; OUTI
site 05651   ; OUTI
site 05653   ; OUTI
site 05655   ; OUTI
site 05657   ; OUTI
site 05659   ; OUTI
site 0565B   ; OUTI
site 0565D   ; OUTI
site 0565F   ; OUTI
site 05661   ; OUTI
site 05663   ; OUTI
site 05665   ; OUTI
site 05667   ; OUTI
site 05669   ; OUTI
site 0566B   ; OUTI
site 0566D   ; OUTI
site 0566F   ; OUTI
site 05671   ; OUTI
site 05673   ; OUTI
site 05675   ; OUTI
site 05677   ; OUTI
site 0567C   ; OUTI
site 0567E   ; OUTI
site 05680   ; OUTI
site 05682   ; OUTI
site 05684   ; OUTI
site 05686   ; OUTI
site 05688   ; OUTI
site 0568A   ; OUTI
site 0568C   ; OUTI
site 0568E   ; OUTI
site 05690   ; OUTI
site 05692   ; OUTI
site 05694   ; OUTI
site 05696   ; OUTI
site 05698   ; OUTI
site 0569A   ; OUTI
site 0569C   ; OUTI
site 0569E   ; OUTI
site 056A0   ; OUTI
site 056A2   ; OUTI
site 056A4   ; OUTI
site 056A6   ; OUTI
site 056A8   ; OUTI
site 056AA   ; OUTI
site 056AC   ; OUTI
site 056AE   ; OUTI
site 056B0   ; OUTI
site 056B2   ; OUTI
site 056B4   ; OUTI
site 056B6   ; OUTI
site 056B8   ; OUTI
site 056BA   ; OUTI
site 056BF   ; OUTI
site 056C1   ; OUTI
site 056C3   ; OUTI
site 056C5   ; OUTI
site 056C7   ; OUTI
site 056C9   ; OUTI
site 056CB   ; OUTI
site 056CD   ; OUTI
site 056CF   ; OUTI
site 056D1   ; OUTI
site 056D3   ; OUTI
site 056D5   ; OUTI
site 056D7   ; OUTI
site 056D9   ; OUTI
site 056DB   ; OUTI
site 056DD   ; OUTI
site 056DF   ; OUTI
site 056E1   ; OUTI
site 056E3   ; OUTI
site 056E5   ; OUTI
site 056E7   ; OUTI
site 056E9   ; OUTI
site 056EB   ; OUTI
site 056ED   ; OUTI
site 056EF   ; OUTI
site 056F1   ; OUTI
site 056F3   ; OUTI
site 056F5   ; OUTI
site 056F7   ; OUTI
site 056F9   ; OUTI
site 056FB   ; OUTI
site 056FD   ; OUTI
site 05702   ; OUTI
site 05704   ; OUTI
site 05706   ; OUTI
site 05708   ; OUTI
site 0570A   ; OUTI
site 0570C   ; OUTI
site 0570E   ; OUTI
site 05710   ; OUTI
site 05712   ; OUTI
site 05714   ; OUTI
site 05716   ; OUTI
site 05718   ; OUTI
site 0571A   ; OUTI
site 0571C   ; OUTI
site 0571E   ; OUTI
site 05720   ; OUTI
site 05722   ; OUTI
site 05724   ; OUTI
site 05726   ; OUTI
site 05728   ; OUTI
site 0572A   ; OUTI
site 0572C   ; OUTI
site 0572E   ; OUTI
site 05730   ; OUTI
site 05732   ; OUTI
site 05734   ; OUTI
site 05736   ; OUTI
site 05738   ; OUTI
site 0573A   ; OUTI
site 0573C   ; OUTI
site 0573E   ; OUTI
site 05740   ; OUTI
site 05745   ; OUTI
site 05747   ; OUTI
site 05749   ; OUTI
site 0574B   ; OUTI
site 0574D   ; OUTI
site 0574F   ; OUTI
site 05751   ; OUTI
site 05753   ; OUTI
site 05755   ; OUTI
site 05757   ; OUTI
site 05759   ; OUTI
site 0575B   ; OUTI
site 0575D   ; OUTI
site 0575F   ; OUTI
site 05761   ; OUTI
site 05763   ; OUTI
site 05765   ; OUTI
site 05767   ; OUTI
site 05769   ; OUTI
site 0576B   ; OUTI
site 0576D   ; OUTI
site 0576F   ; OUTI
site 05771   ; OUTI
site 05773   ; OUTI
site 05775   ; OUTI
site 05777   ; OUTI
site 05779   ; OUTI
site 0577B   ; OUTI
site 0577D   ; OUTI
site 0577F   ; OUTI
site 05781   ; OUTI
site 05783   ; OUTI
site 05788   ; OUTI
site 0578A   ; OUTI
site 0578C   ; OUTI
site 0578E   ; OUTI
site 05790   ; OUTI
site 05792   ; OUTI
site 05794   ; OUTI
site 05796   ; OUTI
site 05798   ; OUTI
site 0579A   ; OUTI
site 0579C   ; OUTI
site 0579E   ; OUTI
site 057A0   ; OUTI
site 057A2   ; OUTI
site 057A4   ; OUTI
site 057A6   ; OUTI
site 057A8   ; OUTI
site 057AA   ; OUTI
site 057AC   ; OUTI
site 057AE   ; OUTI
site 057B0   ; OUTI
site 057B2   ; OUTI
site 057B4   ; OUTI
site 057B6   ; OUTI
site 057B8   ; OUTI
site 057BA   ; OUTI
site 057BC   ; OUTI
site 057BE   ; OUTI
site 057C0   ; OUTI
site 057C2   ; OUTI
site 057C4   ; OUTI
site 057C6   ; OUTI
site 057CB   ; OUTI
site 057CD   ; OUTI
site 057CF   ; OUTI
site 057D1   ; OUTI
site 057D3   ; OUTI
site 057D5   ; OUTI
site 057D7   ; OUTI
site 057D9   ; OUTI
site 057DB   ; OUTI
site 057DD   ; OUTI
site 057DF   ; OUTI
site 057E1   ; OUTI
site 057E3   ; OUTI
site 057E5   ; OUTI
site 057E7   ; OUTI
site 057E9   ; OUTI
site 057EB   ; OUTI
site 057ED   ; OUTI
site 057EF   ; OUTI
site 057F1   ; OUTI
site 057F3   ; OUTI
site 057F5   ; OUTI
site 057F7   ; OUTI
site 057F9   ; OUTI
site 057FB   ; OUTI
site 057FD   ; OUTI
site 057FF   ; OUTI
site 05801   ; OUTI
site 05803   ; OUTI
site 05805   ; OUTI
site 05807   ; OUTI
site 05809   ; OUTI
site 0751D   ; OUTI
site 07520   ; OUTI
site 09798   ; OUT ($F0),A
site 097A1   ; OUT ($F1),A
site 097B9   ; OUT ($7F),A
site 097C9   ; OUT (C),D
site 097CF   ; OUT ($F1),A
site 097F1   ; OUT ($7F),A
site 097F5   ; OUT ($7F),A
site 09822   ; OTIR
site 09830   ; OTIR
site 0983A   ; OUT ($F0),A
site 09840   ; OUT ($F1),A
site 0984C   ; OUTI
site 09852   ; OUTI
site 098AC   ; OUT ($7F),A
site 098B0   ; OUT ($7F),A
site 09940   ; OUT ($7F),A
site 09944   ; OUT ($7F),A
site 0996C   ; OUT ($7F),A
site 09970   ; OUT ($7F),A
site 09974   ; OUT ($7F),A
site 09977   ; OUT ($7F),A
site 099DD   ; OUT ($F0),A
site 099E4   ; OUT ($F1),A
site 099EC   ; OUT ($F0),A
site 099F2   ; OUT ($F1),A
site 09AF3   ; OUT ($F0),A
site 09AFD   ; OUT (C),L
site 09AFF   ; OUT (C),L
site 09B01   ; OUT (C),L
site 09B0A   ; OUT ($F0),A
site 09B25   ; OUT (C),H
site 09B27   ; OUT (C),H
site 09B29   ; OUT (C),H
site 09B31   ; OUT ($F0),A
site 09B3F   ; OUT ($F1),A
site 09B4B   ; OUT ($F0),A
site 09B54   ; OUT ($F1),A
site 09D22   ; OUT ($F0),A
site 09D2B   ; OUT (C),A
site 09D30   ; OUT ($F0),A
site 09D36   ; OUTI
site 09DA7   ; OUT ($7F),A
site 09E74   ; OUT ($7F),A
site 09E9B   ; OUT ($7F),A
site 09EA0   ; OUT ($7F),A
site 09ECC   ; OUT ($F0),A
site 09EDA   ; OUT ($F1),A
site 09EE8   ; OUT ($F0),A
site 09F7F   ; OUTI
site 09F81   ; OUTI
site 09F83   ; OUTI
site 09F85   ; OUTI
site 09F87   ; OUTI
site 09F89   ; OUTI
site 09F8B   ; OUTI
site 09F8D   ; OUTI
site 09F8F   ; OUTI
site 09F91   ; OUTI
site 09F93   ; OUTI
site 09F9D   ; OUT (C),D
site 09FA6   ; OUT ($F1),A
site 09FA8   ; OUT ($F1),A
site 09FEA   ; OUT ($7F),A
site 0A040   ; OUT ($7F),A
site 0A07F   ; OUT ($7F),A
site 0A0E1   ; OUT ($7F),A
site 0A101   ; OUT ($7F),A
site 0A14D   ; OUT ($7F),A
site 0A157   ; OUT ($7F),A
site 0A19F   ; OUT ($7F),A
mapst 000AA   ; LD ($FFFF),A
mapst 000D9   ; LD ($FFFF),A
mapldk 000EF   # LD HL,$FFFC; LD (HL),$80
maphl 000F5   # LD (HL),$00, HL = $FFFD
maphl 000F8   # LD (HL),$01, HL = $FFFE
maphl 000FB   # LD (HL),$02, HL = $FFFF
mapst 0011A   ; LD ($FFFF),A
mapst 0014C   ; LD ($FFFF),A
mapst 00190   ; LD ($FFFF),A
mapst 001DB   ; LD ($FFFF),A
mapst 0031D   ; LD ($FFFF),A
mapst 008A4   ; LD ($FFFF),A
mapst 0098E   ; LD ($FFFF),A
mapst 00996   ; LD ($FFFF),A
mapst 009DE   ; LD ($FFFF),A
mapst 009EC   ; LD ($FFFF),A
mapst 00AD0   ; LD ($FFFF),A
mapst 01976   ; LD ($FFFF),A
mapst 01B82   ; LD ($FFFF),A
mapst 027B0   ; LD ($FFFF),A
mapst 027D3   ; LD ($FFFF),A
mapst 028B3   ; LD ($FFFF),A
mapst 02A1E   ; LD ($FFFF),A
mapst 02A3B   ; LD ($FFFF),A
mapst 02AE0   ; LD ($FFFF),A
mapst 02B50   ; LD ($FFFF),A
mapst 02BDC   ; LD ($FFFF),A
mapst 02C40   ; LD ($FFFF),A
mapst 02C86   ; LD ($FFFF),A
mapst 02DA7   ; LD ($FFFF),A
mapst 030EC   ; LD ($FFFF),A
mapst 036E2   ; LD ($FFFF),A
mapst 036F7   ; LD ($FFFF),A
mapst 03708   ; LD ($FFFF),A
mapst 039B1   ; LD ($FFFF),A
mapst 03A35   ; LD ($FFFF),A
mapst 03A65   ; LD ($FFFF),A
mapst 03AD6   ; LD ($FFFF),A
mapst 0516A   ; LD ($FFFF),A
mapst 0534A   ; LD ($FFFF),A
mapst 05966   ; LD ($FFFF),A
mapst 05A9A   ; LD ($FFFF),A
mapst 05AD2   ; LD ($FFFF),A
mapst 06344   ; LD ($FFFF),A
mapst 064CD   ; LD ($FFFF),A
mapst 0651B   ; LD ($FFFF),A
mapst 0653A   ; LD ($FFFF),A
mapst 06560   ; LD ($FFFF),A
mapst 067C5   ; LD ($FFFF),A
mapst 0681D   ; LD ($FFFF),A
mapst 06873   ; LD ($FFFF),A
mapst 071F0   ; LD ($FFFF),A
mapst 0720C   ; LD ($FFFF),A
mapst 0721A   ; LD ($FFFF),A
mapst 0723F   ; LD ($FFFF),A
mapst 07530   ; LD ($FFFF),A
mapst 07827   # LD ($FFFF),A; after LD A,$03; 29 bytes of valid code before it
mapst 07B5B   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 07B7D   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 07BCB   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 07BDB   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it

# Cyborg Hunter (USA, Europe, Brazil).cht, "Infinite Health": RAM $C21B is the LIFE bar, $20
# full; each hit takes points from it and at 0 the game restarts
poke "Infinite life"
ar 00C2-1B21
endpoke

# Cyborg Hunter (USA, Europe, Brazil).cht, "Infinite Psycho Power": RAM $C216 is the P.P bar,
# $20 full; each shot of the psycho weapon takes 2 from it
poke "Infinite psycho power"
ar 00C2-1620
endpoke

# Cyborg Hunter (USA, Europe, Brazil).cht, "Infinite Bombs": RAM $C059 is the bomb count; Up
# with Button 1 drops a bomb
poke "Infinite bombs"
ar 00C0-5909
endpoke

# Cyborg Hunter (USA, Europe, Brazil).cht, "Start With Twice As Much Energy And Psycho Power":
# the start values of LIFE and P.P are $40 instead of $20
poke "Double energy"
gg 408-46D-6EA
endpoke

# Cyborg Hunter (USA, Europe, Brazil).cht, "Have 1 Of Each Item All Doors Open No Main
# Cyborgs To Beat": every item byte from $C056 to $C05F and the bomb count start at 1, and the
# first room is the one labelled B
poke "Items, start area B"
gg 017-F5D-E6A
endpoke
