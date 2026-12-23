# RoboCop Versus The Terminator (Europe, Brazil) (En), CRC32 8212B754, 512K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - RST $10-$28 are free ($FF bytes): the io vector is $10.
# - CALL $8000 at $00D5 (bank 31) is in $00B0-$00F5, which RST $30, $00B8 and the frame
#   interrupt's countdown at $010F enter. With the cart's header bytes at $7FF8 ($FF) every
#   entry returns at $00CE before the call, so the code at bank 31 $8000 (it copies 46 bytes
#   onto the stack and runs them) is left unpatched.
# - The RET at $075F ends $067D, which moves SP down for a work area and back: no task switch.
# - $25DD and $25E6 are patched: $1FA8, called at $25D1, returns.
# - RST $08 ($0127, named by the vector at $0008) has its two sites patched; only unused
#   library routines call it.
# - The I/O byte patterns in bank 0 that no path reaches are in library routines with no
#   caller (data/scan-verdicts.tsv, unused); the ones in banks 9-30 are graphics, map and PSG
#   sample data (false).
# - The frame interrupt routine writes the scroll's new name table row ($2C77, 33 cells) or
#   column ($2CF6, 26 cells, a control write pair for each cell) when the screen moves 8
#   pixels. Through the runtime's single outputs the routine ran from the frame event to
#   line 90-160 of the next picture, the once-a-frame work came in the picture, and the top
#   of the picture kept the old H scroll for a frame (21 pairs of frames in 800 frames of
#   play). Caves at $2C80 and $2CFF far-call page 0 row and col, which gather the cells and
#   write them with jt_vwrite.
# - The 32-byte tile writes at $316D (sprite tiles, an OUTI run from ROM) and $49E6 (an
#   OUT ($BE),A loop) far-call page 0 t32 and t32k, one jt_vwrite each.
name RoboCop Versus The Terminator
cart 8212B754
hz 50		; No-Intro regions Europe, Brazil
vector 10 io
asm 02461 2   ; IM 1 -> IM 2
    im 2
endasm
asm 0249E 2   ; IM 1 -> IM 2
    im 2
endasm
site 00149   ; IN A,($BF)
site 0015E   ; IN A,($BF)
site 001A1   ; OUT ($BF),A
site 001AA   ; OUT ($BF),A
site 001B3   ; OUT ($BF),A
site 001BC   ; OUT ($BF),A
site 002A7   ; IN A,($DC)
site 002D0   ; OUT ($BF),A
site 002D8   ; OUT ($BF),A
site 002E0   ; OUT ($BE),A
site 002ED   ; OUT ($BF),A
site 002F5   ; OUT ($BF),A
site 002FD   ; OUT ($BE),A
site 00302   ; OUT ($BE),A
site 003CB   ; OUT ($BF),A
site 003D4   ; OUT ($BF),A
site 003D9   ; OUT ($BF),A
site 003E2   ; OUT ($BF),A
site 00423   ; OUT ($BF),A
site 0042B   ; OUT ($BF),A
site 00434   ; OUT ($BE),A
site 00439   ; OUT ($BE),A
site 004D2   ; OUT ($BF),A
site 004D7   ; OUT ($BF),A
site 00545   ; OUT ($BE),A
site 00565   ; OUT ($BE),A
site 007B0   ; IN A,($DD)
site 007C1   ; IN A,($DD)
site 007D3   ; IN A,($DD)
site 00813   ; OUT ($BF),A
site 0081C   ; OUT ($BF),A
site 00823   ; OUT ($BF),A
site 00827   ; OUT ($BF),A
site 00830   ; OTIR
site 018DE   ; OUT ($BF),A
site 018E2   ; OUT ($BF),A
site 018EB   ; OTIR
site 0190C   ; IN A,($DD)
site 01995   ; OUT ($BF),A
site 01999   ; OUT ($BF),A
site 019A2   ; OTIR
site 019A9   ; IN A,($DD)
site 01A75   ; OUT ($BF),A
site 01A79   ; OUT ($BF),A
site 01A82   ; OTIR
site 01D9A   ; OUT ($BF),A
site 01D9E   ; OUT ($BF),A
site 01DA7   ; OTIR
site 01DAE   ; OUT ($BF),A
site 01DB2   ; OUT ($BF),A
site 01DBB   ; OTIR
site 01DFF   ; OUT ($BF),A
site 01E08   ; OUT ($BF),A
site 01E11   ; IN A,($DD)
site 01E94   ; OUT ($BF),A
site 01E9C   ; OUT ($BF),A
site 01EA0   ; OUT ($BE),A
site 01EA5   ; OUT ($BE),A
site 01FAB   ; OUT ($BF),A
site 01FB4   ; OUT ($BF),A
site 01FCB   ; OUT ($BF),A
site 01FD4   ; OUT ($BF),A
site 01FE4   ; OUT ($BF),A
site 01FE8   ; OUT ($BF),A
site 01FF1   ; OTIR
site 02018   ; OUT ($BF),A
site 02021   ; OUT ($BF),A
site 02039   ; OUT ($BF),A
site 0203D   ; OUT ($BF),A
site 02046   ; OTIR
site 0204A   ; OUT ($BF),A
site 0204E   ; OUT ($BF),A
site 02057   ; OTIR
site 0207C   ; OUT ($BF),A
site 02085   ; OUT ($BF),A
site 0209D   ; OUT ($BF),A
site 020A1   ; OUT ($BF),A
site 020AA   ; OTIR
site 020AE   ; OUT ($BF),A
site 020B2   ; OUT ($BF),A
site 020BB   ; OTIR
site 020C6   ; OUT ($BF),A
site 020CF   ; OUT ($BF),A
site 020E7   ; OUT ($BF),A
site 020EB   ; OUT ($BF),A
site 020F4   ; OTIR
site 020F8   ; OUT ($BF),A
site 020FC   ; OUT ($BF),A
site 02105   ; OTIR
site 02123   ; OUT ($BF),A
site 02127   ; OUT ($BF),A
site 02130   ; OTIR
site 0214E   ; OUT ($BF),A
site 02152   ; OUT ($BF),A
site 0215B   ; OTIR
site 02179   ; OUT ($BF),A
site 0217D   ; OUT ($BF),A
site 02186   ; OTIR
site 0218A   ; OUT ($BF),A
site 0218E   ; OUT ($BF),A
site 02197   ; OTIR
site 021B5   ; OUT ($BF),A
site 021B9   ; OUT ($BF),A
site 021C2   ; OTIR
site 021E0   ; OUT ($BF),A
site 021E4   ; OUT ($BF),A
site 021ED   ; OTIR
site 021FD   ; OUT ($BF),A
site 02201   ; OUT ($BF),A
site 0220A   ; OTIR
site 0223C   ; IN A,($DD)
site 0225E   ; IN A,($DD)
site 022E8   ; OUT ($BF),A
site 022EC   ; OUT ($BF),A
site 022F5   ; OTIR
site 024A2   ; OUT ($BF),A
site 024A6   ; OUT ($BF),A
site 024AF   ; OTIR
site 024B4   ; OUT ($BF),A
site 024BD   ; OUT ($BF),A
site 02516   ; OUT ($BF),A
site 0251F   ; OUT ($BF),A
site 02524   ; OUT ($BF),A
site 0252D   ; OUT ($BF),A
site 02532   ; OUT ($BF),A
site 0253B   ; OUT ($BF),A
site 02540   ; OUT ($BF),A
site 02549   ; OUT ($BF),A
site 0254E   ; OUT ($BF),A
site 02557   ; OUT ($BF),A
site 0255C   ; OUT ($BF),A
site 02565   ; OUT ($BF),A
site 0256A   ; OUT ($BF),A
site 02573   ; OUT ($BF),A
site 02578   ; OUT ($BF),A
site 02581   ; OUT ($BF),A
site 02586   ; OUT ($BF),A
site 0258F   ; OUT ($BF),A
site 02594   ; OUT ($BF),A
site 0259D   ; OUT ($BF),A
site 025A2   ; OUT ($BF),A
site 025AB   ; OUT ($BF),A
site 025AD   ; IN A,($BF)
site 025B2   ; OUT ($BF),A
site 025BB   ; OUT ($BF),A
site 02693   ; OUT ($BF),A
site 0269C   ; OUT ($BF),A
site 026A6   ; IN A,($DD)
site 027EE   ; OUT ($BF),A
site 027F6   ; OUT ($BF),A
site 027FE   ; OUT ($BE),A
site 02804   ; OUT ($BE),A
site 0283D   ; OUT ($BF),A
site 02841   ; OUT ($BF),A
site 0284A   ; OTIR
site 0284F   ; OUT ($BF),A
site 02858   ; OUT ($BF),A
site 02864   ; IN A,($DD)
site 02B50   ; OUT ($BF),A
site 02B58   ; OUT ($BF),A
site 02B61   ; OUT ($BE),A
site 02B9E   ; OUT ($BF),A
site 02BA7   ; OUT ($BF),A
site 02BBB   ; OUT ($BF),A
site 02BC4   ; OUT ($BF),A
site 02BCB   ; OUT ($BF),A
site 02BCF   ; OUT ($BF),A
site 02BD8   ; OTIR
site 02BDC   ; OUT ($BF),A
site 02BE0   ; OUT ($BF),A
site 02BE9   ; OTIR
site 02FFA   ; OUT ($BF),A
site 03002   ; OUT ($BF),A
asm 0316D 8          ; DI : LD BC,$20BE : OUTI : JR NZ,$3171 : EI (a sprite tile, 32 bytes from ROM)
    rst $10
    db far_io, pg_t32, ent_t32
endasm
site 00129   ; OUT ($BF),A  RST $08 ($0127, named by the vector at $0008)
site 00130   ; OUT ($BF),A
site 025DD   ; OUT ($BF),A  after CALL $1FA8, which returns
site 025E6   ; OUT ($BF),A
site 0340D   ; OUT ($BF),A
site 03415   ; OUT ($BF),A
site 03427   ; OTIR
site 04927   ; OUT ($BF),A
site 04930   ; OUT ($BF),A
site 04940   ; OUT ($BF),A
site 04944   ; OUT ($BF),A
site 0494D   ; OTIR
site 0499C   ; OUT ($BF),A
site 049A4   ; OUT ($BF),A
site 049B5   ; OUT ($BF),A
site 049BD   ; OUT ($BF),A
asm 02C80 5          ; LD A,E : DI : OUT ($BF),A : PUSH AF: the row write of $2C77 is page 0 row
    rst $10
    db far_io, pg_row, ent_row
    ret
endasm
asm 02CFF 5          ; PUSH BC : POP IX : LD B,$00: the column write of $2CF6 is page 0 col
    rst $10
    db far_io, pg_col, ent_col
    ret
endasm
asm 049E6 9          ; LD BC,$20BE : LD A,(HL) : OUT ($BE),A : INC HL : DJNZ $49E9 (a tile, 32 bytes)
    rst $10
    db far_io, pg_t32, ent_t32k
endasm
site 04D60   ; OUT ($BF),A
site 04D68   ; OUT ($BF),A
site 04D6B   ; OUT ($BE),A
site 04D70   ; OUT ($BE),A
site 04D7A   ; OUT ($BF),A
site 04D7E   ; OUT ($BF),A
site 04D87   ; OTIR
site 04D8C   ; OUT ($BF),A
site 04D95   ; OUT ($BF),A
site 04FFD   ; OUT ($BF),A
site 05006   ; OUT ($BF),A
site 06C9A   ; OUT ($BF),A
site 06CA3   ; OUT ($BF),A
site 06CB3   ; OUT ($BF),A
site 06CB7   ; OUT ($BF),A
site 06CC0   ; OTIR
site 06CDD   ; OUT ($BF),A
site 06CE1   ; OUT ($BF),A
site 06CEA   ; OTIR
site 58006   ; OUT ($7F),A
site 58009   ; OUT ($7F),A
site 5800F   ; OUT ($7F),A
site 58012   ; OUT ($7F),A
site 58018   ; OUT ($7F),A
site 5801B   ; OUT ($7F),A
site 58021   ; OUT ($7F),A
site 5806B   ; OUT (C),A
site 5806D   ; OUT (C),B
site 5806F   ; OUT (C),D
site 74006   ; OUT ($7F),A
site 74009   ; OUT ($7F),A
site 7400F   ; OUT ($7F),A
site 74012   ; OUT ($7F),A
site 74018   ; OUT ($7F),A
site 7401B   ; OUT ($7F),A
site 74021   ; OUT ($7F),A
site 7406B   ; OUT (C),A
site 7406D   ; OUT (C),B
site 7406F   ; OUT (C),D
site 7C924   ; OUT ($7F),A
site 7C92B   ; OUT ($7F),A
site 7C934   ; OUT ($7F),A
site 7C955   ; OUT ($7F),A
site 7C95C   ; OUT ($7F),A
site 7C965   ; OUT ($7F),A
site 7C986   ; OUT ($7F),A
site 7C98D   ; OUT ($7F),A
site 7C996   ; OUT ($7F),A
site 7C9BE   ; OUT ($7F),A
site 7C9C7   ; OUT ($7F),A
mapst 00109   ; LD ($FFFF),A
mapst 0016F   ; LD ($FFFF),A
mapst 001FA   ; LD ($FFFF),A
mapst 0027F   ; LD ($FFFF),A
mapst 003E9   ; LD ($FFFF),A
mapst 00837   ; LD ($FFFF),A
mapst 018FB   ; LD ($FFFF),A
mapst 0195C   ; LD ($FFFF),A
mapst 0196F   ; LD ($FFFF),A
mapst 019FD   ; LD ($FFFF),A
mapst 01A2C   ; LD ($FFFF),A
mapst 01A50   ; LD ($FFFF),A
mapst 01A60   ; LD ($FFFF),A
mapst 01A8C   ; LD ($FFFF),A
mapst 01D3B   ; LD ($FFFF),A
mapst 01D92   ; LD ($FFFF),A
mapst 01DC2   ; LD ($FFFF),A
mapst 01E7C   ; LD ($FFFF),A
mapst 01FFB   ; LD ($FFFF),A
mapst 02067   ; LD ($FFFF),A
mapst 02118   ; LD ($FFFF),A
mapst 02214   ; LD ($FFFF),A
mapst 0227B   ; LD ($FFFF),A
mapst 02287   ; LD ($FFFF),A
mapst 022B1   ; LD ($FFFF),A
mapst 022DC   ; LD ($FFFF),A
mapst 0230B   ; LD ($FFFF),A
mapst 02392   ; LD ($FFFF),A
mapst 02465   ; LD ($FFFC),A
mapst 02468   ; LD ($FFFD),A
mapst 0246D   ; LD ($FFFE),A
mapst 02472   ; LD ($FFFF),A
mapst 024EE   ; LD ($FFFC),A
mapst 024F1   ; LD ($FFFD),A
mapst 024F6   ; LD ($FFFE),A
mapst 024FB   ; LD ($FFFF),A
mapst 02508   ; LD ($FFFF),A
mapst 025C2   ; LD ($FFFF),A
mapst 02612   ; LD ($FFFF),A
mapst 0262F   ; LD ($FFFF),A
mapst 02689   ; LD ($FFFF),A
mapst 027DA   ; LD ($FFFF),A
mapst 028DA   ; LD ($FFFF),A
mapst 02949   ; LD ($FFFF),A
mapst 029A2   ; LD ($FFFF),A
mapst 02A03   ; LD ($FFFF),A
mapst 02A27   ; LD ($FFFF),A
mapst 02AF8   ; LD ($FFFF),A
mapst 02B1A   ; LD ($FFFF),A
mapst 02B48   ; LD ($FFFF),A
mapst 02B7D   ; LD ($FFFF),A
mapst 02B94   ; LD ($FFFF),A
mapst 02C24   ; LD ($FFFF),A
mapst 02C7D   ; LD ($FFFF),A
mapst 02CFC   ; LD ($FFFF),A
mapst 030E2   ; LD ($FFFF),A
mapst 0316A   ; LD ($FFFF),A
mapst 0317C   ; LD ($FFFF),A
mapst 03236   ; LD ($FFFF),A
mapst 0343B   ; LD ($FFFF),A
mapst 03718   ; LD ($FFFF),A
mapst 0373B   ; LD ($FFFF),A
mapst 03744   ; LD ($FFFF),A
mapst 0374F   ; LD ($FFFF),A
mapst 0375A   ; LD ($FFFF),A
mapst 03A50   ; LD ($FFFF),A
mapst 03A86   ; LD ($FFFF),A
mapst 041AF   ; LD ($FFFF),A
mapst 041C8   ; LD ($FFFF),A
mapst 041E1   ; LD ($FFFF),A
mapst 041FA   ; LD ($FFFF),A
mapst 04824   ; LD ($FFFF),A
mapst 04957   ; LD ($FFFF),A
mapst 049C8   ; LD ($FFFF),A
mapst 04A46   ; LD ($FFFF),A
mapst 04F90   ; LD ($FFFF),A
mapst 04FCC   ; LD ($FFFF),A
mapst 04FF3   ; LD ($FFFF),A
mapst 05C87   ; LD ($FFFF),A
mapst 05CAE   ; LD ($FFFF),A
mapst 06449   ; LD ($FFFF),A
mapst 06471   ; LD ($FFFF),A
mapst 06493   ; LD ($FFFF),A
mapst 064FE   ; LD ($FFFF),A
mapst 06515   ; LD ($FFFF),A
mapst 0660C   ; LD ($FFFF),A
mapst 0667A   ; LD ($FFFF),A
mapst 067E6   ; LD ($FFFF),A
mapst 06C75   ; LD ($FFFF),A
mapst 06C85   ; LD ($FFFF),A
mapst 06CCA   ; LD ($FFFF),A
mapst 06CF4   ; LD ($FFFF),A
mapst 06D5B   ; LD ($FFFF),A
mapst 06D6B   ; LD ($FFFF),A
mapst 06DBD   ; LD ($FFFF),A
mapst 06DDF   ; LD ($FFFF),A
mapst 06E01   ; LD ($FFFF),A
mapst 06E24   ; LD ($FFFF),A
mapst 06E43   ; LD ($FFFF),A
mapst 06E53   ; LD ($FFFF),A
mapst 06E70   ; LD ($FFFF),A
mapst 06EA1   ; LD ($FFFF),A
mapst 06EE2   ; LD ($FFFF),A
mapst 06F21   ; LD ($FFFF),A
mapst 06F43   ; LD ($FFFF),A
mapst 06F74   ; LD ($FFFF),A
mapst 06FA7   ; LD ($FFFF),A
mapst 06FF1   ; LD ($FFFF),A
mapst 0702B   ; LD ($FFFF),A
mapst 07058   ; LD ($FFFF),A
mapst 070AD   ; LD ($FFFF),A
mapst 070CF   ; LD ($FFFF),A
mapst 070FD   ; LD ($FFFF),A
mapst 07120   ; LD ($FFFF),A
mapst 07158   ; LD ($FFFF),A
mapst 0718C   ; LD ($FFFF),A
mapst 071B6   ; LD ($FFFF),A
mapst 07450   ; LD ($FFFF),A
mapst 0746F   ; LD ($FFFF),A
mapst 0747B   ; LD ($FFFF),A
mapst 074FE   ; LD ($FFFF),A
mapst 07520   ; LD ($FFFF),A
mapst 0754F   ; LD ($FFFF),A
mapst 0756B   ; LD ($FFFF),A
mapst 07582   ; LD ($FFFF),A
mapst 07599   ; LD ($FFFF),A
mapst 075B0   ; LD ($FFFF),A
mapst 075CE   ; LD ($FFFF),A
mapst 075F3   ; LD ($FFFF),A

; Page 0: the 32-byte tile writes, and the scroll's name table row and column.
; Runtime internals used: jt_vwrite, jt_peek, vdp_addr.
; t32 replaces DI : LD BC,$20BE : OUTI x32 : EI at $316D, t32k the LD A,(HL) : OUT ($BE),A loop of
; $49E6 (interrupts already off). Both write the 32 bytes at HL to the VDP address the game set,
; and return HL + 32, B = 0, C = $BE, A = the last byte, and every other register as it was.
page 0 t32 t32k row col
t32:    di
        call wr
        ei
        ret
t32k:   jp wr
wr:     push de
        push ix
        push iy
        ld de,(vdp_addr)
        ld bc,$2001             ; one run of 32 bytes
        ld ix,32
        ld iy,32
        xor a                   ; the source as the game sees it
        call jt_vwrite
        ld bc,31
        add hl,bc
        call jt_peek            ; A = the last byte written
        inc hl
        ld bc,$00BE
        pop iy
        pop ix
        pop de
        ret
; row: $2C77 from $2C80 on. In: DE = the VRAM address of the first cell, BC = the map pointer
; (the routine's IX); the bank ($CB41) is in slot 2. 33 cells from DE to the right, wrapping
; inside the name table row, as $2C91-$2CF2: cell = map byte L at IX; attribute C = [($CB52)+L];
; tile bytes at ($CB4E)+8L, +4 when bit 0 of ($CB18), +2 and IX+1 when bit 0 of (($CB15)>>3)+cell;
; the entry's low byte is the byte after them, the high byte the byte itself OR C.
; Returns with interrupts on (the routine ends EI : RET); A, BC, DE, HL and IX are the routine's.
row:    di
        ld (v_sp),sp
        ld sp,stk
        ld (v_de),de
        ld (v_ix),bc
        push iy
        ld ix,buf
        ld b,0
.lp:    ld a,($CB15)
        rrca
        rrca
        rrca
        and $1F
        add a,b
        ld (v_par),a
        and 1                   ; tile bytes +2 when bit 0 of (($CB15)>>3)+cell
        add a,a
        ld c,a
        ld a,($CB18)            ; +4 when bit 0 of ($CB18)
        and 1
        add a,a
        add a,a
        add a,c
        call cell
        ld a,(v_par)
        bit 0,a
        jr z,.n
        ld hl,(v_ix)
        inc hl
        ld (v_ix),hl
.n:     inc b
        ld a,b
        cp 33
        jr nz,.lp
        ld a,(v_de)             ; cells to the row's end: 32 - column
        and $3F
        rrca
        ld c,a
        ld a,32
        sub c
        ld (v_n),a
        add a,a
        ld b,a                  ; run 1: B bytes from buf at DE
        ld c,1
        ld hl,buf
        ld de,(v_de)
        ld ix,2
        ld iy,2
        ld a,1
        call jt_vwrite
        ld a,(v_n)              ; run 2: the rest from the row's start
        add a,a
        ld e,a
        ld d,0
        add hl,de
        ld a,66
        sub e
        ld b,a
        ld a,(v_de)
        and $C0
        ld e,a
        ld a,(v_de+1)
        ld d,a
        ld a,1
        call jt_vwrite
        pop iy
        ld sp,(v_sp)
        ei
        ret
; col: $2CF6 from $2CFF on. In: A = the bank ($CB41, in slot 2), DE = the VRAM address of the
; first cell, BC = the map pointer. 26 cells down from DE, from the last name table row ($3Exx)
; on to row 0, as $2D07-$2D6E: as row, with IX + ($CB3D) when bit 0 of ($CB18)+cell, and +2
; for the tile bytes when bit 3 of ($CB15). Writes A to $CB17 first, as $2D04.
col:    di
        ld ($CB17),a
        ld (v_sp),sp
        ld sp,stk
        ld (v_de),de
        ld (v_ix),bc
        push iy
        ld ix,buf
        ld b,0
.lp:    ld a,($CB18)
        add a,b
        ld (v_par),a
        and 1                   ; tile bytes +4 when bit 0 of ($CB18)+cell
        add a,a
        add a,a
        ld c,a
        ld a,($CB15)            ; +2 when bit 3 of ($CB15)
        rrca
        rrca
        and 2
        add a,c
        call cell
        ld a,(v_par)
        bit 0,a
        jr z,.n
        ld hl,(v_ix)
        ld de,($CB3D)
        add hl,de
        ld (v_ix),hl
.n:     inc b
        ld a,b
        cp 26
        jr nz,.lp
        ld hl,(v_de)            ; rows to the wrap: 28 - row, at least 1
        ld de,-$3800
        add hl,de
        add hl,hl
        add hl,hl
        ld a,h
        and $1F
        ld c,a
        ld a,28
        sub c
        jr z,.one
        jr nc,.ok
.one:   ld a,1
.ok:    cp 26
        jr c,.ok2
        ld a,26
.ok2:   ld (v_n),a
        ld c,a                  ; run 1: C cells of 2 bytes, $40 apart
        ld b,2
        ld hl,buf
        ld de,(v_de)
        ld ix,2
        ld iy,$40
        ld a,1
        call jt_vwrite
        ld a,(v_n)
        cp 26
        jr z,.end
        ld c,a                  ; run 2: the rest from row 0
        add a,a
        ld e,a
        ld d,0
        add hl,de
        ld a,26
        sub c
        ld c,a
        ld a,(v_de)
        and $3F
        ld e,a
        ld d,$38
        ld a,1
        call jt_vwrite
.end:   pop iy
        ld sp,(v_sp)
        ei
        ret
; cell: one name table entry into (IX), IX + 2. A = the tile bytes' offset from ($CB4E) + 8L.
cell:   push bc
        ld c,a
        ld hl,(v_ix)
        call jt_peek            ; L = the map byte
        ld e,a
        ld d,0
        ld hl,($CB52)
        add hl,de
        call jt_peek
        ld (v_c),a              ; the attribute bits
        ex de,hl                ; HL = L
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,($CB4E)
        add hl,de
        ld e,c
        ld d,0
        add hl,de
        inc hl
        call jt_peek
        ld (ix+0),a
        dec hl
        call jt_peek
        ld e,a
        ld a,(v_c)
        or e
        ld (ix+1),a
        inc ix
        inc ix
        pop bc
        ret
v_sp:   dw 0
v_de:   dw 0
v_ix:   dw 0
v_n:    db 0
v_par:  db 0
v_c:    db 0
buf:    ds 66
        ds 64
stk:
endpage

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# RoboCop versus The Terminator (Europe, Brazil).cht, "Infinite Lives": RAM $D05B is the
# lives; held at 9 the lives never drop
poke "Infinite lives"
ar 00D0-5B09
endpoke

# RoboCop versus The Terminator (Europe, Brazil).cht, "Infinite Health": RAM $D069 is the
# energy in BCD; $20 is a full bar
poke "Infinite health"
ar 00D0-6920
endpoke

# RoboCop versus The Terminator (Europe, Brazil).cht, "Invincibility": RAM $CC74 is the
# timer of the protected state after a hit or a respawn; held at $FF no hit takes energy
poke "Invincibility"
ar 00CC-74FF
endpoke

# RoboCop versus The Terminator (Europe) (Action Replay).cht, "Have Weapon": RAM $D061 is
# the weapon. 00 is the pistol; 01, 04 and 06 are the weapons that the game's own weapon
# change cycles through. Other values draw a broken gun
poke "Weapon 1/4/6"
ar 00D0-61??
endpoke

# RoboCop versus The Terminator (Europe, Brazil).cht, "Rapid Fire Weapons": RAM $CC63 is the
# fire timer; held at 0 a weapon fires at a much higher rate. With the pistol it stops the
# shots, so turn it on with a weapon
poke "Rapid fire weapons"
ar 00CC-6300
endpoke

# RoboCop versus The Terminator (Europe, Brazil).cht, "Pause the game and press Up to enable
# 9 Lives cheat": RAM $D04A is the step counter of the game's own 9 lives cheat; at $0F one
# press of Up in the pause screen completes it and sets the lives to 9
poke "Pause Up: 9 lives"
ar 00D0-4A0F
endpoke

# RoboCop versus The Terminator (Europe, Brazil).cht, "Pause the game and press Up to enable
# Level Skip cheat": RAM $D04B is the step counter of the game's own level skip cheat; at
# $0F one press of Up in the pause screen completes it and starts the next stage
poke "Pause Up: skip level"
ar 00D0-4B0F
endpoke
