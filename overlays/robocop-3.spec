# RoboCop 3 (Europe, Brazil) (En), CRC32 9F951756, 256K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output (with a 600 s reference I/O log),
# then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; LD SP part) becomes the io vector, and the game
#   starts at $0004 with the SP its LD SP,nn set. The game has no RST of its own.
# - The game jumps to $0000 to start again: after the last of the attract screens ($0171),
#   when the reset button is pressed ($09D1), and from the RAM code that $09E2 copies to
#   $C000 when an object pointer is bad ($216F -> $09D4). Each jump goes to the cave at
#   $0010 in the unused zero bytes $0009-$0037: DI, then the start at $0004. The RAM code's
#   OUT ($C0),A, a port with no effect on a Master System, is two NOPs.
# - The store LD (BC),A at $583A that the scan lists is in data: $5800 is a data pointer
#   ($0DE7 stores it in $CDA7), not code.
# - Code that no call, jump or table in the cart names, patched as code: the name table
#   column routine at $1637 ($1651, $1653) and the CRAM loop at $2190.
# - The other byte scan hits are in banks 2-5 and 7-15, which hold graphics and data: no
#   code runs there in the reference log.
# - The frame handler ($0AD1) reads the status: with the frame flag it runs the frame path,
#   else the line path ($0B8D). Register 10 is $97, so the line interrupt comes at line 151.
# - The frame path wrote register 1 = $82 at $0AFA (display off, frame interrupts off) and
#   $E2 later ($0E2F), a time a Master System never shows. On the Next the path runs
#   past line 0, and the picture's top showed black; each display-on write also made the
#   runtime convert the frame's tiles at once. The write at $0AFA is left out.
# - A Master System takes a frame interrupt that came while frame interrupts were off as
#   soon as the game turns them on again. The runtime then only sets the status flag, and
#   the next line interrupt read it and ran the whole frame path at line 151, every frame
#   from then on (display off over the status bar). The cave at $0014, at the frame path's
#   EI; RETI, runs the handler again when frame interrupts are on and the flag is set, as
#   the Master System's interrupt line does.
# - The line path writes register 8 = 0 at line 151, so the status bar (lines 152-191)
#   does not scroll, and $D0 into sprite 0's Y in the sprite table at $1F00 (register 5
#   $BF), which ends the sprite list for those lines. Through the runtime the register 8
#   write came about 4 lines late, and the $D0 hid every sprite of the frame, as the Next
#   builds its sprites once a frame. robocop-3-raster.asm gives the copper the H of each
#   line from the game's RAM, and the runtime then does not give the game its line
#   interrupts; the raster routine gives no table when the game needs them (see its
#   comments). A sprite below line 151 is not cut off on the Next.
# - Three object routines in bank 10 ($B7B5, $B7E4, $B814) read both bytes of a pointer
#   from the same offset (LD L,(IX+$34); LD H,(IX+$34)) and then clear bit 7 three bytes
#   past it. With $F3 there (stage 4) the store goes to $F3F6: RAM mirror on a Master
#   System, the runtime's own code on the Next. Each RES 7,(HL); JP $2D14 jumps to the cave
#   at $0029, which does the store only for $C000-$FFFF, with $E000-$FFFF moved down to
#   $C000-$DFFF as the Master System's mirror does; a store into ROM is left out.
# - With $CE12 set (stage 3, register 10 $AF) the line path at $0BB5 turns the display off
#   at line 175, writes the status bar's name table row from $CFEB, waits 8 lines and
#   turns the display on: lines 176-183 are black and the status bar shows below. On the
#   Next the row upload ends after the picture, and the display-on came in the next frame:
#   no status bar. The display-off write calls the routine at $7E00 (unused $FF bytes at
#   the end of bank 1), which turns the tilemap and sprites off, waits for the Next's line
#   184 and turns them on, as the runtime's display-on does. The display-on write is left
#   out. The routine writes NextReg $6B = $83, the runtime's value with no toppal switch.
# - The object routines $3DA8 and $3DBE return with carry set and IY as it was when no
#   object is free, and the callers in bank 10 still write through IY (LD (IY+$44),L;
#   LD (IY+$45),H, SET 2,(IY+1)). IY then often points into ROM ($AE86, $AEAC in stage 5):
#   a Master System drops those writes, the Next wrote them into the cart's code ($AECA,
#   $AEF0) and the game later ran the changed bytes into its restart. Both exits jump to
#   the cave at $7E40: an IY in ROM becomes $DD20, a block that no reference run of the six
#   stages writes ($DCDE-$DFB1; the stack never goes below $DFB2), and an IY in
#   $E000-$FFFF moves down to the RAM it mirrors.
name RoboCop 3
cart 9F951756
hz 50
rastercode robocop-3-raster.asm
vector 00 io
start 0004 DFF0
asm 00004 2   ; IM 1 -> IM 2
    im 2
endasm
asm 00010 4   ; unused zero bytes: the start of $0000 for the game's own jumps there
    di
    jp $0004
endasm
asm 00171 3   ; JP $0000
    jp $0010
endasm
asm 009D1 3   ; JP Z,$0000
    jp z,$0010
endasm
asm 009F3 5   ; copied to $C003: OUT ($C0),A; JP $0000
    nop
    nop
    jp $0010
endasm
asm 00AFA 9   ; LD A,$82; OUT ($BF),A; NOP; LD A,$81; OUT ($BF),A: the display-off write
endasm
asm 00BBD 9   ; line path, $CE12 mode: LD A,$82; OUT ($BF),A; NOP; LD A,$81; OUT ($BF),A
    call $7E00
endasm
asm 00BE4 9   ; line path, $CE12 mode: LD A,$E2; OUT ($BF),A; NOP; LD A,$81; OUT ($BF),A
endasm
asm 07E00 60  ; unused $FF bytes at the end of bank 1: the line path's blank band
    ld bc,$243B
    ld a,$15
    out (c),a
    inc b
    in a,(c)
    ld l,a                  ; sprites and layers as the runtime set them
    and $FE
    out (c),a               ; sprites off
    db $ED,$91,$6B,$02      ; nextreg $6B,$02: tilemap off
lp_wait:
    dec b
    ld a,$1E
    out (c),a
    inc b
    in a,(c)
    or a
    jr nz,lp_on             ; line 256 or later
    dec b
    ld a,$1F
    out (c),a
    inc b
    in a,(c)
    cp 184
    jr nc,lp_on
    cp 160
    jr nc,lp_wait
lp_on:
    dec b
    ld a,$15
    out (c),a
    inc b
    ld a,l
    out (c),a               ; sprites back
    db $ED,$91,$6B,$83      ; nextreg $6B,$83: tilemap on, as the runtime's display-on
    ret
endasm
asm 00B44 4   ; end of the frame path: POP AF; EI; RETI
    jp $0014
endasm
asm 00014 21  ; unused zero bytes: the end of the frame path, with the Master System's level interrupt
    ld a,(vdp_regs+1)
    and $20
    jr z,.out
    ld a,(vdp_status)
    rla
    jr nc,.out
    pop af
    jp $0AD1
.out:
    pop af
    ei
    reti
endasm
asm 2B7BF 5   ; RES 7,(HL); JP $2D14 (bank 10)
    jp $0029
endasm
asm 2B7EE 5   ; RES 7,(HL); JP $2D14 (bank 10)
    jp $0029
endasm
asm 2B81E 5   ; RES 7,(HL); JP $2D14 (bank 10)
    jp $0029
endasm
asm 00029 15  ; unused zero bytes: the RES 7 of the three object routines, in RAM only
    bit 7,h
    jr z,res7_out
    bit 6,h
    jr z,res7_out
    res 5,h
    res 7,(hl)
res7_out:
    jp $2D14
endasm
asm 03DBA 4   ; $3DA8 with no free object: EXX; EX AF,AF'; SCF; RET
    jp $7E40
endasm
asm 03DD0 4   ; $3DBE with no free object: EX AF,AF'; EXX; SCF; RET
    jp $7E40
endasm
asm 07E40 26  ; unused $FF bytes at the end of bank 1: the object routines' failure exit
    exx
    ex af,af'
    push af
    ld a,iyh
    cp $C0
    jr c,obj_rom
    cp $E0
    jr c,obj_ok
    and $DF                 ; $E000-$FFFF: the RAM it mirrors
    ld iyh,a
    jr obj_ok
obj_rom:
    ld iy,$DD20             ; a ROM pointer: a block of RAM the game never writes
obj_ok:
    pop af
    scf
    ret
endasm
site 01651   ; OUTI
site 01653   ; OUTI
site 02194   ; OUT ($BF),A
site 02198   ; OUT ($BF),A
site 021A2   ; OUT ($BE),A
site 00090   ; IN A,($BF)
site 0009A   ; OUT ($BF),A
site 000A1   ; OUT ($BF),A
site 004A6   ; OUT ($BF),A
site 004AB   ; OUT ($BF),A
site 009CC   ; IN A,($DF)
site 00A07   ; IN A,($DC)
site 00A36   ; IN A,($DC)
site 00A3E   ; IN A,($DD)
site 00A6C   ; IN A,($7E)
site 00AD2   ; IN A,($BF)
site 00B9C   ; OUT ($BF),A
site 00BA1   ; OUT ($BF),A
site 00BA5   ; OUT ($BF),A
site 00BAA   ; OUT ($BF),A
site 00BAF   ; OUT ($BE),A
site 00BB8   ; IN A,($7E)
site 00BD0   ; IN A,($7E)
site 00BFB   ; OUT ($BF),A
site 00C01   ; OUT ($BF),A
site 00C04   ; OUTI
site 00C06   ; OUTI
site 00C08   ; OUTI
site 00C0A   ; OUTI
site 00C0C   ; OUTI
site 00C0E   ; OUTI
site 00C10   ; OUTI
site 00C12   ; OUTI
site 00C14   ; OUTI
site 00C16   ; OUTI
site 00C18   ; OUTI
site 00C1A   ; OUTI
site 00C1C   ; OUTI
site 00C1E   ; OUTI
site 00C20   ; OUTI
site 00C22   ; OUTI
site 00C24   ; OUTI
site 00C26   ; OUTI
site 00C28   ; OUTI
site 00C2A   ; OUTI
site 00C2C   ; OUTI
site 00C2E   ; OUTI
site 00C30   ; OUTI
site 00C32   ; OUTI
site 00C34   ; OUTI
site 00C36   ; OUTI
site 00C38   ; OUTI
site 00C3A   ; OUTI
site 00C3C   ; OUTI
site 00C3E   ; OUTI
site 00C40   ; OUTI
site 00C42   ; OUTI
site 00C44   ; OUTI
site 00C46   ; OUTI
site 00C48   ; OUTI
site 00C4A   ; OUTI
site 00C4C   ; OUTI
site 00C4E   ; OUTI
site 00C50   ; OUTI
site 00C52   ; OUTI
site 00C54   ; OUTI
site 00C56   ; OUTI
site 00C58   ; OUTI
site 00C5A   ; OUTI
site 00C5C   ; OUTI
site 00C5E   ; OUTI
site 00C60   ; OUTI
site 00C62   ; OUTI
site 00C64   ; OUTI
site 00C66   ; OUTI
site 00C68   ; OUTI
site 00C6A   ; OUTI
site 00C6C   ; OUTI
site 00C6E   ; OUTI
site 00C70   ; OUTI
site 00C72   ; OUTI
site 00C74   ; OUTI
site 00C76   ; OUTI
site 00C78   ; OUTI
site 00C7A   ; OUTI
site 00C7C   ; OUTI
site 00C7E   ; OUTI
site 00C80   ; OUTI
site 00C82   ; OUTI
site 00C8C   ; OUT ($BF),A
site 00C92   ; OUT ($BF),A
site 00C95   ; OUTI
site 00C97   ; OUTI
site 00C99   ; OUTI
site 00C9B   ; OUTI
site 00C9D   ; OUTI
site 00C9F   ; OUTI
site 00CA1   ; OUTI
site 00CA3   ; OUTI
site 00CA5   ; OUTI
site 00CA7   ; OUTI
site 00CA9   ; OUTI
site 00CAB   ; OUTI
site 00CAD   ; OUTI
site 00CAF   ; OUTI
site 00CB1   ; OUTI
site 00CB3   ; OUTI
site 00CBD   ; OUT ($BF),A
site 00CC3   ; OUT ($BF),A
site 00CC6   ; OUTI
site 00CC8   ; OUTI
site 00CCA   ; OUTI
site 00CCC   ; OUTI
site 00CCE   ; OUTI
site 00CD0   ; OUTI
site 00CD2   ; OUTI
site 00CD4   ; OUTI
site 00D17   ; OUT ($BF),A
site 00D20   ; OUT ($BF),A
site 00D29   ; OUTI
site 00D54   ; OUT ($BF),A
site 00D58   ; OUT ($BF),A
site 00D5C   ; OUTI
site 00D5E   ; OUTI
site 00D60   ; OUTI
site 00D62   ; OUTI
site 00D90   ; OTIR
site 00DC5   ; OUT ($BF),A
site 00DCE   ; OUT ($BF),A
site 00DDE   ; OUT ($BE),A
site 00E76   ; OUT ($BE),A
site 00E84   ; OTIR
site 00E86   ; IN A,($BF)
site 00E8E   ; OTIR
site 00EF9   ; OUT ($BE),A
site 00FC7   ; OUT ($BF),A
site 00FCB   ; OUT ($BF),A
site 00FD9   ; OUTI
site 00FDB   ; OUTI
site 00FDD   ; OUTI
site 00FDF   ; OUTI
site 00FE1   ; OUTI
site 00FE3   ; OUTI
site 00FE5   ; OUTI
site 00FE7   ; OUTI
site 00FE9   ; OUTI
site 00FEB   ; OUTI
site 00FED   ; OUTI
site 00FEF   ; OUTI
site 00FF1   ; OUTI
site 00FF3   ; OUTI
site 00FF5   ; OUTI
site 00FF7   ; OUTI
site 00FF9   ; OUTI
site 00FFB   ; OUTI
site 00FFD   ; OUTI
site 00FFF   ; OUTI
site 01001   ; OUTI
site 01003   ; OUTI
site 01005   ; OUTI
site 01007   ; OUTI
site 01009   ; OUTI
site 0100B   ; OUTI
site 0100D   ; OUTI
site 0100F   ; OUTI
site 01011   ; OUTI
site 01013   ; OUTI
site 01015   ; OUTI
site 01017   ; OUTI
site 0119A   ; OUT (C),E
site 0119D   ; OUT (C),D
site 011A1   ; OUTI
site 011A3   ; OUTI
site 011AF   ; OUT (C),E
site 011B2   ; OUT (C),D
site 011B6   ; OUTI
site 011B8   ; OUTI
site 011C4   ; OUT (C),E
site 011C7   ; OUT (C),D
site 011CB   ; OUTI
site 011CD   ; OUTI
site 011D9   ; OUT (C),E
site 011DC   ; OUT (C),D
site 011E0   ; OUTI
site 011E2   ; OUTI
site 011EE   ; OUT (C),E
site 011F1   ; OUT (C),D
site 011F5   ; OUTI
site 011F7   ; OUTI
site 01203   ; OUT (C),E
site 01206   ; OUT (C),D
site 0120A   ; OUTI
site 0120C   ; OUTI
site 01218   ; OUT (C),E
site 0121B   ; OUT (C),D
site 0121F   ; OUTI
site 01221   ; OUTI
site 0122D   ; OUT (C),E
site 01230   ; OUT (C),D
site 01234   ; OUTI
site 01236   ; OUTI
site 01242   ; OUT (C),E
site 01245   ; OUT (C),D
site 01249   ; OUTI
site 0124B   ; OUTI
site 01257   ; OUT (C),E
site 0125A   ; OUT (C),D
site 0125E   ; OUTI
site 01260   ; OUTI
site 0126C   ; OUT (C),E
site 0126F   ; OUT (C),D
site 01273   ; OUTI
site 01275   ; OUTI
site 01281   ; OUT (C),E
site 01284   ; OUT (C),D
site 01288   ; OUTI
site 0128A   ; OUTI
site 01296   ; OUT (C),E
site 01299   ; OUT (C),D
site 0129D   ; OUTI
site 0129F   ; OUTI
site 012AB   ; OUT (C),E
site 012AE   ; OUT (C),D
site 012B2   ; OUTI
site 012B4   ; OUTI
site 012C0   ; OUT (C),E
site 012C3   ; OUT (C),D
site 012C7   ; OUTI
site 012C9   ; OUTI
site 012D5   ; OUT (C),E
site 012D8   ; OUT (C),D
site 012DC   ; OUTI
site 012DE   ; OUTI
site 012EA   ; OUT (C),E
site 012ED   ; OUT (C),D
site 012F1   ; OUTI
site 012F3   ; OUTI
site 012FF   ; OUT (C),E
site 01302   ; OUT (C),D
site 01306   ; OUTI
site 01308   ; OUTI
site 01314   ; OUT (C),E
site 01317   ; OUT (C),D
site 0131B   ; OUTI
site 0131D   ; OUTI
site 01333   ; OUT (C),E
site 01336   ; OUT (C),D
site 0133A   ; OUTI
site 0133C   ; OUTI
site 0133E   ; OUTI
site 01340   ; OUTI
site 01342   ; OUTI
site 01344   ; OUTI
site 01346   ; OUTI
site 01348   ; OUTI
site 0134A   ; OUTI
site 0134C   ; OUTI
site 0134E   ; OUTI
site 01350   ; OUTI
site 01352   ; OUTI
site 01354   ; OUTI
site 01356   ; OUTI
site 01358   ; OUTI
site 0135A   ; OUTI
site 0135C   ; OUTI
site 0135E   ; OUTI
site 01360   ; OUTI
site 01362   ; OUTI
site 01364   ; OUTI
site 01366   ; OUTI
site 01368   ; OUTI
site 0136A   ; OUTI
site 0136C   ; OUTI
site 0136E   ; OUTI
site 01370   ; OUTI
site 01372   ; OUTI
site 01374   ; OUTI
site 01376   ; OUTI
site 01378   ; OUTI
site 0137A   ; OUTI
site 0137C   ; OUTI
site 0137E   ; OUTI
site 01380   ; OUTI
site 01382   ; OUTI
site 01384   ; OUTI
site 01386   ; OUTI
site 01388   ; OUTI
site 0138A   ; OUTI
site 0138C   ; OUTI
site 0138E   ; OUTI
site 01390   ; OUTI
site 01392   ; OUTI
site 01394   ; OUTI
site 01396   ; OUTI
site 01398   ; OUTI
site 0139A   ; OUTI
site 0139C   ; OUTI
site 0139E   ; OUTI
site 013A0   ; OUTI
site 013A2   ; OUTI
site 013A4   ; OUTI
site 013A6   ; OUTI
site 013A8   ; OUTI
site 013AA   ; OUTI
site 013AC   ; OUTI
site 013AE   ; OUTI
site 013B0   ; OUTI
site 013B2   ; OUTI
site 013B4   ; OUTI
site 013B6   ; OUTI
site 013B8   ; OUTI
site 01474   ; OUT ($BF),A
site 01478   ; OUT ($BF),A
site 0147E   ; OUTI
site 01480   ; OUTI
site 01482   ; OUTI
site 01484   ; OUTI
site 01486   ; OUTI
site 01488   ; OUTI
site 0148A   ; OUTI
site 0148C   ; OUTI
site 0148E   ; OUTI
site 01490   ; OUTI
site 01492   ; OUTI
site 01494   ; OUTI
site 01496   ; OUTI
site 01498   ; OUTI
site 0149A   ; OUTI
site 0149C   ; OUTI
site 0149E   ; OUTI
site 014A0   ; OUTI
site 014A2   ; OUTI
site 014A4   ; OUTI
site 014A6   ; OUTI
site 014A8   ; OUTI
site 014AA   ; OUTI
site 014AC   ; OUTI
site 014AE   ; OUTI
site 014B0   ; OUTI
site 014B2   ; OUTI
site 014B4   ; OUTI
site 014B6   ; OUTI
site 014B8   ; OUTI
site 014BA   ; OUTI
site 014BC   ; OUTI
site 01546   ; OUT (C),A
site 01549   ; OUT (C),A
site 0155A   ; OUTI
site 0155C   ; OUTI
site 0155E   ; OUTI
site 01560   ; OUTI
site 01562   ; OUTI
site 01564   ; OUTI
site 01566   ; OUTI
site 01568   ; OUTI
site 0156A   ; OUTI
site 0156C   ; OUTI
site 0156E   ; OUTI
site 01570   ; OUTI
site 01572   ; OUTI
site 01574   ; OUTI
site 01576   ; OUTI
site 01578   ; OUTI
site 0157A   ; OUTI
site 0157C   ; OUTI
site 0157E   ; OUTI
site 01580   ; OUTI
site 01582   ; OUTI
site 01584   ; OUTI
site 01586   ; OUTI
site 01588   ; OUTI
site 0158A   ; OUTI
site 0158C   ; OUTI
site 0158E   ; OUTI
site 01590   ; OUTI
site 01592   ; OUTI
site 01594   ; OUTI
site 01596   ; OUTI
site 01598   ; OUTI
site 01674   ; OUT ($BF),A
site 01679   ; OUT ($BF),A
site 01696   ; OUT ($BE),A
site 0169E   ; OUT ($BE),A
site 016C8   ; OUT ($BF),A
site 016CF   ; OUT ($BF),A
site 016FB   ; OUT ($BE),A
site 01704   ; OUT ($BE),A
site 0172F   ; OUT ($BE),A
site 01739   ; OUT ($BE),A
site 01969   ; IN A,($DC)
site 019FC   ; IN A,($DC)
site 01BB4   ; IN A,($DC)
site 01BBB   ; IN A,($DC)
site 01BC4   ; OUT ($BF),A
site 01BC9   ; OUT ($BF),A
site 01BCE   ; OUT ($BE),A
site 01BD3   ; OUT ($BF),A
site 01BD8   ; OUT ($BF),A
site 01BDD   ; OUT ($BE),A
site 02076   ; OUT ($BE),A
site 0231E   ; OUT ($BF),A
site 02323   ; OUT ($BF),A
site 0232A   ; OTIR
site 03E0D   ; OUT ($BF),A
site 03E13   ; OUT ($BF),A
site 03E52   ; OUT ($BE),A
site 03E57   ; OUT ($BE),A
site 03EAF   ; OUT ($BF),A
site 03EB4   ; OUT ($BF),A
site 03EB8   ; IN A,($BE)
site 03EBF   ; OUT ($BF),A
site 03EC5   ; OUT ($BF),A
site 03ECA   ; OUT ($BE),A
site 03EDE   ; OUT ($BE),A
site 03EE8   ; OUT ($BE),A
site 04073   ; OUTI
site 04075   ; OUTI
site 04077   ; OUTI
site 04079   ; OUTI
site 0407B   ; OUTI
site 0407D   ; OUTI
site 0407F   ; OUTI
site 04081   ; OUTI
site 04083   ; OUTI
site 04085   ; OUTI
site 04087   ; OUTI
site 04089   ; OUTI
site 0408B   ; OUTI
site 0408D   ; OUTI
site 0408F   ; OUTI
site 04091   ; OUTI
site 04093   ; OUTI
site 04095   ; OUTI
site 04097   ; OUTI
site 04099   ; OUTI
site 0409B   ; OUTI
site 0409D   ; OUTI
site 0409F   ; OUTI
site 040A1   ; OUTI
site 040A3   ; OUTI
site 040A5   ; OUTI
site 040A7   ; OUTI
site 040A9   ; OUTI
site 040AB   ; OUTI
site 040AD   ; OUTI
site 040AF   ; OUTI
site 040B1   ; OUTI
site 040B3   ; OUTI
site 040B5   ; OUTI
site 040B7   ; OUTI
site 040B9   ; OUTI
site 040BB   ; OUTI
site 040BD   ; OUTI
site 040BF   ; OUTI
site 040C1   ; OUTI
site 040C3   ; OUTI
site 040C5   ; OUTI
site 040C7   ; OUTI
site 040C9   ; OUTI
site 040CB   ; OUTI
site 040CD   ; OUTI
site 040CF   ; OUTI
site 040D1   ; OUTI
site 040D3   ; OUTI
site 040D5   ; OUTI
site 040D7   ; OUTI
site 040D9   ; OUTI
site 040DB   ; OUTI
site 040DD   ; OUTI
site 040DF   ; OUTI
site 040E1   ; OUTI
site 040E3   ; OUTI
site 040E5   ; OUTI
site 040E7   ; OUTI
site 040E9   ; OUTI
site 040EB   ; OUTI
site 040ED   ; OUTI
site 040EF   ; OUTI
site 040F1   ; OUTI
site 040FC   ; OUTI
site 040FE   ; OUTI
site 04100   ; OUTI
site 04102   ; OUTI
site 04104   ; OUTI
site 04106   ; OUTI
site 04108   ; OUTI
site 0410A   ; OUTI
site 0410C   ; OUTI
site 0410E   ; OUTI
site 04110   ; OUTI
site 04112   ; OUTI
site 04114   ; OUTI
site 04116   ; OUTI
site 04118   ; OUTI
site 0411A   ; OUTI
site 0411C   ; OUTI
site 0411E   ; OUTI
site 04120   ; OUTI
site 04122   ; OUTI
site 04124   ; OUTI
site 04126   ; OUTI
site 04128   ; OUTI
site 0412A   ; OUTI
site 0412C   ; OUTI
site 0412E   ; OUTI
site 04130   ; OUTI
site 04132   ; OUTI
site 04134   ; OUTI
site 04136   ; OUTI
site 04138   ; OUTI
site 0413A   ; OUTI
site 0413C   ; OUTI
site 0413E   ; OUTI
site 04140   ; OUTI
site 04142   ; OUTI
site 04144   ; OUTI
site 04146   ; OUTI
site 04148   ; OUTI
site 0414A   ; OUTI
site 0414C   ; OUTI
site 0414E   ; OUTI
site 04150   ; OUTI
site 04152   ; OUTI
site 04154   ; OUTI
site 04156   ; OUTI
site 04158   ; OUTI
site 0415A   ; OUTI
site 0415C   ; OUTI
site 0415E   ; OUTI
site 04160   ; OUTI
site 04162   ; OUTI
site 04164   ; OUTI
site 04166   ; OUTI
site 04168   ; OUTI
site 0416A   ; OUTI
site 0416C   ; OUTI
site 0416E   ; OUTI
site 04170   ; OUTI
site 04172   ; OUTI
site 04174   ; OUTI
site 04176   ; OUTI
site 04178   ; OUTI
site 0417A   ; OUTI
site 0417C   ; OUTI
site 0417E   ; OUTI
site 04180   ; OUTI
site 04182   ; OUTI
site 04184   ; OUTI
site 04186   ; OUTI
site 04188   ; OUTI
site 0418A   ; OUTI
site 0418C   ; OUTI
site 0418E   ; OUTI
site 04190   ; OUTI
site 04192   ; OUTI
site 04194   ; OUTI
site 04196   ; OUTI
site 04198   ; OUTI
site 0419A   ; OUTI
site 0419C   ; OUTI
site 0419E   ; OUTI
site 041A0   ; OUTI
site 041A2   ; OUTI
site 041A4   ; OUTI
site 041A6   ; OUTI
site 041A8   ; OUTI
site 041AA   ; OUTI
site 041AC   ; OUTI
site 041AE   ; OUTI
site 041B0   ; OUTI
site 041B2   ; OUTI
site 041B4   ; OUTI
site 041B6   ; OUTI
site 041B8   ; OUTI
site 041BA   ; OUTI
site 041BC   ; OUTI
site 041BE   ; OUTI
site 041C0   ; OUTI
site 041C2   ; OUTI
site 041C4   ; OUTI
site 041C6   ; OUTI
site 041C8   ; OUTI
site 041CA   ; OUTI
site 041CC   ; OUTI
site 041CE   ; OUTI
site 041D0   ; OUTI
site 041D2   ; OUTI
site 041D4   ; OUTI
site 041D6   ; OUTI
site 041D8   ; OUTI
site 041DA   ; OUTI
site 041DC   ; OUTI
site 041DE   ; OUTI
site 041E0   ; OUTI
site 041E2   ; OUTI
site 041E4   ; OUTI
site 041E6   ; OUTI
site 041E8   ; OUTI
site 041EA   ; OUTI
site 041EC   ; OUTI
site 041EE   ; OUTI
site 041F0   ; OUTI
site 041F2   ; OUTI
site 041F4   ; OUTI
site 041F6   ; OUTI
site 041F8   ; OUTI
site 041FA   ; OUTI
site 04228   ; OUTI
site 0422A   ; OUTI
site 0422C   ; OUTI
site 0422E   ; OUTI
site 04230   ; OUTI
site 04232   ; OUTI
site 04234   ; OUTI
site 04236   ; OUTI
site 0423F   ; OUTD
site 04241   ; OUTD
site 04243   ; OUTD
site 04245   ; OUTD
site 04247   ; OUTD
site 04249   ; OUTD
site 0424B   ; OUTD
site 0424D   ; OUTD
site 0424F   ; OUTD
site 04251   ; OUTD
site 04253   ; OUTD
site 04255   ; OUTD
site 04257   ; OUTD
site 04259   ; OUTD
site 0425B   ; OUTD
site 0425D   ; OUTD
site 0425F   ; OUTD
site 04261   ; OUTD
site 04263   ; OUTD
site 04265   ; OUTD
site 04267   ; OUTD
site 04269   ; OUTD
site 0426B   ; OUTD
site 0426D   ; OUTD
site 0426F   ; OUTD
site 04271   ; OUTD
site 04273   ; OUTD
site 04275   ; OUTD
site 04277   ; OUTD
site 04279   ; OUTD
site 0427B   ; OUTD
site 0427D   ; OUTD
site 0427F   ; OUTD
site 04281   ; OUTD
site 04283   ; OUTD
site 04285   ; OUTD
site 04287   ; OUTD
site 04289   ; OUTD
site 0428B   ; OUTD
site 0428D   ; OUTD
site 0428F   ; OUTD
site 04291   ; OUTD
site 04293   ; OUTD
site 04295   ; OUTD
site 04297   ; OUTD
site 04299   ; OUTD
site 0429B   ; OUTD
site 0429D   ; OUTD
site 0429F   ; OUTD
site 042A1   ; OUTD
site 042A3   ; OUTD
site 042A5   ; OUTD
site 042A7   ; OUTD
site 042A9   ; OUTD
site 042AB   ; OUTD
site 042AD   ; OUTD
site 042B8   ; OUTI
site 042BA   ; OUTI
site 042BC   ; OUTI
site 042BE   ; OUTI
site 042C0   ; OUTI
site 042C2   ; OUTI
site 042C4   ; OUTI
site 042C6   ; OUTI
site 042C8   ; OUTI
site 042CA   ; OUTI
site 042CC   ; OUTI
site 042CE   ; OUTI
site 042D0   ; OUTI
site 042D2   ; OUTI
site 042D4   ; OUTI
site 042D6   ; OUTI
site 042DD   ; OUTI
site 042DF   ; OUTD
site 042E3   ; OUTI
site 042E5   ; OUTD
site 042E9   ; OUTI
site 042EB   ; OUTD
site 042EF   ; OUTI
site 042F1   ; OUTD
site 042F5   ; OUTI
site 042F7   ; OUTD
site 042FB   ; OUTI
site 042FD   ; OUTD
site 04301   ; OUTI
site 04303   ; OUTD
site 04307   ; OUTI
site 04309   ; OUTD
site 0430D   ; OUTI
site 0430F   ; OUTD
site 04313   ; OUTI
site 04315   ; OUTD
site 04319   ; OUTI
site 0431B   ; OUTD
site 0431F   ; OUTI
site 04321   ; OUTD
site 04325   ; OUTI
site 04327   ; OUTD
site 0432B   ; OUTI
site 0432D   ; OUTD
site 04331   ; OUTI
site 04333   ; OUTD
site 04337   ; OUTI
site 04339   ; OUTD
site 0433D   ; OUTI
site 0433F   ; OUTD
site 04343   ; OUTI
site 04345   ; OUTD
site 04349   ; OUTI
site 0434B   ; OUTD
site 0434F   ; OUTI
site 04351   ; OUTD
site 04355   ; OUTI
site 04357   ; OUTD
site 0435B   ; OUTI
site 0435D   ; OUTD
site 04361   ; OUTI
site 04363   ; OUTD
site 04367   ; OUTI
site 04369   ; OUTD
site 0436D   ; OUTI
site 0436F   ; OUTD
site 04373   ; OUTI
site 04375   ; OUTD
site 04379   ; OUTI
site 0437B   ; OUTD
site 0437F   ; OUTI
site 04381   ; OUTD
site 04385   ; OUTI
site 04387   ; OUTD
site 0438B   ; OUTI
site 0438D   ; OUTD
site 04391   ; OUTI
site 04393   ; OUTD
site 04397   ; OUTI
site 04399   ; OUTD
site 0439D   ; OUTI
site 0439F   ; OUTD
site 043A3   ; OUTI
site 043A5   ; OUTD
site 043A9   ; OUTI
site 043AB   ; OUTD
site 043AF   ; OUTI
site 043B1   ; OUTD
site 043B5   ; OUTI
site 043B7   ; OUTD
site 043BB   ; OUTI
site 043BD   ; OUTD
site 043C1   ; OUTI
site 043C3   ; OUTD
site 043C7   ; OUTI
site 043C9   ; OUTD
site 043CD   ; OUTI
site 043CF   ; OUTD
site 043D3   ; OUTI
site 043D5   ; OUTD
site 043D9   ; OUTI
site 043DB   ; OUTD
site 043DF   ; OUTI
site 043E1   ; OUTD
site 043E5   ; OUTI
site 043E7   ; OUTD
site 043EB   ; OUTI
site 043ED   ; OUTD
site 043F1   ; OUTI
site 043F3   ; OUTD
site 043F7   ; OUTI
site 043F9   ; OUTD
site 043FD   ; OUTI
site 043FF   ; OUTD
site 04403   ; OUTI
site 04405   ; OUTD
site 04409   ; OUTI
site 0440B   ; OUTD
site 0440F   ; OUTI
site 04411   ; OUTD
site 04415   ; OUTI
site 04417   ; OUTD
site 0441B   ; OUTI
site 0441D   ; OUTD
site 04421   ; OUTI
site 04423   ; OUTD
site 04427   ; OUTI
site 04429   ; OUTD
site 07CAB   ; OUT ($BF),A
site 07CB2   ; OUT ($BF),A
site 07CBA   ; OUT ($BE),A
site 07CEA   ; OUT ($BF),A
site 07CF1   ; OUT ($BF),A
site 07CF9   ; OUT ($BE),A
site 07D09   ; OUT ($BF),A
site 07D10   ; OUT ($BF),A
site 07D18   ; OUT ($BE),A
site 18E57   ; OUT ($7F),A
site 18E5B   ; OUT ($7F),A
site 18E68   ; OUT ($7F),A
site 18E6C   ; OUT ($7F),A
site 18E9D   ; OUT ($7F),A
site 18EB4   ; OUT ($7F),A
site 18EC8   ; OUT ($7F),A
site 18ED7   ; OUT ($7F),A
site 18EEE   ; OUT ($7F),A
site 18F02   ; OUT ($7F),A
site 18F2F   ; OUT ($7F),A
site 18F42   ; OUT ($7F),A
site 18F59   ; OUT ($7F),A
site 18F5F   ; OUT ($7F),A
site 18F83   ; OUT ($7F),A
site 18F9A   ; OUT ($7F),A
site 18FAE   ; OUT ($7F),A
site 1900B   ; OUT ($7F),A
site 191F4   ; OUT ($7F),A
site 191F9   ; OUT ($7F),A
site 1920D   ; OUT ($7F),A
site 19220   ; OUT ($7F),A
site 1922C   ; OUT ($7F),A
site 1923F   ; OUT ($7F),A
site 1A009   ; OUT ($BF),A
site 1A00D   ; OUT ($BF),A
site 1A012   ; OUTI
site 1A017   ; OUTI
site 1A01C   ; OUTI
site 1A021   ; OUTI
site 1A026   ; OUTI
site 1A02B   ; OUTI
site 1A030   ; OUTI
site 1A035   ; OUTI
site 1A03A   ; OUTI
site 1A03F   ; OUTI
site 1A044   ; OUTI
site 1A049   ; OUTI
site 1A04E   ; OUTI
site 1A053   ; OUTI
site 1A058   ; OUTI
site 1A05D   ; OUTI
site 1A062   ; OUTI
site 1A067   ; OUTI
site 1A06C   ; OUTI
site 1A071   ; OUTI
site 1A076   ; OUTI
site 1A07B   ; OUTI
site 1A080   ; OUTI
site 1A085   ; OUTI
site 1A08A   ; OUTI
site 1A08F   ; OUTI
site 1A094   ; OUTI
site 1A099   ; OUTI
site 1A09E   ; OUTI
site 1A0A3   ; OUTI
site 1A0A8   ; OUTI
site 1A0AD   ; OUTI
site 1A1AB   ; OUT ($BF),A
site 1A1AF   ; OUT ($BF),A
site 1A1B4   ; OUTI
site 1A1B9   ; OUTI
site 1A1BE   ; OUTI
site 1A1C3   ; OUTI
site 1A1C8   ; OUTI
site 1A1CD   ; OUTI
site 1A1D2   ; OUTI
site 1A1D7   ; OUTI
site 1A1DC   ; OUTI
site 1A1E1   ; OUTI
site 1A1E6   ; OUTI
site 1A1EB   ; OUTI
site 1A1F0   ; OUTI
site 1A1F5   ; OUTI
site 1A1FA   ; OUTI
site 1A1FF   ; OUTI
site 1A204   ; OUTI
site 1A209   ; OUTI
site 1A20E   ; OUTI
site 1A213   ; OUTI
site 1A218   ; OUTI
site 1A21D   ; OUTI
site 1A222   ; OUTI
site 1A227   ; OUTI
site 1A22C   ; OUTI
site 1A231   ; OUTI
site 1A236   ; OUTI
site 1A23B   ; OUTI
site 1A240   ; OUTI
site 1A245   ; OUTI
site 1A24A   ; OUTI
site 1A24F   ; OUTI
site 1B301   ; OUT ($BE),A
site 1B337   ; OUT ($BE),A
site 1B34D   ; OUT ($BE),A
site 1B355   ; OUT ($BE),A
site 1B372   ; OUT ($BE),A
site 1B37A   ; OUT ($BE),A
site 1B38D   ; OUT ($BE),A
site 1B395   ; OUT ($BE),A
site 1B3C8   ; OUT ($BE),A
site 1B3E4   ; OUT ($BE),A
site 1B3ED   ; OUT ($BE),A
site 1B407   ; OUT ($BE),A
site 1B410   ; OUT ($BE),A
site 1B419   ; OUT ($BE),A
site 1B422   ; OUT ($BE),A
site 1B44C   ; OUT ($BE),A
site 1B475   ; OUT ($BE),A
site 1B47E   ; OUT ($BE),A
site 1B49A   ; OUT ($BE),A
site 1B4A3   ; OUT ($BE),A
mapst 00082   ; LD ($FFFC),A
mapst 00085   ; LD ($FFFD),A
mapst 00089   ; LD ($FFFE),A
mapst 0008D   ; LD ($FFFF),A
mapst 000B6   ; LD ($FFFF),A
mapst 00176   ; LD ($FFFF),A
mapst 0017F   ; LD ($FFFF),A
mapst 00185   ; LD ($FFFF),A
mapst 0018E   ; LD ($FFFF),A
mapst 00251   ; LD ($FFFF),A
mapst 00263   ; LD ($FFFF),A
mapst 0027C   ; LD ($FFFF),A
mapst 00287   ; LD ($FFFF),A
mapst 002D4   ; LD ($FFFF),A
mapst 002DF   ; LD ($FFFF),A
mapst 0034A   ; LD ($FFFF),A
mapst 0035C   ; LD ($FFFF),A
mapst 003D0   ; LD ($FFFF),A
mapst 003E2   ; LD ($FFFF),A
mapst 00490   ; LD ($FFFF),A
mapst 004C8   ; LD ($FFFF),A
mapst 004E8   ; LD ($FFFF),A
mapst 00526   ; LD ($FFFF),A
mapst 005A9   ; LD ($FFFF),A
mapst 005C7   ; LD ($FFFF),A
mapst 005DA   ; LD ($FFFF),A
mapst 005E3   ; LD ($FFFF),A
mapst 005FA   ; LD ($FFFF),A
mapst 0060C   ; LD ($FFFF),A
mapst 00613   ; LD ($FFFF),A
mapst 00624   ; LD ($FFFF),A
mapst 0062F   ; LD ($FFFF),A
mapst 0066D   ; LD ($FFFF),A
mapst 0090D   ; LD ($FFFF),A
mapst 00919   ; LD ($FFFF),A
mapst 00922   ; LD ($FFFF),A
mapst 009A3   ; LD ($FFFF),A
mapst 009AC   ; LD ($FFFF),A
mapst 009D6   ; LD ($FFFF),A
mapst 00A1A   ; LD ($FFFF),A
mapst 00AC4   ; LD ($FFFF),A
mapst 00ACD   ; LD ($FFFF),A
mapst 00B2D   ; LD ($FFFF),A
mapst 00B73   ; LD ($FFFF),A
mapst 00D7D   ; LD ($FFFF),A
mapst 00D86   ; LD ($FFFF),A
mapst 00EBD   ; LD ($FFFF),A
mapst 00F75   ; LD ($FFFF),A
mapst 00F90   ; LD ($FFFF),A
mapst 00FC0   ; LD ($FFFF),A
mapst 01024   ; LD ($FFFF),A
mapst 01410   ; LD ($FFFF),A
mapst 01426   ; LD ($FFFF),A
mapst 0145C   ; LD ($FFFF),A
mapst 015A9   ; LD ($FFFF),A
mapst 018AD   ; LD ($FFFF),A
mapst 018C0   ; LD ($FFFF),A
mapst 01903   ; LD ($FFFF),A
mapst 01916   ; LD ($FFFF),A
mapst 01A3A   ; LD ($FFFF),A
mapst 01C18   ; LD ($FFFF),A
mapst 01C2A   ; LD ($FFFF),A
mapst 01D25   ; LD ($FFFF),A
mapst 01EC2   ; LD ($FFFF),A
mapst 01ED4   ; LD ($FFFF),A
mapst 01EE4   ; LD ($FFFF),A
mapst 0204D   ; LD ($FFFF),A
mapst 0209B   ; LD ($FFFF),A
mapst 020A1   ; LD ($FFFF),A
mapst 020AA   ; LD ($FFFF),A
mapst 02319   ; LD ($FFFF),A
mapst 023C7   ; LD ($FFFF),A
mapst 023D0   ; LD ($FFFF),A
mapst 0252E   ; LD ($FFFF),A
mapst 02589   ; LD ($FFFF),A
mapst 02590   ; LD ($FFFF),A
mapst 02C12   ; LD ($FFFF),A
mapst 02C43   ; LD ($FFFF),A
mapst 02C66   ; LD ($FFFF),A
mapst 02C6F   ; LD ($FFFF),A
mapst 02C92   ; LD ($FFFF),A
mapst 02C9B   ; LD ($FFFF),A
mapst 02CC3   ; LD ($FFFF),A
mapst 02CD3   ; LD ($FFFF),A
mapst 02D44   ; LD ($FFFF),A
mapst 04453   ; LD ($FFFF),A
mapst 0445C   ; LD ($FFFF),A
mapst 07C7D   ; LD ($FFFF),A
mapst 00FA3   # LD ($FFFF),A; after LD A,($CE6D); 32 bytes of valid code before it
mapst 00FB4   # LD ($FFFF),A; after LD A,($CE68); 32 bytes of valid code before it
mapst 023D6   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 023DE   # LD ($FFFF),A; after LD A,$0A; 32 bytes of valid code before it
mapst 0450C   # LD ($FFFF),A; after LD A,$0A; 32 bytes of valid code before it

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# RoboCop 3 (Europe, Brazil).cht, "Infinite Lives": RAM $CE6A is the lives count; held at 3 the
# count never falls
poke "Infinite lives"
ar 00CE-6A03
endpoke

# RoboCop 3 (Europe, Brazil).cht, "Infinite Health" (also in the Action Replay file): RAM $C760
# is the energy bar; held at $3F hits cost nothing
poke "Infinite energy"
ar 00C7-603F
endpoke

# RoboCop 3 (Europe) (Action Replay).cht, "Infinite Time (Alternate)" (also in the Brazil file):
# RAM $CE65 is the tick counter of the clock; held at $59 the clock stops
poke "Infinite time"
ar 00CE-6559
endpoke

# RoboCop 3 (Europe, Brazil).cht, "Infinite Bullets (1st Digit)" and "Infinite Bullets (2nd & 3rd
# Digits)" (also in the Action Replay file): RAM $CEA0 and $CE9F are the digits of the gun's
# ammunition; both held at 9 the count stays 999. The two work only together
poke "Infinite bullets"
ar 00CE-A009
ar 00CE-9F99
endpoke

# RoboCop 3 (Europe, Brazil).cht, "Infinite Ammo 3-way shot" (also in the Action Replay file):
# RAM $CEA1 is the low two digits of the ammunition of the 3-way shot
poke "Infinite 3-way ammo"
ar 00CE-A199
endpoke

# RoboCop 3 (Europe, Brazil).cht, "Infinite Ammo Laser" (also in the Action Replay file):
# RAM $CEA3 is the low two digits of the ammunition of the laser
poke "Infinite laser ammo"
ar 00CE-A399
endpoke

# RoboCop 3 (Europe, Brazil).cht, "Infinite Ammo Flamethrower" (also in the Action Replay file):
# RAM $CEA5 is the low two digits of the ammunition of the flamethrower
poke "Infinite flame ammo"
ar 00CE-A599
endpoke

# RoboCop 3 (Europe, Brazil).cht, "Infinite Ammo Missile Launcher" (also in the Action Replay
# file): RAM $CEA7 is the low two digits of the ammunition of the missile launcher
poke "Infinite missile ammo"
ar 00CE-A799
endpoke

# RoboCop 3 (Europe, Brazil).cht, "Have All Weapons" (also in the Action Replay file): RAM $CDF7
# is the bit mask of the owned weapons; the weapon change is button 2 with Down held
poke "All weapons"
ar 00CD-F71F
endpoke
