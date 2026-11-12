# World Class Leaderboard (Europe, Brazil) (En), CRC32 C9A449B7, 256K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output with extra entry points, then decided
# by hand.
#
# Decisions:
# - The io vector is $28 ($0028-$002A hold $FF). The game uses no RST but the RST $20 bytes
#   of its PSG sequences, which are data.
# - Slot 1 holds bank 1 except inside the speech player $1530, which puts bank N+9 in
#   slot 1 and N+10 in slot 2 with interrupts off and writes the old pair back with
#   LD ($FFFE),HL at $156E. The 27 routines that bank 0 calls in slot 1 are bank 1 code;
#   their sites come from a scan with them as entry points in bank 1.
# - $0AC8 (the pause loop), $1BB2 (one CRAM write), $1B6E (a VRAM dump into cart RAM that
#   ends in JR $) and $22A3 (sound stop) are code that nothing in the cart names. Their
#   sites are patched all the same.
# - The interrupt handler at $0038 counts frames ($D174) at the frame interrupt and runs
#   the PSG sequence player $2266 at a line interrupt; $0066 is the Pause handler.
# - $0633 tells 50 Hz from 60 Hz by counting loop passes between two frame interrupts, and
#   repeats until the count is $0800-$0CFF; at 28 MHz it never is. The block at $063A
#   gives the 50 Hz result.
# - The speech player's sample loop runs in page 0, which keeps a Master System's time
#   for each sample and plays the sum of the three channels through the Next's DACs.
# - The golfer's pose (sprite tiles 300-319) is written by $6B53 for each step of the
#   swing; page 0 writes the whole pose with one jt_vwrite call, so no frame shows parts
#   of two poses.
# - The demo recorder at $08AE writes the pad into bank 14 (cart ROM) when $D17B AND $7F
#   is 2 or more; the game sets $D17B only to 0, 1 and $80, so the store stays as it is.
name World Class Leaderboard
cart C9A449B7
hz 50		; No-Intro regions Europe, Brazil

vector 28 io
asm 00001 2   ; IM 1 -> IM 2
    im 2
endasm
asm 0063A 5   ; the 50/60 Hz test: $D175 = 0, a 50 Hz console (the sound driver at $7C91 reads it)
    xor a
    ld ($D175),a
    ret
endasm
asm 0158B 43  ; the speech player's sample loop: page 0 plays it
    rst $28
    db far_io, pg_speech, ent_speech
    jp $15B6
endasm
asm 06B59 48  ; the tile loop of $6B53 (the golfer's pose): page 0 writes it
    rst $28
    db far_io, pg_golfer, ent_golfer
    ei
    ret
endasm
site 0000D   ; OUT ($3E),A
site 00011   ; OUT ($3F),A
site 00039   ; IN A,($BF)
site 00502   ; IN A,($DC)
site 005EE   ; IN A,($DD)
site 0060A   ; IN A,($DC)
site 00896   ; OUT ($3F),A
site 00898   ; IN A,($DC)
site 008C2   ; IN A,($DC)
site 00913   ; OUT ($3F),A
site 00915   ; IN A,($DD)
site 00927   ; IN A,($DC)
site 00AE8   ; OTIR
site 00AF8   ; IN A,($DC)
site 00C93   ; OUT ($BE),A
site 00CFD   ; OUT ($BE),A
site 00DD5   ; OUT ($BE),A
site 00DDF   ; OUT ($BE),A
site 014A7   ; OUT ($BE),A
site 014AD   ; OUT ($BE),A
site 014B2   ; OUT ($BE),A
site 014B9   ; OUT ($BE),A
site 01575   ; OUT ($7F),A
site 01578   ; OUT ($7F),A
site 0157C   ; OUT ($7F),A
site 0157F   ; OUT ($7F),A
site 01583   ; OUT ($7F),A
site 01586   ; OUT ($7F),A
site 01589   ; OUT ($7F),A
site 015BD   ; OUT ($7F),A
site 015C2   ; OUT ($7F),A
site 015C7   ; OUT ($7F),A
site 01B34   ; OUT ($BF),A
site 01B3B   ; OUT ($BF),A
site 01B44   ; OUT ($BE),A
site 01B4C   ; OUT ($BE),A
site 01B58   ; OUT ($BE),A
site 01B64   ; IN A,($BE)
site 01B86   ; OUT ($BF),A
site 01B8F   ; OUT ($BF),A
site 01B99   ; OUT ($BF),A
site 01BA1   ; OUT ($BF),A
site 01BAB   ; OUT ($BE),A
site 01BB4   ; OUT ($BF),A
site 01BB8   ; OUT ($BF),A
site 01BBC   ; OUT ($BE),A
site 01C24   ; OUT ($BE),A
site 022D8   ; OUT ($7F),A
site 02796   ; OUT ($BF),A
site 02799   ; OUT ($BF),A
site 027A2   ; IN A,($BE)
site 027AB   ; IN A,($BE)
site 027B7   ; OUT ($BF),A
site 027BA   ; OUT ($BF),A
site 027C2   ; IN A,($BE)
site 027F1   ; OUT ($BF),A
site 027F4   ; OUT ($BF),A
site 027FC   ; IN A,($BE)
site 02802   ; IN A,($BE)
site 02808   ; IN A,($BE)
site 0280E   ; IN A,($BE)
site 0283E   ; OUT ($BF),A
site 02841   ; OUT ($BF),A
site 02849   ; IN A,($BE)
site 0284F   ; IN A,($BE)
site 02855   ; IN A,($BE)
site 0285B   ; IN A,($BE)
site 02899   ; OUT ($BF),A
site 0289E   ; OUT ($BF),A
site 028A8   ; OUT ($BE),A
site 028E0   ; OUT ($BF),A
site 028E3   ; OUT ($BF),A
site 028EA   ; IN A,($BE)
site 028F1   ; IN A,($BE)
site 02912   ; OUT ($BF),A
site 02917   ; OUT ($BF),A
site 0291B   ; OUT ($BE),A
site 02922   ; OUT ($BE),A
site 05D35   ; OUT ($BE),A
site 05D3A   ; OUT ($BE),A
site 05D3F   ; OUT ($BE),A
site 05D44   ; OUT ($BE),A
site 05D59   ; OUT ($BE),A
site 05D8B   ; OUT ($BE),A
site 0694F   ; OUT ($BF),A
site 06953   ; OUT ($BF),A
site 0695C   ; OUTI
site 0695E   ; OUTI
site 06960   ; OUTI
site 06962   ; OUTI
site 06964   ; OUTI
site 06966   ; OUTI
site 06968   ; OUTI
site 0696A   ; OUTI
site 0696C   ; OUTI
site 0696E   ; OUTI
site 06970   ; OUTI
site 06972   ; OUTI
site 06974   ; OUTI
site 06976   ; OUTI
site 06978   ; OUTI
site 0697A   ; OUTI
site 0697C   ; OUTI
site 0697E   ; OUTI
site 06980   ; OUTI
site 06982   ; OUTI
site 06984   ; OUTI
site 06986   ; OUTI
site 06988   ; OUTI
site 0698A   ; OUTI
site 0698C   ; OUTI
site 0698E   ; OUTI
site 06990   ; OUTI
site 06992   ; OUTI
site 06994   ; OUTI
site 06996   ; OUTI
site 06998   ; OUTI
site 0699A   ; OUTI
site 0699C   ; OUTI
site 0699E   ; OUTI
site 069A0   ; OUTI
site 069A2   ; OUTI
site 069A4   ; OUTI
site 069A6   ; OUTI
site 069A8   ; OUTI
site 069AA   ; OUTI
site 069AC   ; OUTI
site 069AE   ; OUTI
site 069B0   ; OUTI
site 069B2   ; OUTI
site 069B4   ; OUTI
site 069B6   ; OUTI
site 069B8   ; OUTI
site 069BA   ; OUTI
site 069BC   ; OUTI
site 069BE   ; OUTI
site 069C0   ; OUTI
site 069C2   ; OUTI
site 069C4   ; OUTI
site 069C6   ; OUTI
site 069C8   ; OUTI
site 069CA   ; OUTI
site 069CC   ; OUTI
site 069CE   ; OUTI
site 069D0   ; OUTI
site 069D2   ; OUTI
site 069D4   ; OUTI
site 069D6   ; OUTI
site 069D8   ; OUTI
site 069DA   ; OUTI
site 069DD   ; OUT ($BF),A
site 069E0   ; OUT ($BF),A
site 069E3   ; OUTI
site 069E5   ; OUTI
site 069E7   ; OUTI
site 069E9   ; OUTI
site 069EB   ; OUTI
site 069ED   ; OUTI
site 069EF   ; OUTI
site 069F1   ; OUTI
site 069F3   ; OUTI
site 069F5   ; OUTI
site 069F7   ; OUTI
site 069F9   ; OUTI
site 069FB   ; OUTI
site 069FD   ; OUTI
site 069FF   ; OUTI
site 06A01   ; OUTI
site 06A03   ; OUTI
site 06A05   ; OUTI
site 06A07   ; OUTI
site 06A09   ; OUTI
site 06A0B   ; OUTI
site 06A0D   ; OUTI
site 06A0F   ; OUTI
site 06A11   ; OUTI
site 06A13   ; OUTI
site 06A15   ; OUTI
site 06A17   ; OUTI
site 06A19   ; OUTI
site 06A1B   ; OUTI
site 06A1D   ; OUTI
site 06A1F   ; OUTI
site 06A21   ; OUTI
site 06A23   ; OUTI
site 06A25   ; OUTI
site 06A27   ; OUTI
site 06A29   ; OUTI
site 06A2B   ; OUTI
site 06A2D   ; OUTI
site 06A2F   ; OUTI
site 06A31   ; OUTI
site 06A33   ; OUTI
site 06A35   ; OUTI
site 06A37   ; OUTI
site 06A39   ; OUTI
site 06A3B   ; OUTI
site 06A3D   ; OUTI
site 06A3F   ; OUTI
site 06A41   ; OUTI
site 06A43   ; OUTI
site 06A45   ; OUTI
site 06A47   ; OUTI
site 06A49   ; OUTI
site 06A4B   ; OUTI
site 06A4D   ; OUTI
site 06A4F   ; OUTI
site 06A51   ; OUTI
site 06A53   ; OUTI
site 06A55   ; OUTI
site 06A57   ; OUTI
site 06A59   ; OUTI
site 06A5B   ; OUTI
site 06A5D   ; OUTI
site 06A5F   ; OUTI
site 06A61   ; OUTI
site 06A63   ; OUTI
site 06A65   ; OUTI
site 06A67   ; OUTI
site 06A69   ; OUTI
site 06A6B   ; OUTI
site 06A6D   ; OUTI
site 06A6F   ; OUTI
site 06A71   ; OUTI
site 06A73   ; OUTI
site 06A75   ; OUTI
site 06A77   ; OUTI
site 06A79   ; OUTI
site 06A7B   ; OUTI
site 06A7D   ; OUTI
site 06A7F   ; OUTI
site 06A81   ; OUTI
site 06A83   ; OUTI
site 06A85   ; OUTI
site 06A87   ; OUTI
site 06A89   ; OUTI
site 06A8B   ; OUTI
site 06A8D   ; OUTI
site 06A8F   ; OUTI
site 06A91   ; OUTI
site 06A93   ; OUTI
site 06A95   ; OUTI
site 06A97   ; OUTI
site 06A99   ; OUTI
site 06A9B   ; OUTI
site 06A9D   ; OUTI
site 06A9F   ; OUTI
site 06AA1   ; OUTI
site 06AA3   ; OUTI
site 06AA5   ; OUTI
site 06AA7   ; OUTI
site 06AA9   ; OUTI
site 06AAB   ; OUTI
site 06AAD   ; OUTI
site 06AAF   ; OUTI
site 06AB1   ; OUTI
site 06AB3   ; OUTI
site 06AB5   ; OUTI
site 06AB7   ; OUTI
site 06AB9   ; OUTI
site 06ABB   ; OUTI
site 06ABD   ; OUTI
site 06ABF   ; OUTI
site 06AC1   ; OUTI
site 06AC3   ; OUTI
site 06AC5   ; OUTI
site 06AC7   ; OUTI
site 06AC9   ; OUTI
site 06ACB   ; OUTI
site 06ACD   ; OUTI
site 06ACF   ; OUTI
site 06AD1   ; OUTI
site 06AD3   ; OUTI
site 06AD5   ; OUTI
site 06AD7   ; OUTI
site 06AD9   ; OUTI
site 06ADB   ; OUTI
site 06ADD   ; OUTI
site 06ADF   ; OUTI
site 06AE1   ; OUTI
site 078D3   ; OUT ($BE),A
site 078F1   ; IN A,($BE)
site 07A2F   ; OUT ($BE),A
site 07A36   ; OUT ($BE),A
site 07CE0   ; OUT ($7F),A
site 07CFC   ; OUT ($7F),A
site 07D1B   ; OUT ($7F),A
site 07D33   ; OUT ($7F),A
site 07D40   ; OUT ($7F),A
site 07D54   ; OUT ($7F),A
site 07D63   ; OUT ($7F),A
mapldk 00013   # LD HL,$FFFD; LD (HL),$00
maphl 00019   # LD (HL),$01, HL = $FFFE
maphl 0001C   # LD (HL),$02, HL = $FFFF
mapst 008A8   ; LD ($FFFF),A
mapst 008B7   ; LD ($FFFF),A
mapst 01551   ; LD ($FFFE),A
mapst 01555   ; LD ($FFFF),A
mapsthl 0156E   ; LD ($FFFE),HL
mapst 01B71   ; LD ($FFFF),A
mapst 0227A   ; LD ($FFFF),A
mapst 02281   ; LD ($FFFF),A
mapst 0229A   ; LD ($FFFF),A
mapst 022A5   ; LD ($FFFF),A
mapst 022B5   ; LD ($FFFF),A
mapst 04365   ; LD ($FFFF),A
mapst 04B30   ; LD ($FFFF),A
mapst 05C9C   ; LD ($FFFF),A
mapst 05CCD   ; LD ($FFFF),A
mapst 05D01   ; LD ($FFFF),A
mapst 05D6C   ; LD ($FFFF),A
mapst 05D93   ; LD ($FFFF),A
mapst 05DC4   ; LD ($FFFF),A
mapst 05DF2   ; LD ($FFFF),A
mapst 05E39   ; LD ($FFFF),A

page 0 speech golfer
; speech: the sample loop $158B-$15B5 of the speech player $1530. On a Master
; System each sample is three OUTI to the PSG (the channel 0, 1 and 2 volume
; bytes of the 4-byte entry of the table at $15CD that the sample byte picks)
; and a DJNZ wait on the delay byte at $D177: 215 + 13 * delay T-states, at
; 3546895 Hz. The three channels sum to one level a sample; the AY does not
; give that sum from the same writes (the speech came out as noise), so this
; entry plays the sum through DACs A and D (NextReg $2D) from dt, which holds
; for each sample byte $80 plus the sum of the three Master System levels of
; its entry, scaled to 0-27 (sample byte 0 gives $80, the DACs' rest value,
; and byte 255 gives $9B). At that scale the speech has the Master System's
; level against the music, below 8 kHz. It
; turns the DACs on (NextReg $08 bit 3) and the AY 0 tone volumes (registers
; 8-10) to 0 for the loop, and puts NextReg $08 and DAC level $80 back after.
; The loop keeps the Master System's time in seconds at 28 MHz (7.894 Next
; cycles a T-state), so the speech has its pitch and length: 3767 Next cycles
; a sample at delay $14 (target 3750) and 4967 at $20 (target 4981), 6.253 s
; for entries 0 and 5 together, as on a PAL Master System. $1573 writes the noise volume (AY $FE) last before the loop, so
; the runtime's ay_cur is $FE at the entry and the entry selects AY $FE again
; before it returns; the volumes it writes do not reach psg_vol, and $15B6
; sets all four volumes through the runtime after the loop. Runtime internal
; used: ay_cur (fw4.asm).
; In: DE = samples (slots 1 and 2), BC = count, ($D177) = delay; interrupts
; off. Out as the loop: DE past the samples, BC = 0, A = 0, Z set, carry
; clear; HL changed (the game reloads it at $156D).
speech:
    ld (sp_cnt),bc
    ld bc,$243B
    ld a,$08
    out (c),a
    inc b
    in a,(c)
    ld (sp_nr8),a
    or $08
    out (c),a
    ld bc,$FFFD
    ld a,$FF                ; AY 0
    out (c),a
    ld a,8
sp_off:
    ld b,$FF
    out (c),a
    ld b,$BF
    ld h,0
    out (c),h
    inc a
    cp 11
    jr nz,sp_off
sp_loop:
    ld a,(de)
    inc de
    ld l,a
    ld h,high dt
    ld a,(hl)
    db $ED,$92,$2D          ; NEXTREG $2D,A
    ld a,($D177)
    ld b,a
sp_dly:                 ; 100 Next cycles a step of the delay (83 T-states and the wait states)
    ld c,4
sp_d2:
    dec c
    jr nz,sp_d2
    nop
    djnz sp_dly
    ld b,SP_PAD         ; the fixed part of a sample (15 Next cycles a step)
sp_pad:
    djnz sp_pad
    ld hl,(sp_cnt)
    dec hl
    ld (sp_cnt),hl
    ld a,h
    or l
    jp nz,sp_loop
    db $ED,$91,$2D,$80      ; NEXTREG $2D,$80
    ld bc,$243B
    ld a,$08
    out (c),a
    inc b
    ld a,(sp_nr8)
    out (c),a
    ld bc,$FFFD
    ld a,$FE
    out (c),a
    ld bc,0
    xor a
    ret
SP_PAD equ 108
sp_cnt: dw 0
sp_nr8: db 0

; golfer: the loop $6B59-$6B88 of $6B53, which writes the golfer's pose into
; sprite tiles 300-319 (VRAM $2580): ($D162) tiles, each 32 bytes from the
; pointer at IX = ($D160) + 4n, in bank 8 + (pointer bit 0) in slot 2. Through
; the runtime the 32 OUTI a tile spread a pose over the frame, and the tile
; conversion (the frame's work, or the conversion after 512 bytes) showed
; parts of two poses. golfer copies the tiles into g_buf and writes them all
; with one jt_vwrite call, with interrupts off, so the conversion sees only
; whole poses. Bank writes go through the runtime's mapper code ($13), once
; for each change of bank; slot 2 ends with the last tile's bank, as in the
; game. The cave at $6B59 does EI and RET after it ($1B82 at $6B56 turned
; interrupts on).
; In: the VRAM address is $2580 ($6B53 set it). Out as the loop: interrupts
; off, IX past the pointers, B = 0, C kept, DE = 4, HL past the last tile's
; bytes, A = its low address byte AND $E0; with ($D162) 0 or over $14,
; nothing written and A = ($D162), B = A, as the game returns.
golfer:
    di
    ld ix,($D160)
    ld a,($D162)
    ld b,a
    and a
    ret z
    cp $15
    ret nc
    ld (g_n),a
    ld a,c
    ld (g_c),a
    ld de,g_buf
    ld c,$FF                ; no bank written yet
g_tile:
    ld l,(ix+0)
    ld h,(ix+1)
    ld a,l
    and $01
    add a,$08
    cp c
    jr z,g_same
    ld c,a
    rst $28                 ; LD ($FFFF),A through the runtime
    db $13,$FF
g_same:
    ld a,l
    and $E0
    ld l,a
    ld a,c
    ld (g_bk),a
    ld a,b
    ld bc,32
    ldir
    ld b,a
    ld a,(g_bk)
    ld c,a
    inc ix
    inc ix
    inc ix
    inc ix
    djnz g_tile
    ld (g_hl),hl
    ld (g_ix),ix
    ld (g_iy),iy
    ld hl,g_buf
    ld de,$2580
    ld a,(g_n)
    ld c,a                  ; a run of 32 bytes for each tile
    ld b,32
    ld ix,32
    ld iy,32
    ld a,1                  ; the source as mapped now: g_buf in this page
    call jt_vwrite
    ld ix,(g_ix)
    ld iy,(g_iy)
    ld hl,(g_hl)
    ld de,4
    ld a,(g_c)
    ld c,a
    ld b,0
    ld a,l
    sub 32
    ret
g_n:  db 0
g_c:  db 0
g_bk: db 0
g_hl: dw 0
g_ix: dw 0
g_iy: dw 0
g_buf: ds 20*32
    align 256
dt:
    db $80,$80,$80,$80,$81,$81,$81,$81,$81,$81,$81,$82,$81,$81,$82,$82
    db $82,$82,$82,$82,$82,$82,$82,$82,$83,$83,$83,$83,$83,$83,$83,$83
    db $83,$83,$83,$84,$84,$84,$84,$84,$84,$84,$85,$85,$85,$85,$85,$85
    db $85,$85,$85,$85,$85,$85,$86,$86,$86,$86,$86,$86,$86,$86,$87,$86
    db $87,$87,$87,$87,$87,$87,$87,$87,$88,$88,$88,$88,$88,$88,$88,$88
    db $88,$88,$89,$89,$89,$89,$89,$89,$89,$89,$89,$89,$8A,$8A,$8A,$8A
    db $8A,$8A,$8A,$8A,$8A,$8A,$8B,$8B,$8B,$8B,$8B,$8B,$8B,$8B,$8C,$8B
    db $8C,$8C,$8C,$8C,$8C,$8C,$8C,$8C,$8D,$8D,$8D,$8D,$8D,$8D,$8D,$8D
    db $8D,$8D,$8D,$8E,$8E,$8E,$8E,$8E,$8E,$8E,$8E,$8F,$8F,$8F,$8F,$8F
    db $8F,$8F,$90,$90,$90,$90,$90,$90,$90,$90,$90,$90,$90,$90,$91,$91
    db $91,$91,$91,$91,$92,$92,$92,$92,$92,$92,$92,$92,$92,$92,$92,$93
    db $93,$93,$93,$93,$93,$93,$93,$94,$93,$93,$94,$94,$94,$94,$94,$94
    db $94,$94,$94,$95,$95,$95,$95,$95,$95,$95,$95,$95,$96,$96,$96,$96
    db $96,$96,$96,$96,$96,$96,$97,$97,$97,$97,$97,$97,$98,$98,$97,$98
    db $98,$98,$98,$98,$98,$98,$98,$99,$99,$99,$98,$99,$99,$99,$99,$99
    db $99,$99,$99,$9A,$9A,$9A,$9A,$9A,$9B,$9B,$9A,$9A,$9B,$9B,$9B,$9B
endpage

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# World Class Leader Board (Europe, Brazil).cht, "Always On First Shot": RAM $D362 is the
# stroke count of the hole; the code holds it at 0, so the HUD shows 0 strokes
poke "Strokes stay at zero"
ar 00D3-6200
endpoke
