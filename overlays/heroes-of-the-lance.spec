# Heroes of the Lance (Europe, Brazil) (En), CRC32 CDE13FFB, 512K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from the sitescan output with a 600 s reference I/O log, then
# decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the io vector, and the game starts at
#   $0003. The game has no RST $00 and no jump to $0000 of its own.
# - Routines that no scanned path calls, taken as entry points by hand: the colour writers
#   $047E and $04E7, the VRAM reader $049A, the map row writer $11C5 and $6446 (LD SP,($DE27);
#   JP $0906).
# - $7E9A tells PAL from NTSC: it counts passes of a 25-cycle loop over one frame (the
#   frame counter $DE9D), retries until the count is $0800-$0CFF, and sets $DE23 to 0 (PAL)
#   for $0A41 or more. Through the Next's speed the count is far over $0CFF and the test
#   retried for ever (a black screen). The count is replaced with $0B00, as on a PAL Master
#   System: $DE23 = 0.
# - In play the line handler ($0044) writes register 8 = $08 at the top of the status bar,
#   below the scrolled play area. hsplit gives the bar its own map columns; without it the
#   bar showed the play area's columns (the compass twice, the faces moved).
# - That write comes from the line 127 event (register 10 = $7F, from the register tables at
#   $0468 and $0473). Through the runtime (the status read at $0039 and two control writes)
#   it landed 2 lines late, and the bar's top lines 128-129 showed the play area's H. Lines
#   122-127 are black at any H, so both tables set register 10 to $7C: the event comes at
#   line 124 and the write lands in the black lines.
# - $0697 fills the 256 name table cells from $3C00 with $00BF (when a menu or a hero page
#   opens), two single data writes a cell, with interrupts off. Through the runtime it took
#   about 3.6 frames with interrupts off (worst frames 358% and 363%). Page 0 ntfill writes
#   the 256 cells with one jt_vwrite call.
# - $048C copies BC bytes from DE to VRAM at HL, one data write a byte (the loop $0490-$0498).
#   Screen loads copy up to 14K this way: through the runtime one call took up to about
#   1,950,000 cycles (3.4 frames). Page 0 vcopy copies with jt_vwrite, 256 bytes a call, with
#   the game's interrupt state between the calls.
# - The status bar's cells have the priority bit, so on a Master System they cover a sprite
#   that comes down into the bar (the hero falling into a pit). The priority switch drew them,
#   but cost too much: play went from a median of about 40% of the frame to about 70%, with
#   frames up to 173%. The bar is the only priority area, so page 0 frame (at $0077, the
#   frame event's count of $DE9D) clips the Next's sprites to SMS lines 0-127 while the bar
#   split is on ($DE9F not 0), and to the whole picture otherwise. The runtime writes the
#   sprite clip only at game start and on a change of register 0 bit 3 or 5, which this
#   game never makes (it always writes $36).
name Heroes of the Lance
cart CDE13FFB
hz 50		; No-Intro regions Europe, Brazil
hsplit
vector 00 io
start 0003

# Heroes of the Lance (Europe, Brazil).cht, "Infinite Health (Goldmoon)" to "(Raistlin)":
# RAM $DBB5, $DBDD, $DC05, $DC2D, $DC55, $DC7D, $DCA5 and $DCCD are the current hit points
# of the eight heroes, each held at a fixed value (Caramon, Tanis, Riverwind and Flint a few
# points under their starting value). The heroes no longer die in a fight.
poke "Infinite health"
ar 00DB-B513
ar 00DB-DD1D
ar 00DC-0520
ar 00DC-551F
ar 00DC-7D0F
ar 00DC-A51F
ar 00DC-CD26
ar 00DC-2D08
endpoke

poke 00472 7F 7C     ; register 10 in the power-on register table
poke 0047D 7F 7C     ; register 10 in the play register table
asm 07EA5 6          ; LD HL,$DE9D; LD BC,0 -> the PAL count
    ld bc,$0B00
    jp $7EB1
endasm
asm 00077 7          ; LD A,($DE9D) : INC A : LD ($DE9D),A
    rst $00
    db far_io, pg_frame, ent_frame
    nop
    nop
    nop
endasm
asm 00490 9          ; the copy loop $0490-$0498 (its site $0491)
    rst $00
    db far_io, pg_vcopy, ent_vcopy
    ret
endasm
asm 0069E 21         ; the fill loop $069E-$06B2 (its sites $06A5 and $06AC)
    rst $00
    db far_io, pg_ntfill, ent_ntfill
    jr $06B3
endasm
site 0000E   ; OUT ($3E),A
site 00039   ; IN A,($BF)
site 00046   ; OUT ($BF),A
site 0004A   ; OUT ($BF),A
site 00481   ; OUT ($BF),A
site 00485   ; OUT ($BF),A
site 00488   ; OUT ($BE),A
site 0049D   ; IN A,($BE)
site 004BE   ; OUT ($BF),A
site 004C1   ; OUT ($BF),A
site 004D0   ; OUT ($BF),A
site 004D7   ; OUT ($BF),A
site 004E0   ; OUT ($BE),A
site 004E8   ; OUT ($BF),A
site 004EF   ; OUT ($BF),A
site 004F5   ; OUT ($BE),A
site 00554   ; OUT ($3F),A
site 00556   ; IN A,($DC)
site 005F4   ; IN A,($DD)
site 00618   ; OTIR
site 0062E   ; OUT ($BF),A
site 00638   ; OUT ($BF),A
site 0064F   ; OUT ($BE),A
site 00BBB   ; OUT ($BF),A
site 00BBF   ; OUT ($BF),A
site 00BC6   ; OUT ($BE),A
site 00BCD   ; OUT ($BF),A
site 00BD1   ; OUT ($BF),A
site 00BD3   ; OTIR
site 00BD6   ; OUT ($BF),A
site 00BDA   ; OUT ($BF),A
site 00BE3   ; OUTI
site 00BE5   ; OUTI
site 00BE7   ; OUTI
site 00BE9   ; OUTI
site 00BEB   ; OUTI
site 00BED   ; OUTI
site 00BEF   ; OUTI
site 00BF1   ; OUTI
site 00BF3   ; OUTI
site 00BF5   ; OUTI
site 00BF7   ; OUTI
site 00BF9   ; OUTI
site 00BFB   ; OUTI
site 00BFD   ; OUTI
site 00BFF   ; OUTI
site 00C01   ; OUTI
site 00C03   ; OUTI
site 00C05   ; OUTI
site 00C07   ; OUTI
site 00C09   ; OUTI
site 00C0B   ; OUTI
site 00C0D   ; OUTI
site 00C0F   ; OUTI
site 00C11   ; OUTI
site 00C13   ; OUTI
site 00C15   ; OUTI
site 00C17   ; OUTI
site 00C19   ; OUTI
site 00C1B   ; OUTI
site 00C1D   ; OUTI
site 00C1F   ; OUTI
site 00C21   ; OUTI
site 00C2E   ; OUTI
site 00F5C   ; OUT ($BE),A
site 00F63   ; OUT ($BE),A
site 00F6A   ; OUT ($BE),A
site 00F71   ; OUT ($BE),A
site 00F80   ; OUT ($BE),A
site 00F87   ; OUT ($BE),A
site 00F8E   ; OUT ($BE),A
site 00F95   ; OUT ($BE),A
site 0111C   ; OUT ($BF),A
site 01123   ; OUT ($BF),A
site 0112A   ; OUT ($BE),A
site 01132   ; OUT ($BE),A
site 01143   ; OUT ($BF),A
site 0114A   ; OUT ($BF),A
site 01151   ; OUT ($BE),A
site 01159   ; OUT ($BE),A
site 01171   ; OUT ($BF),A
site 01178   ; OUT ($BF),A
site 0117F   ; OUT ($BE),A
site 01187   ; OUT ($BE),A
site 01198   ; OUT ($BF),A
site 011A0   ; OUT ($BF),A
site 011A7   ; OUT ($BE),A
site 011AF   ; OUT ($BE),A
site 0122D   ; OUT ($BF),A
site 01234   ; OUT ($BF),A
site 01247   ; OUT ($BE),A
site 0124F   ; OUT ($BE),A
site 0125C   ; OUT ($BF),A
site 01263   ; OUT ($BF),A
site 0126A   ; OUT ($BE),A
site 01272   ; OUT ($BE),A
site 0127F   ; OUT ($BF),A
site 01286   ; OUT ($BF),A
site 01298   ; OUT ($BE),A
site 012A0   ; OUT ($BE),A
site 012AF   ; OUT ($BF),A
site 012B6   ; OUT ($BF),A
site 012BD   ; OUT ($BE),A
site 012C5   ; OUT ($BE),A
site 012D2   ; OUT ($BF),A
site 012D9   ; OUT ($BF),A
site 02EBC   ; OUT (C),L
site 02EC1   ; OUT ($BF),A
site 02ED4   ; OUT (C),L
site 02ED9   ; OUT ($BF),A
site 02EFF   ; OUTI
site 02F10   ; OUT ($BE),A
site 02F15   ; OUT ($BE),A
site 02F1A   ; OUT ($BE),A
site 02F1F   ; OUT ($BE),A
site 02F24   ; OUT ($BE),A
site 02F29   ; OUT ($BE),A
site 02F2E   ; OUT ($BE),A
site 02F33   ; OUT ($BE),A
site 02F38   ; OUT ($BE),A
site 02F3D   ; OUT ($BE),A
site 02F42   ; OUT ($BE),A
site 02F47   ; OUT ($BE),A
site 02F4C   ; OUT ($BE),A
site 02F51   ; OUT ($BE),A
site 02F56   ; OUT ($BE),A
site 02F5B   ; OUT ($BE),A
site 02F60   ; OUT ($BE),A
site 02F65   ; OUT ($BE),A
site 02F6A   ; OUT ($BE),A
site 02F6F   ; OUT ($BE),A
site 02F74   ; OUT ($BE),A
site 02F79   ; OUT ($BE),A
site 02F7E   ; OUT ($BE),A
site 02F83   ; OUT ($BE),A
site 02F88   ; OUT ($BE),A
site 02F8D   ; OUT ($BE),A
site 02F92   ; OUT ($BE),A
site 02F97   ; OUT ($BE),A
site 02F9C   ; OUT ($BE),A
site 02FA1   ; OUT ($BE),A
site 02FA6   ; OUT ($BE),A
site 02FAB   ; OUT ($BE),A
site 02FB9   ; OUT ($BF),A
site 02FBD   ; OUT ($BF),A
site 02FC6   ; OUTI
site 02FC8   ; OUTI
site 02FCA   ; OUTI
site 02FCC   ; OUTI
site 02FCE   ; OUTI
site 02FD0   ; OUTI
site 02FD2   ; OUTI
site 02FD4   ; OUTI
site 02FD6   ; OUTI
site 02FD8   ; OUTI
site 02FDA   ; OUTI
site 02FDC   ; OUTI
site 02FDE   ; OUTI
site 02FE0   ; OUTI
site 02FE2   ; OUTI
site 02FE4   ; OUTI
site 02FE6   ; OUTI
site 02FE8   ; OUTI
site 02FEA   ; OUTI
site 02FEC   ; OUTI
site 02FEE   ; OUTI
site 02FF0   ; OUTI
site 02FF2   ; OUTI
site 02FF4   ; OUTI
site 02FF6   ; OUTI
site 02FF8   ; OUTI
site 02FFA   ; OUTI
site 02FFC   ; OUTI
site 02FFE   ; OUTI
site 03000   ; OUTI
site 03002   ; OUTI
site 03004   ; OUTI
site 03006   ; OUTI
site 03008   ; OUTI
site 0300A   ; OUTI
site 0300C   ; OUTI
site 0300E   ; OUTI
site 03010   ; OUTI
site 03012   ; OUTI
site 03014   ; OUTI
site 03016   ; OUTI
site 03018   ; OUTI
site 0301A   ; OUTI
site 0301C   ; OUTI
site 0301E   ; OUTI
site 03020   ; OUTI
site 03022   ; OUTI
site 03024   ; OUTI
site 03026   ; OUTI
site 03028   ; OUTI
site 0302A   ; OUTI
site 0302C   ; OUTI
site 0302E   ; OUTI
site 03030   ; OUTI
site 03032   ; OUTI
site 03034   ; OUTI
site 03036   ; OUTI
site 03038   ; OUTI
site 0303A   ; OUTI
site 0303C   ; OUTI
site 0303E   ; OUTI
site 03040   ; OUTI
site 03042   ; OUTI
site 03044   ; OUTI
site 03047   ; OUT ($BF),A
site 0304A   ; OUT ($BF),A
site 0304D   ; OUTI
site 0304F   ; OUTI
site 03051   ; OUTI
site 03053   ; OUTI
site 03055   ; OUTI
site 03057   ; OUTI
site 03059   ; OUTI
site 0305B   ; OUTI
site 0305D   ; OUTI
site 0305F   ; OUTI
site 03061   ; OUTI
site 03063   ; OUTI
site 03065   ; OUTI
site 03067   ; OUTI
site 03069   ; OUTI
site 0306B   ; OUTI
site 0306D   ; OUTI
site 0306F   ; OUTI
site 03071   ; OUTI
site 03073   ; OUTI
site 03075   ; OUTI
site 03077   ; OUTI
site 03079   ; OUTI
site 0307B   ; OUTI
site 0307D   ; OUTI
site 0307F   ; OUTI
site 03081   ; OUTI
site 03083   ; OUTI
site 03085   ; OUTI
site 03087   ; OUTI
site 03089   ; OUTI
site 0308B   ; OUTI
site 0308D   ; OUTI
site 0308F   ; OUTI
site 03091   ; OUTI
site 03093   ; OUTI
site 03095   ; OUTI
site 03097   ; OUTI
site 03099   ; OUTI
site 0309B   ; OUTI
site 0309D   ; OUTI
site 0309F   ; OUTI
site 030A1   ; OUTI
site 030A3   ; OUTI
site 030A5   ; OUTI
site 030A7   ; OUTI
site 030A9   ; OUTI
site 030AB   ; OUTI
site 030AD   ; OUTI
site 030AF   ; OUTI
site 030B1   ; OUTI
site 030B3   ; OUTI
site 030B5   ; OUTI
site 030B7   ; OUTI
site 030B9   ; OUTI
site 030BB   ; OUTI
site 030BD   ; OUTI
site 030BF   ; OUTI
site 030C1   ; OUTI
site 030C3   ; OUTI
site 030C5   ; OUTI
site 030C7   ; OUTI
site 030C9   ; OUTI
site 030CB   ; OUTI
site 030CD   ; OUTI
site 030CF   ; OUTI
site 030D1   ; OUTI
site 030D3   ; OUTI
site 030D5   ; OUTI
site 030D7   ; OUTI
site 030D9   ; OUTI
site 030DB   ; OUTI
site 030DD   ; OUTI
site 030DF   ; OUTI
site 030E1   ; OUTI
site 030E3   ; OUTI
site 030E5   ; OUTI
site 030E7   ; OUTI
site 030E9   ; OUTI
site 030EB   ; OUTI
site 030ED   ; OUTI
site 030EF   ; OUTI
site 030F1   ; OUTI
site 030F3   ; OUTI
site 030F5   ; OUTI
site 030F7   ; OUTI
site 030F9   ; OUTI
site 030FB   ; OUTI
site 030FD   ; OUTI
site 030FF   ; OUTI
site 03101   ; OUTI
site 03103   ; OUTI
site 03105   ; OUTI
site 03107   ; OUTI
site 03109   ; OUTI
site 0310B   ; OUTI
site 0310D   ; OUTI
site 0310F   ; OUTI
site 03111   ; OUTI
site 03113   ; OUTI
site 03115   ; OUTI
site 03117   ; OUTI
site 03119   ; OUTI
site 0311B   ; OUTI
site 0311D   ; OUTI
site 0311F   ; OUTI
site 03121   ; OUTI
site 03123   ; OUTI
site 03125   ; OUTI
site 03127   ; OUTI
site 03129   ; OUTI
site 0312B   ; OUTI
site 0312D   ; OUTI
site 0312F   ; OUTI
site 03131   ; OUTI
site 03133   ; OUTI
site 03135   ; OUTI
site 03137   ; OUTI
site 03139   ; OUTI
site 0313B   ; OUTI
site 0313D   ; OUTI
site 0313F   ; OUTI
site 03141   ; OUTI
site 03143   ; OUTI
site 03145   ; OUTI
site 03147   ; OUTI
site 03149   ; OUTI
site 0314B   ; OUTI
site 0330E   ; OUT ($BF),A
site 03311   ; OUT ($BF),A
site 03318   ; OUT ($BE),A
site 0331F   ; OUT ($BE),A
site 03400   ; OUT ($BE),A
site 03405   ; OUT ($BE),A
site 0340A   ; OUT ($BE),A
site 0340F   ; OUT ($BE),A
site 03476   ; OUT ($BE),A
site 0347D   ; OUT ($BE),A
site 03482   ; OUT ($BE),A
site 0348F   ; OUT ($BE),A
site 034A2   ; OUT ($BE),A
site 034D6   ; OUT ($BE),A
site 034DD   ; OUT ($BE),A
site 0363A   ; OUT ($BE),A
site 03641   ; OUT ($BE),A
site 05C3B   ; OUT (C),A
site 05D37   ; OUT ($BE),A
site 05EE9   ; OUT ($BE),A
site 05F23   ; IN A,($BE)
site 05F28   ; IN A,($BE)
site 05F33   ; OUT ($BE),A
site 05F3B   ; OUT ($BE),A
site 05F57   ; IN A,($BE)
site 05F72   ; OUT ($BE),A
site 05F79   ; OUT ($BE),A
site 05F82   ; OUT ($BE),A
site 05F8B   ; OUT ($BE),A
site 06AD1   ; OUT ($BE),A
site 06AEE   ; IN A,($BE)
site 06AF3   ; IN A,($BE)
site 06B00   ; OUT ($BE),A
site 06B08   ; OUT ($BE),A
site 06B51   ; OUT ($BE),A
site 06B58   ; OUT ($BE),A
site 06F2C   ; OUT ($BE),A
site 06F33   ; OUT ($BE),A
site 06F5D   ; OUT ($BE),A
site 06F64   ; OUT ($BE),A
site 07088   ; OUT ($BE),A
site 0708D   ; OUT ($BE),A
site 070A9   ; OUT ($BE),A
site 070B7   ; OUT ($BE),A
site 070E1   ; OUT ($BE),A
site 070E7   ; OUT ($BE),A
site 070ED   ; OUT ($BE),A
site 070F3   ; OUT ($BE),A
site 077E0   ; OUT ($BE),A
site 077E7   ; OUT ($BE),A
site 077EE   ; OUT ($BE),A
site 077F5   ; OUT ($BE),A
site 626AC   ; OUT ($7F),A
site 626C8   ; OUT ($7F),A
site 626E7   ; OUT ($7F),A
site 626FF   ; OUT ($7F),A
site 6270C   ; OUT ($7F),A
site 62720   ; OUT ($7F),A
site 6272F   ; OUT ($7F),A
mapst 00091   ; LD ($FFFF),A
mapst 0009C   ; LD ($FFFF),A
mapst 00229   ; LD ($FFFF),A
mapst 00232   ; LD ($FFFF),A
mapst 002DD   ; LD ($FFFF),A
mapst 00307   ; LD ($FFFF),A
mapst 0030F   ; LD ($FFFF),A
mapst 00719   ; LD ($FFFF),A
mapst 008CC   ; LD ($FFFF),A
mapst 008DE   ; LD ($FFFF),A
mapst 0090C   ; LD ($FFFF),A
mapst 00D34   ; LD ($FFFF),A
mapst 00D55   ; LD ($FFFF),A
mapst 00D7B   ; LD ($FFFF),A
mapst 00DDE   ; LD ($FFFF),A
mapst 00DF3   ; LD ($FFFF),A
mapst 00E43   ; LD ($FFFF),A
mapst 00E4C   ; LD ($FFFF),A
mapst 00E62   ; LD ($FFFF),A
mapst 00F26   ; LD ($FFFF),A
mapst 010B4   ; LD ($FFFF),A
mapst 011C8   ; LD ($FFFF),A
mapst 02CD6   ; LD ($FFFF),A
mapst 02E45   ; LD ($FFFF),A
mapst 02E58   ; LD ($FFFF),A
mapst 02EED   ; LD ($FFFF),A
mapst 0327E   ; LD ($FFFF),A
mapst 03354   ; LD ($FFFF),A
mapst 03384   ; LD ($FFFF),A
mapst 033CC   ; LD ($FFFF),A
mapst 03445   ; LD ($FFFF),A
mapst 034B7   ; LD ($FFFF),A
mapst 034F2   ; LD ($FFFF),A
mapst 03506   ; LD ($FFFF),A
mapst 035BD   ; LD ($FFFF),A
mapst 035C4   ; LD ($FFFF),A
mapst 0586E   ; LD ($FFFF),A
mapst 05878   ; LD ($FFFF),A
mapst 05C4E   ; LD ($FFFF),A
mapst 06B2B   ; LD ($FFFF),A
mapst 06F10   ; LD ($FFFF),A
mapst 06F44   ; LD ($FFFF),A
mapst 06FA6   ; LD ($FFFF),A
mapst 07119   ; LD ($FFFF),A
mapst 004AA   # LD ($FFFF),A; after LD A,$1F; 32 bytes of valid code before it
page 0 ntfill vcopy frame
    OPT --zxnext        ; NEXTREG
; ntfill: writes $BF, $00 to the 256 name table cells from $3C00 (VRAM address set by the
; CALL $04BB before it), as the loop $069E-$06B2 does, with one jt_vwrite call: 256 runs of
; the 2 bytes at cell, source step 0, VRAM step 2. Runs with interrupts off (DI at $0697),
; on its own stack. Leaves BC = 0, DE = $00BF, A = 0 and Z set, as the loop ends.
ntfill: ld (sv_sp),sp
        ld sp,stk_top
        push hl
        push ix
        push iy
        ld hl,cell
        ld de,$3C00
        ld bc,$0200     ; runs of 2 bytes, 256 runs
        ld ix,0
        ld iy,2
        ld a,1          ; the source is in this page
        call jt_vwrite
        pop iy
        pop ix
        pop hl
        ld sp,(sv_sp)
        ld bc,0
        ld de,$00BF
        xor a
        ret
; vcopy: copies BC bytes from DE to VRAM at HL (the address $048C set with CALL $04BB), as
; the loop $0490-$0498 does: 256-byte jt_vwrite calls, then the rest. The source is read as
; the game sees it. Runs on the game's stack with the game's interrupt state, so the frame
; interrupt can come between the calls, as during the game's loop. Leaves DE after the last
; byte, BC = 0, A = 0 and Z set, as the loop ends; a count of 0 copies nothing (the loop
; would copy 65,536 bytes).
vcopy:  push hl
        push ix
        push iy
        ex de,hl        ; HL = source, DE = VRAM address
        ld ix,256
        ld iy,256
vc_256: ld a,b
        or a
        jr z,vc_rest
        push bc
        ld bc,$0001     ; one run of 256 bytes
        xor a
        call jt_vwrite
        pop bc
        inc h
        inc d
        dec b
        jr vc_256
vc_rest:
        ld a,c
        or a
        jr z,vc_end
        ld b,c
        ld c,1          ; one run of the C bytes left
        xor a
        call jt_vwrite
        ld c,b
        ld b,0
        add hl,bc
vc_end: ex de,hl        ; DE = the source after the last byte
        pop iy
        pop ix
        pop hl
        ld bc,0
        xor a
        ret
; frame: the frame event's count, LD A,($DE9D) : INC A : LD ($DE9D),A, then the sprite
; clip window (NextReg $19), as clip_update in the runtime writes it: X from 17 (21 when
; register 0 bit 5 hides column 0) to 144, Y from Next line 32 (SMS line 0) to 159 (SMS line
; 127) while ($DE9F) is not 0, else to 223 (SMS line 191). Runs in the game's interrupt
; handler, with interrupts off. Leaves A as the INC A does; the handler sets A and pops AF
; after it, so F is free. Uses a stack of its own.
frame:  ld (fr_sp),sp
        ld sp,fr_top
        push bc
        ld a,(vdp_regs+0)
        and $20
        rrca
        rrca
        rrca            ; 4 or 0
        add a,17
        ld b,a
        ld c,159
        ld a,($DE9F)
        or a
        jr nz,fr_clip
        ld c,223
fr_clip:
        nextreg $1C,%00000010   ; reset the sprite clip index
        ld a,b
        nextreg $19,a
        nextreg $19,144
        nextreg $19,32
        ld a,c
        nextreg $19,a
        pop bc
        ld sp,(fr_sp)
        ld a,($DE9D)
        inc a
        ld ($DE9D),a
        ret
cell:   db $BF,$00
sv_sp:  dw 0
        ds 32
stk_top:
fr_sp:  dw 0
        ds 8
fr_top:
endpage
