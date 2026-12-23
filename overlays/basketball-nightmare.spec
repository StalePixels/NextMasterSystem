# Basketball Nightmare (Europe, Brazil) (En), CRC32 0DF8597F, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from sitescan output with the 60 s reference I/O log and these
# entry points (sitescan --entry), which the scanner does not find:
# - the game state table at $003B, read by the main loop at $00CF through ($C025): $46CE,
#   $3EFB, $48C5, $00FE, $4DDE, $7F2B, $4FC1;
# - the calls and jumps into slot 1 from bank 0 ($4931, $454E, $4CCA, $4906, $4929, $403B,
#   $4002, $4099, $42F9, $4A4D, $4A66, $4533, $4526, $4A54, $49EF, $49F9, $4BFC), as bank 1:
#   slot 1 holds bank 1 except inside the graphics loads ($0F33-$0F5C, $3558-$35A9 and the
#   like), which switch it to banks 7 and 9 and put bank 1 back. State 5 ($7F2B) puts bank 2
#   in slot 1 and jumps to $4000; that code ends with JP $008B.
# Decisions:
# - RST $28 is free ($0023-$0037 hold $FF, and the game uses no RST but $38), so $28 is the
#   io vector.
# - $0014/$0016 is a CPU delay loop (B units of 13,107 DEC BC passes). It times the logo, the
#   title, the menus, the screens between them and the dunk scene, and on the Next it ran
#   about 7.5 times too fast. Page 0 dly waits the Master System's time in the Next's lines.
# - The dunk scene times its steps with a second CPU delay loop, LD HL,$3000 and DEC HL
#   to 0 at $35BD and $3713 (294,922 Z80 cycles). Page 0 dlyl waits its time in lines.
# - Play (state 3, $00FE) runs one step a pass and waits at $0116 for the frame interrupt to
#   send the step's sprites. A Master System needs 2 PAL frames for a play step (the logic is
#   105,600-112,500 Z80 cycles); the Next needs one, so play ran twice as fast. Page 0 hold
#   times each step on the Next and holds it for the Master System's frames. It counts the
#   frames in a 16-bit count of its own at $DF00, which a code cave at $002B adds one to in
#   each frame interrupt ($0292). $C02A, which the interrupt also adds one to, is the random
#   number state ($08D8 rewrites it), so it is not a frame count. No instruction in banks 0-3
#   names an address in $DC00-$DFDE but the stack's $DFDF, and in four 200 s reference runs from
#   power-on (two of them in single play) the game reads and writes none of $D0CC-$DFA4.
# - The reset button (port $DD bit 4, $029D in the frame interrupt) jumps to $0000.
name Basketball Nightmare
cart 0DF8597F
hz 50		; No-Intro regions Europe, Brazil
vector 28 io
asm 00001 2   ; IM 1 -> IM 2
    im 2
endasm
asm 0008C 2   ; IM 1 -> IM 2
    im 2
endasm
site 00256   ; IN A,($BF)
site 0029D   ; IN A,($DD)
site 002E7   ; OUT ($BF),A
site 002EE   ; OUT ($BF),A
site 00300   ; IN A,($BE)
site 0031A   ; OUT ($BE),A
site 0032D   ; OUT ($BE),A
site 0033F   ; OUT ($BF),A
site 00343   ; OUT ($BF),A
site 00350   ; OUT ($BF),A
site 00354   ; OUT ($BF),A
site 00372   ; OUT ($BF),A
site 00376   ; OUT ($BF),A
site 003A1   ; OUT ($BF),A
site 003A6   ; OUT ($BF),A
site 003DE   ; OTIR
site 003E1   ; OUTI
site 003E3   ; OUTI
site 003E5   ; OUTI
site 003E7   ; OUTI
site 003E9   ; OUTI
site 003EB   ; OUTI
site 003ED   ; OUTI
site 003EF   ; OUTI
site 003F1   ; OUTI
site 003F3   ; OUTI
site 003F5   ; OUTI
site 003F7   ; OUTI
site 003F9   ; OUTI
site 003FB   ; OUTI
site 003FD   ; OUTI
site 003FF   ; OUTI
site 00401   ; OUTI
site 00403   ; OUTI
site 00405   ; OUTI
site 00407   ; OUTI
site 00409   ; OUTI
site 0040B   ; OUTI
site 0040D   ; OUTI
site 0040F   ; OUTI
site 00411   ; OUTI
site 00413   ; OUTI
site 00415   ; OUTI
site 00417   ; OUTI
site 00419   ; OUTI
site 0041B   ; OUTI
site 0041D   ; OUTI
site 0041F   ; OUTI
site 00421   ; OUTI
site 00423   ; OUTI
site 00425   ; OUTI
site 00427   ; OUTI
site 00429   ; OUTI
site 0042B   ; OUTI
site 0042D   ; OUTI
site 0042F   ; OUTI
site 00431   ; OUTI
site 00433   ; OUTI
site 00435   ; OUTI
site 00437   ; OUTI
site 00439   ; OUTI
site 0043B   ; OUTI
site 0043D   ; OUTI
site 0043F   ; OUTI
site 00441   ; OUTI
site 00443   ; OUTI
site 00445   ; OUTI
site 00447   ; OUTI
site 00449   ; OUTI
site 0044B   ; OUTI
site 0044D   ; OUTI
site 0044F   ; OUTI
site 00451   ; OUTI
site 00453   ; OUTI
site 00455   ; OUTI
site 00457   ; OUTI
site 00459   ; OUTI
site 0045B   ; OUTI
site 0045D   ; OUTI
site 0045F   ; OUTI
site 00461   ; OUTI
site 00463   ; OUTI
site 00465   ; OUTI
site 00467   ; OUTI
site 00469   ; OUTI
site 0046B   ; OUTI
site 0046D   ; OUTI
site 0046F   ; OUTI
site 00471   ; OUTI
site 00473   ; OUTI
site 00475   ; OUTI
site 00477   ; OUTI
site 00479   ; OUTI
site 0047B   ; OUTI
site 0047D   ; OUTI
site 0047F   ; OUTI
site 00481   ; OUTI
site 00483   ; OUTI
site 00485   ; OUTI
site 00487   ; OUTI
site 00489   ; OUTI
site 0048B   ; OUTI
site 0048D   ; OUTI
site 0048F   ; OUTI
site 00491   ; OUTI
site 00493   ; OUTI
site 00495   ; OUTI
site 00497   ; OUTI
site 00499   ; OUTI
site 0049B   ; OUTI
site 0049D   ; OUTI
site 0049F   ; OUTI
site 004A1   ; OUTI
site 004A3   ; OUTI
site 004A5   ; OUTI
site 004A7   ; OUTI
site 004A9   ; OUTI
site 004AB   ; OUTI
site 004AD   ; OUTI
site 004AF   ; OUTI
site 004B1   ; OUTI
site 004B3   ; OUTI
site 004B5   ; OUTI
site 004B7   ; OUTI
site 004B9   ; OUTI
site 004BB   ; OUTI
site 004BD   ; OUTI
site 004BF   ; OUTI
site 004C1   ; OUTI
site 004C3   ; OUTI
site 004C5   ; OUTI
site 004C7   ; OUTI
site 004C9   ; OUTI
site 004CB   ; OUTI
site 004CD   ; OUTI
site 004CF   ; OUTI
site 004D1   ; OUTI
site 004D3   ; OUTI
site 004D5   ; OUTI
site 004D7   ; OUTI
site 004D9   ; OUTI
site 004DB   ; OUTI
site 004DD   ; OUTI
site 004DF   ; OUTI
site 00500   ; OUTI
site 00512   ; OUT ($BE),A
site 00518   ; IN A,($DC)
site 0051E   ; IN A,($DD)
site 005A2   ; OUT ($BF),A
site 005A6   ; OUT ($BF),A
site 005AC   ; OUT ($BE),A
site 0088E   ; OUT ($3F),A
site 00890   ; IN A,($DD)
site 0089A   ; OUT ($3F),A
site 0089C   ; IN A,($DD)
site 008A4   ; OUT ($3F),A
site 00E79   ; OUTI
site 00E7D   ; OUTI
site 01003   ; OUTI
site 01045   ; OUTI
site 01056   ; OUTI
site 036EF   ; OUT (C),A
site 036F4   ; OUT (C),A
site 03794   ; OUT (C),D
site 037D9   ; OUT (C),A
site 037DE   ; OUT (C),A
site 039DE   ; OUT (C),A
site 039EE   ; OUT (C),A
site 03A11   ; OUT (C),A
site 03A1D   ; OUT (C),A
site 045FB   ; OUT ($BE),A
site 04603   ; OUT ($BE),A
site 04613   ; OUT ($BE),A
site 0461B   ; OUT ($BE),A
site 048B0   ; OUTI
site 048B7   ; OUT (C),A
site 081D4   ; OUT (C),A
site 081DB   ; OUT (C),A
site 0C12D   ; OUT ($F0),A
site 0C136   ; OUT ($F1),A
site 0C14E   ; OUT ($7F),A
site 0C15E   ; OUT (C),D
site 0C164   ; OUT ($F1),A
site 0C186   ; OUT ($7F),A
site 0C18A   ; OUT ($7F),A
site 0C1B7   ; OTIR
site 0C1C5   ; OTIR
site 0C1CF   ; OUT ($F0),A
site 0C1D5   ; OUT ($F1),A
site 0C1E1   ; OUTI
site 0C1E7   ; OUTI
site 0C241   ; OUT ($7F),A
site 0C245   ; OUT ($7F),A
site 0C2DD   ; OUT ($7F),A
site 0C2E1   ; OUT ($7F),A
site 0C311   ; OUT ($7F),A
site 0C315   ; OUT ($7F),A
site 0C319   ; OUT ($7F),A
site 0C31C   ; OUT ($7F),A
site 0C382   ; OUT ($F0),A
site 0C389   ; OUT ($F1),A
site 0C391   ; OUT ($F0),A
site 0C397   ; OUT ($F1),A
site 0C498   ; OUT ($F0),A
site 0C4A2   ; OUT (C),L
site 0C4AB   ; OUT ($F0),A
site 0C4C6   ; OUT (C),H
site 0C4CE   ; OUT ($F0),A
site 0C4DC   ; OUT ($F1),A
site 0C4E8   ; OUT ($F0),A
site 0C4F1   ; OUT ($F1),A
site 0C6BD   ; OUT ($F0),A
site 0C6C6   ; OUT (C),A
site 0C6CB   ; OUT ($F0),A
site 0C6D1   ; OUTI
site 0C742   ; OUT ($7F),A
site 0C80F   ; OUT ($7F),A
site 0C836   ; OUT ($7F),A
site 0C83B   ; OUT ($7F),A
site 0C867   ; OUT ($F0),A
site 0C875   ; OUT ($F1),A
site 0C883   ; OUT ($F0),A
site 0C91A   ; OUTI
site 0C91C   ; OUTI
site 0C91E   ; OUTI
site 0C920   ; OUTI
site 0C922   ; OUTI
site 0C924   ; OUTI
site 0C926   ; OUTI
site 0C928   ; OUTI
site 0C92A   ; OUTI
site 0C92C   ; OUTI
site 0C92E   ; OUTI
site 0C938   ; OUT (C),D
site 0C93E   ; OUT ($F1),A
site 0C97D   ; OUT ($7F),A
site 0C9D3   ; OUT ($7F),A
site 0CA12   ; OUT ($7F),A
site 0CA74   ; OUT ($7F),A
site 0CA94   ; OUT ($7F),A
site 0CAE0   ; OUT ($7F),A
site 0CAEA   ; OUT ($7F),A
site 0CB32   ; OUT ($7F),A
asm 00016 5    ; PUSH BC; LD BC,$3333; DEC BC: the delay loop $0014/$0016 (B units), through page 0 (dly)
    rst $28
    db far_io, pg_dly, ent_dly
    ret
endasm
asm 0002B 12   ; free bytes ($FF) after the io vector: the frame count for page 0 hold, then XOR A; LD ($C026),A
    ld hl,($DF00)
    inc hl
    ld ($DF00),hl
    xor a
    ld ($C026),a
    ret
endasm
asm 00292 4    ; XOR A; LD ($C026),A in the frame interrupt (HL is loaded after it), through the cave at $002B
    call $002B
endasm
asm 00116 8    ; the play step's wait for the frame interrupt ($C026 = 0), through page 0 (hold)
    rst $28
    db far_io, pg_hold, ent_hold
    jr nc,$0116
    ret
    nop
endasm
asm 035BD 9    ; LD HL,$3000; DEC HL; LD A,L; OR H; JP NZ: the dunk scene's step delay, through page 0 (dlyl)
    rst $28
    db far_io, pg_dly, ent_dlyl
    ld hl,0
    xor a
    nop
endasm
asm 03713 9    ; LD HL,$3000; DEC HL; LD A,L; OR H; JP NZ: the dunk scene's step delay, through page 0 (dlyl)
    rst $28
    db far_io, pg_dly, ent_dlyl
    ld hl,0
    xor a
    nop
endasm
mapldk 00006   # LD HL,$FFFC; LD (HL),$80
maphl 0000C   # LD (HL),$00, HL = $FFFD
maphl 0000F   # LD (HL),$01, HL = $FFFE
mapst 00049   ; LD ($FFFE),A
mapldk 00091   # LD HL,$FFFC; LD (HL),$80
maphl 00097   # LD (HL),$00, HL = $FFFD
maphl 0009A   # LD (HL),$01, HL = $FFFE
mapst 00288   ; LD ($FFFF),A
mapst 0028F   ; LD ($FFFF),A
mapst 008B3   ; LD ($FFFE),A
mapst 008B7   ; LD ($FFFF),A
mapsthl 008BF   ; LD ($FFFE),HL
mapst 00F15   ; LD ($FFFF),A
mapst 00F33   ; LD ($FFFE),A
mapst 00F37   ; LD ($FFFF),A
mapst 00F3F   ; LD ($FFFE),A
mapst 00F50   ; LD ($FFFE),A
mapst 00F54   ; LD ($FFFF),A
mapst 00F5C   ; LD ($FFFE),A
mapst 00F7A   ; LD ($FFFF),A
mapst 0107F   ; LD ($FFFF),A
mapst 0109C   ; LD ($FFFE),A
mapst 010AC   ; LD ($FFFE),A
mapst 010B0   ; LD ($FFFF),A
mapst 010B8   ; LD ($FFFE),A
mapst 010D5   ; LD ($FFFE),A
mapst 010DA   ; LD ($FFFF),A
mapst 03560   ; LD ($FFFF),A
mapst 0357D   ; LD ($FFFE),A
mapst 03581   ; LD ($FFFF),A
mapsthl 0358A   ; LD ($FFFE),HL
mapst 0359B   ; LD ($FFFE),A
mapst 035A0   ; LD ($FFFF),A
mapsthl 035A9   ; LD ($FFFE),HL
mapst 0367B   ; LD ($FFFF),A
mapst 0369D   ; LD ($FFFF),A
mapst 036A1   ; LD ($FFFE),A
mapsthl 036AA   ; LD ($FFFE),HL
mapst 036BB   ; LD ($FFFE),A
mapst 036BF   ; LD ($FFFF),A
mapsthl 036C8   ; LD ($FFFE),HL
mapst 036D3   ; LD ($FFFF),A
mapsthl 03726   ; LD ($FFFE),HL
mapst 03758   ; LD ($FFFF),A
mapst 037A8   ; LD ($FFFE),A
mapst 037AC   ; LD ($FFFF),A
mapsthl 037B5   ; LD ($FFFE),HL
mapst 037BA   ; LD ($FFFF),A
mapst 040AE   ; LD ($FFFF),A
mapst 0430E   ; LD ($FFFF),A
mapst 04419   ; LD ($FFFF),A
mapst 0442A   ; LD ($FFFF),A
mapst 0443B   ; LD ($FFFF),A
mapst 0444C   ; LD ($FFFF),A
mapst 0479D   ; LD ($FFFF),A
mapst 047F5   ; LD ($FFFF),A
mapst 04806   ; LD ($FFFF),A
mapst 07F2D   ; LD ($FFFE),A
mapst 08083   ; LD ($FFFF),A
mapst 0809D   ; LD ($FFFF),A
mapsthl 080A6   ; LD ($FFFE),HL
mapst 080B7   ; LD ($FFFF),A
mapst 08177   ; LD ($FFFF),A
mapst 081B8   ; LD ($FFFF),A
mapst 083A0   ; LD ($FFFF),A
mapst 08C92   ; LD ($FFFF),A
mapst 08CA3   ; LD ($FFFF),A
mapst 08CB4   ; LD ($FFFF),A
mapst 08CE3   ; LD ($FFFF),A
# Mapper stores found by the byte scan in bytes no path reached:
page 0 dly hold dlyl
fcount  equ $DF00               ; the frame count, which the cave at $002B adds one to
; RDLINE: HL = the beam's line, read until the high part reads the same twice. Changes A, BC.
        MACRO RDLINE
        ld bc,$243B
7:      ld a,$1E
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
        cp h
        jr nz,7B
        ld a,h
        and 1
        ld h,a
        ENDM
; FRAME: d_lpf = the Next's lines a frame (311 at 50 Hz, 264 at 60 Hz, NextReg $05 bit 2),
; d_unit = the delay unit in those lines, h_fstep = a Master System frame in 1/16 lines of
; play logic. Changes A, BC, HL.
        MACRO FRAME
        ld bc,$243B
        ld a,$05
        out (c),a
        inc b
        in a,(c)
        bit 2,a
        ld hl,311
        ld (d_lpf),hl
        ld hl,1588
        ld (d_unit),hl
        ld hl,2061
        ld (h_fstep),hl
        jr z,8F
        ld hl,264
        ld (d_lpf),hl
        ld hl,1632
        ld (d_unit),hl
        ld hl,1725
        ld (h_fstep),hl
8:
        ENDM
; IEOFF: d_ien = 1 when interrupts were on at the call, then interrupts off. Changes A, F.
        MACRO IEOFF
        ld a,i                  ; P/V = IFF2; read twice, as an interrupt in LD A,I clears it
        jp pe,9F
        ld a,i
9:      di
        ld a,0
        jp po,10F
        inc a
10:     ld (d_ien),a
        ENDM
; dly: the delay loop at $0016, B units (0 is 256). A unit is the loop's 340,821 Z80 cycles
; (13,107 passes of DEC BC; LD A,B; OR C; JR NZ, 26 cycles, and the outer loop's PUSH, LD, POP
; and DJNZ). On a Master System the frame interrupt takes its time out of the loop: on the
; reference the interrupt runs 4,600 cycles a frame on average, so a unit lasts 340821 /
; (71364 - 4600) = 5.1 PAL frames, 1,588 of the Next's lines at 50 Hz (311 a frame), and
; 340821 / (59736 - 4600) = 6.18 NTSC frames, 1,632 lines at 60 Hz (264 a frame). The entry
; owes that many lines a unit and takes off the lines that pass on the beam (NextRegs $1E
; and $1F), so the wait counts from the call, and interrupts taken in it count, as in the
; loop. It waits on the game's stack with no stack use of its own, and lets interrupts in
; only if they were on at the call. Returns as the loop does: A = 0, B = 0, Z set; C, DE
; and HL kept.
dly:    ld (d_hl),hl
        ld (d_bc),bc
        ld (d_de),de
        IEOFF
        FRAME
        ld a,(d_bc+1)           ; B units
        ld (d_left),a
        xor a
        ld (d_bc+1),a           ; B = 0 on return
.go:    ld hl,0
        ld (d_owed),hl
        RDLINE
        ld (d_prev),hl
.unit:  ld hl,(d_owed)
        ld bc,(d_unit)
        add hl,bc
        ld (d_owed),hl
.wait:  ld a,(d_ien)
        or a
        jr z,.rd
        ei
        nop
        di
.rd:    RDLINE
        ld bc,(d_prev)
        ld (d_prev),hl
        or a
        sbc hl,bc               ; the lines since the last read
        jr nc,.pass
        ld bc,(d_lpf)
        add hl,bc
.pass:  ex de,hl
        ld hl,(d_owed)
        or a
        sbc hl,de
        ld (d_owed),hl
        jr z,.next
        bit 7,h
        jr z,.wait              ; still owed
.next:  ld hl,d_left
        dec (hl)
        jr nz,.unit
        ld de,(d_de)
        ld hl,(d_hl)
        ld bc,(d_bc)
        ld a,(d_ien)
        or a
        ld a,0
        jr z,.off
        cp a
        ei
        ret
.off:   cp a
        ret
; dlyl: the dunk scene's step delay at $35BD and $3713, LD HL,$3000 then 12,288 passes of
; DEC HL; LD A,L; OR H; JP NZ (24 cycles): 294,922 Z80 cycles. With the frame interrupt's
; mean 4,600 cycles a frame taken out, as in dly, that is 294922 / (71364 - 4600) = 4.42 PAL
; frames, 1,374 lines at 50 Hz, and 294922 / (59736 - 4600) = 5.35 NTSC frames, 1,412 lines
; at 60 Hz: one unit of dly's wait with that unit. Returns A = 0, Z set; BC, DE and HL kept
; (the site sets HL = 0 after the call, as the loop leaves it).
dlyl:   ld (d_hl),hl
        ld (d_bc),bc
        ld (d_de),de
        IEOFF
        FRAME
        ld hl,1374
        ld a,(d_lpf)
        cp 311 & $FF
        jr z,1f
        ld hl,1412
1:      ld (d_unit),hl
        ld a,1
        ld (d_left),a
        jp dly.go
; hold: at $0116, the wait at the end of each play step (state 3, $00FE) for the frame
; interrupt that sends the step's sprites ($C026 = 0). On the reference a play step's logic
; is 100,000-112,500 Z80 cycles (up to 150,000 in the opening court view), and with the frame
; interrupt before it (about 6,000 cycles, the sprite upload included) every such step takes
; 2 PAL frames (71,364 cycles each), some in the opening view 3. The Next runs the same logic
; in 73-260 of its lines, so it played up to twice as fast. Its lines do not follow the
; Master System's cycles closely (the opening view's light steps take 85 lines for 107,000
; cycles, play steps 194 lines for the same), so the entry holds every timed step for 2
; frames at least, and for more when its lines, at 554 Master System cycles a line (play
; steps paired with the reference: 107,500 cycles against 194 lines), come to more: a frame
; for each 71,364 cycles (59,736 at 60 Hz) of the 6,000 + the step's cycles, and one more.
; It times the step from the wait's exit to its next entry, in lines with the frames between
; them. It counts the frames in fcount, the 16-bit count at $DF00 that the cave at $002B adds
; one to in each frame interrupt. A step of 12 frames or more is not held: the game was away
; from this wait (a screen change, the dunk scene, a pause), and so is the first step ever.
; The dunk scene's steps do not use this wait. Returns carry set when the game may go on, with
; A = 0 as the loop leaves it; BC, DE and HL kept. No stack use; interrupts as at the call.
hold:   ld (d_hl),hl
        ld (d_bc),bc
        ld (d_de),de
        IEOFF
        ld a,(h_act)
        or a
        jp nz,.check
        inc a                   ; the first call of this wait: the step's logic ends here
        ld (h_act),a
        xor a
        ld (h_n),a              ; no step timed yet: no hold
        ld a,(h_have)
        or a
        jp z,.check
        FRAME
        RDLINE
        ld de,(h_line0)
        or a
        sbc hl,de
        jr nc,1f
        ld de,(d_lpf)
        add hl,de
1:      ld (h_l16),hl           ; lines since the step's start, modulo the frame
        ld hl,(fcount)
        ld de,(h_s0)
        or a
        sbc hl,de               ; HL = frames since the start
        ld a,h
        or a
        jp nz,.check            ; 12 frames or more: the game was away from this wait,
        ld a,l                  ; and the step is not held
        cp 12
        jp nc,.check
        ld hl,(h_l16)
        ld de,(d_lpf)
3:      cp 2                    ; a frame of lines for each frame event after the first
        jr c,4f
        add hl,de
        dec a
        jr 3b
4:      add hl,hl               ; lines x 16
        add hl,hl
        add hl,hl
        add hl,hl
        ld (h_l16),hl
        ld hl,(h_fstep)
        ld bc,-173              ; 6,000 cycles before the step, in 1/16 lines
        add hl,bc               ; HL = the end of the step's first frame
        ld de,(h_fstep)
        add hl,de               ; and of its second: a timed step takes 2 frames at least
        ld a,2
5:      ld (h_n),a
        ex de,hl
        ld hl,(h_l16)
        or a
        sbc hl,de
        jp c,.check             ; the step ends in this frame
        ld hl,(h_fstep)
        add hl,de               ; the end of the next frame
        ld a,(h_n)
        inc a
        cp 30
        jr c,5b
        ld (h_n),a
.check: xor a
        ld (h_rdy),a
        ld a,($C026)
        or a
        jr nz,.ret
        ld hl,(fcount)
        ld de,(h_s0)
        or a
        sbc hl,de               ; frames since the start
        ld a,h
        or a
        jr nz,.go
        ld a,l
        ld hl,h_n
        cp (hl)
        jr c,.ret
.go:    xor a                   ; ready: the next step starts now
        ld (h_act),a
        inc a
        ld (h_have),a
        ld (h_rdy),a
        ld hl,(fcount)
        ld (h_s0),hl
        RDLINE
        ld (h_line0),hl
.ret:   ld de,(d_de)
        ld hl,(d_hl)
        ld bc,(d_bc)
        ld a,(d_ien)
        or a
        jr z,.off
        ld a,(h_rdy)
        rra                     ; carry = ready
        ld a,0
        ei
        ret
.off:   ld a,(h_rdy)
        rra
        ld a,0
        ret
d_hl:    dw 0
d_bc:    dw 0
d_de:    dw 0
d_owed:  dw 0
d_prev:  dw 0
d_lpf:   dw 311
d_unit:  dw 1588
d_ien:   db 0
d_left:  db 0
h_fstep: dw 2061
h_line0: dw 0
h_l16:   dw 0
h_s0:    dw 0
h_n:     db 0
h_act:   db 0
h_have:  db 0
h_rdy:   db 0
endpage

# Basketball Nightmare (Europe, Brazil).cht, "P1/CPU Has High Score": RAM $C032 is the
# player 1 score on the top bar; held at $FF the bar reads 255
poke "Player score 255"
ar 00C0-32FF
endpoke

# Basketball Nightmare (Europe, Brazil).cht, "P2/CPU's Team Never Scores": RAM $C033 is
# the opponent's score; held at 0 the opponent's baskets are not counted
poke "Opponent never scores"
ar 00C0-3300
endpoke

# Basketball Nightmare (Europe, Brazil).cht, "Round Number Modifier": RAM $C034 is the
# round, counted from 0; the round map shows the value plus 1 (the cheat file gives 0-5)
poke "Start round"
ar 00C0-34??
endpoke
