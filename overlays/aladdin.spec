# Aladdin (Europe, Brazil) (En), CRC32 C8718D40, 512K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from sitescan output with reference I/O logs (60 s and 600 s of
# random input) and the routine tables of banks 12 ($A95C) and 18 ($A5BF) as entry points.
# Decisions:
# - $0000-$0002 (DI; IM 1) is the io vector; the game starts at $0003. $0030 is the free
#   vector for the RAM OUTI run below.
# - $0288 builds 128 OUTI and a RET at $C6FF-$C7FF, and the game calls into that run at
#   $C6FF, $C77F and $C7BF. The builder writes RST $30 and the count of OUTIs left in place
#   of each OUTI, so each call into the run is one runtime call (outi_run).
# - Bank 0 routines that no path or recording reaches, each whole after a RET, are patched
#   as code: the OUTD run $052A-$05A8, the VRAM row routines $0611, $073F and $0DEA, the
#   joypad reads $0A64 and $0A90, $0EF4, the text routine around $0F8F and the CRAM write
#   $1032.
# - The tile upload $05E6 sends each 32-byte tile through the RAM OUTI run, one runtime call
#   (about 16,800 cycles) a tile; in play it ran about 6 times a frame, and a play step took
#   more than a frame. Page 0 entry tup writes each tile with one jt_vwrite call.
# - The name table rectangle write $05AB writes the HUD cells in every game step with the same
#   data ($0B05, $13EF). Each write of a priority cell marks it, and Layer 2 drew the cells
#   again in nearly every frame (about 90,000 cycles). Page 0 entry rect writes only the cells
#   that differ from the VRAM copy.
# - The map column streamer $2E88 (frame handler) writes 20 name table cells through the
#   I/O traps, about 88,000 cycles each time the map scrolls by a column, and that frame
#   overran. Page 0 entry col writes the column with one jt_vwrite call.
# - toppal: the frame handler turns the display off for its VRAM work ($0179-$019F), and on
#   the Next that work runs into the picture; without the switch the top of every play frame
#   is black.
# - priority: the HUD rows and the rows below the street have the priority bit and hide the
#   sprites there, for example Aladdin falling into a pit.
# - prichg: $143F (frame handler, every 5 frames) uploads the rocks count's two digit tiles
#   $FD and $FE, and the HUD cells that show them (row 1, columns 28-29) have the priority
#   bit. Without the switch Layer 2 keeps the digits it drew first and the count never
#   changes on the screen.
name Aladdin
cart C8718D40
hz 50		; No-Intro regions Europe, Brazil
toppal
priority
prichg
vector 00 io
vector 30 outi_run
start 0003
asm 00029 2   ; IM 1 -> IM 2
    im 2
endasm
asm 0028D 6   ; the RAM run builder: RST $30 and the OUTIs left, in place of each OUTI
    ld (hl),$F7
    inc hl
    ld (hl),b
    inc hl
endasm
asm 005AB 28  ; the name table rectangle write $05AB-$05C6, through page 0 (rect)
    rst $00
    db far_io, pg_rect, ent_rect
    ret
endasm
asm 02E8D 36  ; the map column streamer $2E8D-$2EB0, through page 0 (col)
    rst $00
    db far_io, pg_col, ent_col
    ret
endasm
asm 005E6 17  ; the tile upload loop $05E6-$05F6, through page 0 (tup)
    rst $00
    db far_io, pg_tup, ent_tup
    ret
endasm
page 0 tup rect col
; tup: in place of $05E6-$05F6, the tile upload. HL = the VRAM address (with the write bit),
; DE = the source, B = the tiles (0 = 256). The game sets the address, then sends 32 bytes a
; tile through the OUTI run at $C7BF, one runtime call a tile. tup writes each tile with one
; jt_vwrite call, which keeps the interrupt state, so the game's line interrupts come between
; tiles as they do between the game's own calls. It runs on the game's stack and pushes no
; more than the game's CALL $C7BF did (the call to jt_vwrite). It returns with the registers
; as the loop leaves them: HL past the source, D = 0, E = the address's low byte, C = $BE,
; B = B - 32 * tiles, Z set. Keeps A, IX, IY and the interrupt state.
tup:    ld (t_a),a
        ld (t_ix),ix
        ld (t_iy),iy
        ld a,l
        ld (t_e),a
        ld a,b
        ld (t_n),a
        ld (t_k),a
        ex de,hl                ; HL = the source, DE = the VRAM address
        ld ix,32
        ld iy,32
1:      ld bc,$2001             ; one run of 32 bytes
        xor a                   ; the source as the game sees it
        call jt_vwrite
        ld bc,32
        add hl,bc
        ex de,hl
        add hl,bc
        ex de,hl
        ld a,(t_k)
        dec a
        ld (t_k),a
        jr nz,1b
        ld a,(t_n)              ; B - 32 * tiles, as after the OUTIs
        ld b,a
        rrca
        rrca
        rrca
        and $E0
        ld c,a
        ld a,b
        sub c
        ld b,a
        ld c,$BE
        ld d,0
        ld a,(t_e)
        ld e,a
        ld ix,(t_ix)
        ld iy,(t_iy)
        ld a,(t_a)
        cp a                    ; Z, as after the loop's last DEC D
        ret
t_a:    db 0
t_e:    db 0
t_n:    db 0
t_k:    db 0
t_ix:   dw 0
t_iy:   dw 0
; rect: in place of $05AB-$05C6, the name table rectangle write. HL = the VRAM address of the
; first row (with the write bit), DE = the source of the cells' low bytes, A = their high byte,
; B = the cells a row (0 = 256), C = the rows. The game writes every cell. rect writes only the
; cells that differ from the VRAM copy (pages 28-29, SHADOW_PAGE in the runtime), in runs with
; jt_vwrite, so cells the game writes again unchanged (the HUD in every game step) are not
; marked and Layer 2 does not draw them again. A row of more than 32 cells, or one at an odd
; address or across an 8K page of VRAM, is written whole. When the last cell is unchanged, a
; control write leaves the VDP address where the game's writes leave it. The compare runs with
; interrupts off (slot 0 holds the VRAM copy); between rows the interrupt state is the game's.
; Runs on the game's stack and pushes no more than the game's loop (4 bytes). Returns as the
; game's loop: HL = HL + $40 * rows, DE past the source, B kept, C = 0, A kept, Z set.
; Keeps IX and IY.
rect:   ld (r_a),a
        ld (r_hl),hl
        ld (r_de),de
        ld a,b
        ld (r_w),a
        ld (r_b),a
        ld a,c
        ld (r_n),a
        ld (r_ix),ix
        ld (r_iy),iy
r_row:  ld hl,(r_de)            ; the row's cells into r_buf: the low byte from the source
        ld de,r_buf
        ld a,(r_w)
        ld b,a
1:      call jt_peek
        ld (de),a
        inc de
        ld a,(r_a)
        ld (de),a
        inc de
        inc hl
        djnz 1B
        ld (r_de),hl
        ld hl,(r_hl)            ; the row's VRAM address
        ld a,h
        and $3F
        ld h,a
        ld (r_v),hl
        ld a,(r_w)              ; 1-32 cells, even address, one 8K page: compare
        dec a
        cp 32
        jr nc,r_all
        bit 0,l
        jr nz,r_all
        inc a
        add a,a
        dec a
        ld e,a
        ld d,0
        add hl,de               ; HL = the row's last byte
        ld a,(r_v+1)
        xor h
        and $E0
        jr nz,r_all
        ld a,i                  ; P/V = IFF2
        ld a,0
        jp po,2F
        inc a
2:      ld (r_ie),a
        di
        ld a,(r_v+1)            ; the VRAM copy's page in slot 0
        rlca
        rlca
        rlca
        and 1
        add a,28
        db $ED,$92,$50          ; nextreg $50,a
        ld hl,(r_v)
        ld a,h
        and $1F
        ld d,a
        ld e,l
        ld hl,r_buf
        ld ix,r_dif
        ld a,(r_w)
        ld b,a
3:      ld c,0
        ld a,(de)
        cp (hl)
        jr z,4F
        ld c,1
4:      inc de
        inc hl
        ld a,(de)
        cp (hl)
        jr z,5F
        ld c,1
5:      inc de
        inc hl
        ld (ix+0),c
        inc ix
        djnz 3B
        ld a,(cur_mmu+0)        ; the game's page back in slot 0
        db $ED,$92,$50          ; nextreg $50,a
        ld a,(r_ie)
        or a
        jr z,r_wr
        ei
        jr r_wr
r_all:  ld hl,r_dif             ; every cell differs
        ld a,(r_w)
        ld b,a
6:      ld (hl),1
        inc hl
        djnz 6B
r_wr:   ld hl,r_buf             ; the runs of differing cells
        ld (r_s),hl
        ld hl,r_dif
        ld (r_dp),hl
        ld hl,(r_v)
        ld (r_d),hl
        xor a
        ld (r_rn),a
        ld (r_rq),a
        ld a,(r_w)
        ld (r_k),a
7:      ld hl,(r_dp)
        ld a,(hl)
        ld (r_last),a
        or a
        jr z,8F
        ld a,(r_rq)             ; differs: open a run, or make it longer
        or a
        jr nz,9F
        inc a
        ld (r_rq),a
        ld hl,(r_s)
        ld (r_rs),hl
        ld hl,(r_d)
        ld (r_rd),hl
9:      ld hl,r_rn
        inc (hl)
        jr 10F
8:      call r_fl               ; unchanged: write the open run
10:     ld hl,(r_dp)
        inc hl
        ld (r_dp),hl
        ld hl,(r_s)
        inc hl
        inc hl
        ld (r_s),hl
        ld hl,(r_d)
        inc hl
        inc hl
        ld (r_d),hl
        ld hl,r_k
        dec (hl)
        jr nz,7B
        call r_fl
        ld hl,(r_hl)            ; the next row
        ld de,$40
        add hl,de
        ld (r_hl),hl
        ld hl,r_n
        dec (hl)
        jp nz,r_row
        ld a,(r_last)           ; the last cell unchanged: the VDP address after it
        or a
        jr nz,11F
        ld hl,(r_d)
        ld a,l
        rst $00
        db $05                  ; OUT ($BF),A
        ld a,h
        and $3F
        or $40
        rst $00
        db $05                  ; OUT ($BF),A
11:     ld ix,(r_ix)
        ld iy,(r_iy)
        ld hl,(r_hl)
        ld de,(r_de)
        ld a,(r_b)
        ld b,a
        ld c,0
        ld a,(r_a)
        cp a                    ; Z, as after the loop's last DEC C
        ret
; r_fl: write the open run of cells (r_rs, r_rd, r_rn), if any, with one jt_vwrite call:
; r_rn runs of 2 bytes, step 2.
r_fl:   ld a,(r_rq)
        or a
        ret z
        xor a
        ld (r_rq),a
        ld hl,(r_rs)
        ld de,(r_rd)
        ld a,(r_rn)
        ld c,a
        xor a
        ld (r_rn),a
        ld b,2
        ld ix,2
        ld iy,2
        inc a                   ; the source as mapped now: r_buf in this page
        jp jt_vwrite
r_a:    db 0
r_b:    db 0
r_w:    db 0
r_n:    db 0
r_k:    db 0
r_ie:   db 0
r_rq:   db 0
r_rn:   db 0
r_last: db 0
r_hl:   dw 0
r_de:   dw 0
r_v:    dw 0
r_s:    dw 0
r_d:    dw 0
r_dp:   dw 0
r_rs:   dw 0
r_rd:   dw 0
r_ix:   dw 0
r_iy:   dw 0
r_dif:  ds 256
r_buf:  ds 512
; col: in place of $2E8D-$2EB0, the map column streamer of the frame handler. It writes 20
; name table cells, 2 bytes each, from ($C487) with a source step of 4, to ($C485) with a VRAM
; step of $40, as the game's OUT (C) and OUTI do, in one jt_vwrite call, and clears ($C484).
; Returns as the game's loop: HL and DE past the column, BC = $0040, A = 0, Z set. Keeps IX
; and IY. Runs in the frame handler, interrupts off; pushes 2 bytes (the call to jt_vwrite).
col:    ld (c_ix),ix
        ld (c_iy),iy
        ld hl,($C487)
        ld de,($C485)
        ld bc,$0214             ; 20 runs of 2 bytes
        ld ix,4
        ld iy,$40
        xor a                   ; the source as the game sees it
        call jt_vwrite
        ld bc,80
        add hl,bc
        ex de,hl
        ld bc,$0500
        add hl,bc
        ex de,hl
        ld bc,$0040
        ld ix,(c_ix)
        ld iy,(c_iy)
        xor a
        ld ($C484),a
        ret
c_ix:   dw 0
c_iy:   dw 0
endpage
mapld 0602E   # LD HL,$FFFF; LD (HL),$1C
site 0003A   ; IN A,($BF)
site 00095   ; IN A,($BF)
site 00099   ; OUT ($BF),A
site 0009D   ; OUT ($BF),A
site 000F2   ; OUT ($3E),A
site 000F5   ; OUT ($F2),A
site 000FD   ; OUT ($3E),A
site 00101   ; OUT ($3F),A
site 00109   ; OUT ($BF),A
site 0010D   ; OUT ($BF),A
site 00146   ; IN A,($DD)
site 0017E   ; OUT ($BF),A
site 00182   ; OUT ($BF),A
site 0019B   ; OUT ($BF),A
site 0019F   ; OUT ($BF),A
site 001BD   ; IN A,($BF)
site 001BF   ; IN A,($BF)
site 001CB   ; IN A,($BF)
site 001FC   ; OUT ($BF),A
site 00200   ; OUT ($BF),A
site 00210   ; OUT ($BF),A
site 00214   ; OUT ($BF),A
site 00219   ; OUT ($BF),A
site 0021D   ; OUT ($BF),A
site 0022D   ; OUT ($BF),A
site 00231   ; OUT ($BF),A
site 00236   ; OUT ($BF),A
site 0023A   ; OUT ($BF),A
site 0024A   ; OUT ($BF),A
site 0024E   ; OUT ($BF),A
site 0025E   ; OUT ($BF),A
site 00262   ; OUT ($BF),A
site 00267   ; OUT ($BF),A
site 0026B   ; OUT ($BF),A
site 00270   ; OUT ($BF),A
site 00274   ; OUT ($BF),A
site 0027B   ; OUT ($BF),A
site 0027F   ; OUT ($BF),A
site 00298   ; IN A,($BF)
site 002A2   ; OUT ($BF),A
site 002A5   ; OUT ($BF),A
site 002B4   ; OUT ($BE),A
site 002D3   ; OUT ($BF),A
site 002D6   ; OUT ($BF),A
site 002E6   ; OUT (C),L
site 002E8   ; OUT (C),H
site 002F6   ; OUT (C),L
site 002F8   ; OUT (C),H
site 00306   ; OUT (C),E
site 00308   ; OUT (C),D
site 0030E   ; OUTD
site 00310   ; OUTD
site 00312   ; OUTD
site 00314   ; OUTD
site 00316   ; OUTD
site 00318   ; OUTD
site 0031A   ; OUTD
site 0031C   ; OUTD
site 0031E   ; OUTD
site 00320   ; OUTD
site 00322   ; OUTD
site 00324   ; OUTD
site 00326   ; OUTD
site 00328   ; OUTD
site 0032A   ; OUTD
site 0032C   ; OUTD
site 0032E   ; OUTD
site 00330   ; OUTD
site 00332   ; OUTD
site 00334   ; OUTD
site 00336   ; OUTD
site 00338   ; OUTD
site 0033A   ; OUTD
site 0033C   ; OUTD
site 0033E   ; OUTD
site 00340   ; OUTD
site 00342   ; OUTD
site 00344   ; OUTD
site 00346   ; OUTD
site 00348   ; OUTD
site 0034A   ; OUTD
site 0034C   ; OUTD
site 0034E   ; OUTD
site 00350   ; OUTD
site 00352   ; OUTD
site 00354   ; OUTD
site 00356   ; OUTD
site 00358   ; OUTD
site 0035A   ; OUTD
site 0035C   ; OUTD
site 0035E   ; OUTD
site 00360   ; OUTD
site 00362   ; OUTD
site 00364   ; OUTD
site 00366   ; OUTD
site 00368   ; OUTD
site 0036A   ; OUTD
site 0036C   ; OUTD
site 0036E   ; OUTD
site 00370   ; OUTD
site 00372   ; OUTD
site 00374   ; OUTD
site 00376   ; OUTD
site 00378   ; OUTD
site 0037A   ; OUTD
site 0037C   ; OUTD
site 0037E   ; OUTD
site 00380   ; OUTD
site 00382   ; OUTD
site 00384   ; OUTD
site 00386   ; OUTD
site 00388   ; OUTD
site 0038A   ; OUTD
site 0038C   ; OUTD
site 00391   ; OUT (C),E
site 00393   ; OUT (C),D
site 00399   ; OUTI
site 0039B   ; OUTD
site 0039F   ; OUTI
site 003A1   ; OUTD
site 003A5   ; OUTI
site 003A7   ; OUTD
site 003AB   ; OUTI
site 003AD   ; OUTD
site 003B1   ; OUTI
site 003B3   ; OUTD
site 003B7   ; OUTI
site 003B9   ; OUTD
site 003BD   ; OUTI
site 003BF   ; OUTD
site 003C3   ; OUTI
site 003C5   ; OUTD
site 003C9   ; OUTI
site 003CB   ; OUTD
site 003CF   ; OUTI
site 003D1   ; OUTD
site 003D5   ; OUTI
site 003D7   ; OUTD
site 003DB   ; OUTI
site 003DD   ; OUTD
site 003E1   ; OUTI
site 003E3   ; OUTD
site 003E7   ; OUTI
site 003E9   ; OUTD
site 003ED   ; OUTI
site 003EF   ; OUTD
site 003F3   ; OUTI
site 003F5   ; OUTD
site 003F9   ; OUTI
site 003FB   ; OUTD
site 003FF   ; OUTI
site 00401   ; OUTD
site 00405   ; OUTI
site 00407   ; OUTD
site 0040B   ; OUTI
site 0040D   ; OUTD
site 00411   ; OUTI
site 00413   ; OUTD
site 00417   ; OUTI
site 00419   ; OUTD
site 0041D   ; OUTI
site 0041F   ; OUTD
site 00423   ; OUTI
site 00425   ; OUTD
site 00429   ; OUTI
site 0042B   ; OUTD
site 0042F   ; OUTI
site 00431   ; OUTD
site 00435   ; OUTI
site 00437   ; OUTD
site 0043B   ; OUTI
site 0043D   ; OUTD
site 00441   ; OUTI
site 00443   ; OUTD
site 00447   ; OUTI
site 00449   ; OUTD
site 0044D   ; OUTI
site 0044F   ; OUTD
site 00453   ; OUTI
site 00455   ; OUTD
site 00459   ; OUTI
site 0045B   ; OUTD
site 0045F   ; OUTI
site 00461   ; OUTD
site 00465   ; OUTI
site 00467   ; OUTD
site 0046B   ; OUTI
site 0046D   ; OUTD
site 00471   ; OUTI
site 00473   ; OUTD
site 00477   ; OUTI
site 00479   ; OUTD
site 0047D   ; OUTI
site 0047F   ; OUTD
site 00483   ; OUTI
site 00485   ; OUTD
site 00489   ; OUTI
site 0048B   ; OUTD
site 0048F   ; OUTI
site 00491   ; OUTD
site 00495   ; OUTI
site 00497   ; OUTD
site 0049B   ; OUTI
site 0049D   ; OUTD
site 004A1   ; OUTI
site 004A3   ; OUTD
site 004A7   ; OUTI
site 004A9   ; OUTD
site 004AD   ; OUTI
site 004AF   ; OUTD
site 004B3   ; OUTI
site 004B5   ; OUTD
site 004B9   ; OUTI
site 004BB   ; OUTD
site 004BF   ; OUTI
site 004C1   ; OUTD
site 004C5   ; OUTI
site 004C7   ; OUTD
site 004CB   ; OUTI
site 004CD   ; OUTD
site 004D1   ; OUTI
site 004D3   ; OUTD
site 004D7   ; OUTI
site 004D9   ; OUTD
site 004DD   ; OUTI
site 004DF   ; OUTD
site 004E3   ; OUTI
site 004E5   ; OUTD
site 004E9   ; OUTI
site 004EB   ; OUTD
site 004EF   ; OUTI
site 004F1   ; OUTD
site 004F5   ; OUTI
site 004F7   ; OUTD
site 004FB   ; OUTI
site 004FD   ; OUTD
site 00501   ; OUTI
site 00503   ; OUTD
site 00507   ; OUTI
site 00509   ; OUTD
site 0050D   ; OUTI
site 0050F   ; OUTD
site 00513   ; OUTI
site 00515   ; OUTD
site 0051F   ; OUT (C),L
site 00521   ; OUT (C),H
site 005C9   ; OUT ($BF),A
site 005CC   ; OUT ($BF),A
site 005D2   ; OUT ($BE),A
site 005D9   ; OUT ($BE),A
site 005F8   ; OUT ($BF),A
site 005FB   ; OUT ($BF),A
site 005FF   ; OUT ($BE),A
site 00604   ; OUT ($BE),A
site 00659   ; OUT (C),L
site 0065B   ; OUT (C),H
site 00669   ; OUTI
site 00671   ; OUT (C),L
site 00673   ; OUT (C),H
site 0067C   ; OUTI
site 00682   ; OUTI
site 00688   ; OUTI
site 0068E   ; OUTI
site 00694   ; OUTI
site 0069A   ; OUTI
site 006A0   ; OUTI
site 006A6   ; OUTI
site 006AC   ; OUTI
site 006B2   ; OUTI
site 006B8   ; OUTI
site 006BE   ; OUTI
site 006C4   ; OUTI
site 006CA   ; OUTI
site 006D0   ; OUTI
site 006D6   ; OUTI
site 006DC   ; OUTI
site 006E2   ; OUTI
site 006E8   ; OUTI
site 006EE   ; OUTI
site 006F4   ; OUTI
site 006FA   ; OUTI
site 00700   ; OUTI
site 00706   ; OUTI
site 0070C   ; OUTI
site 00712   ; OUTI
site 00718   ; OUTI
site 0071E   ; OUTI
site 00724   ; OUTI
site 0072A   ; OUTI
site 00730   ; OUTI
site 00736   ; OUTI
site 00998   ; OUT ($BF),A
site 0099C   ; OUT ($BF),A
site 009A5   ; IN A,($BF)
site 009B1   ; OUT ($BF),A
site 009B5   ; OUT ($BF),A
site 009CA   ; IN A,($DC)
site 009E7   ; IN A,($DD)
site 00DD5   ; OUTI
site 00DD7   ; OUTI
site 00DD9   ; OUTI
site 00DDB   ; OUTI
site 0109C   ; IN C,(C)
site 01228   ; OUT (C),E
site 0122A   ; OUT (C),D
site 01274   ; OUT ($BE),A
site 012BD   ; OUT ($BE),A
site 012DE   ; OUT ($BE),A
site 03019   ; OUT ($BF),A
site 0301C   ; OUT ($BF),A
site 03020   ; OUT ($BE),A
site 03025   ; OUT ($BE),A
site 03036   ; OUT ($BF),A
site 03039   ; OUT ($BF),A
site 04486   ; OUT ($BF),A
site 0448A   ; OUT ($BF),A
site 04C32   ; OUT ($BF),A
site 04C36   ; OUT ($BF),A
site 04E64   ; OUT (C),L
site 04E66   ; OUT (C),H
site 04E77   ; OUT ($BE),A
site 04E7C   ; OUT ($BE),A
site 04E89   ; OUT ($BE),A
site 04E8E   ; OUT ($BE),A
site 061C4   ; OUTI
site 0621B   ; OUT (C),L
site 0621D   ; OUT (C),H
site 06226   ; OUT ($BE),A
site 0622D   ; OUT ($BE),A
site 06E5D   ; OUT ($BE),A
site 06E63   ; OUT ($BE),A
site 06E6B   ; OUT ($BE),A
site 06E71   ; OUT ($BE),A
site 06EBC   ; OUT ($BE),A
site 06EC0   ; IN A,($BE)
site 06ECA   ; OUT ($BE),A
site 07402   ; OUT (C),L
site 07404   ; OUT (C),H
site 0740D   ; OUT ($BE),A
site 07413   ; OUT ($BE),A
site 07419   ; OUT ($BE),A
site 0741F   ; OUT ($BE),A
site 1C1FA   ; OUT ($7F),A
site 1C452   ; OTIR
site 1C572   ; OUT ($7F),A
site 1C57C   ; OUT ($7F),A
site 1C599   ; OUT ($7F),A
site 1C6C1   ; OUT ($7F),A
site 1C755   ; OUT ($7F),A
site 1C802   ; OUT ($7F),A
site 1C80B   ; OUT ($7F),A
site 1C81B   ; OUT ($7F),A
site 1C89B   ; OUT ($7F),A
mapldk 0009F   # LD HL,$FFFC; LD (HL),$00
maphl 000A5   # LD (HL),$00, HL = $FFFD
maphl 000A8   # LD (HL),$01, HL = $FFFE
maphl 000AB   # LD (HL),$02, HL = $FFFF
mapst 00132   ; LD ($FFFF),A
mapst 0015F   ; LD ($FFFF),A
mapst 00F12   ; LD ($FFFF),A
mapst 01205   ; LD ($FFFF),A
mapst 01215   ; LD ($FFFF),A
mapst 01330   ; LD ($FFFF),A
mapst 013B4   ; LD ($FFFF),A
mapst 013C1   ; LD ($FFFF),A
mapst 01446   ; LD ($FFFF),A
mapst 014E6   ; LD ($FFFF),A
mapst 01635   ; LD ($FFFF),A
mapst 01D39   ; LD ($FFFF),A
mapst 020BF   ; LD ($FFFF),A
mapst 0216C   ; LD ($FFFF),A
mapst 022B1   ; LD ($FFFF),A
mapst 0236A   ; LD ($FFFF),A
mapst 02434   ; LD ($FFFF),A
mapst 0244C   ; LD ($FFFF),A
mapst 02668   ; LD ($FFFF),A
mapst 026C6   ; LD ($FFFF),A
mapst 026D3   ; LD ($FFFF),A
mapst 02AED   ; LD ($FFFF),A
mapst 02BE6   ; LD ($FFFF),A
mapst 02EBE   ; LD ($FFFF),A
mapst 02EE1   ; LD ($FFFF),A
mapst 02F50   ; LD ($FFFF),A
mapst 02F60   ; LD ($FFFF),A
mapst 030D3   ; LD ($FFFF),A
mapst 030F8   ; LD ($FFFF),A
mapst 0313C   ; LD ($FFFF),A
mapst 0315B   ; LD ($FFFF),A
mapst 031A8   ; LD ($FFFF),A
mapst 031C0   ; LD ($FFFF),A
mapst 031D8   ; LD ($FFFF),A
mapst 03219   ; LD ($FFFF),A
mapst 03258   ; LD ($FFFF),A
mapst 032B8   ; LD ($FFFF),A
mapst 033DE   ; LD ($FFFF),A
mapst 03456   ; LD ($FFFF),A
mapst 03463   ; LD ($FFFF),A
mapst 034FA   ; LD ($FFFF),A
mapst 0368C   ; LD ($FFFF),A
mapst 037E6   ; LD ($FFFF),A
mapst 03867   ; LD ($FFFF),A
mapst 038F1   ; LD ($FFFF),A
mapst 03B59   ; LD ($FFFF),A
mapst 03B69   ; LD ($FFFF),A
mapst 03B9D   ; LD ($FFFF),A
mapst 03C04   ; LD ($FFFF),A
mapst 03CD8   ; LD ($FFFF),A
mapst 03D2D   ; LD ($FFFF),A
mapst 04049   ; LD ($FFFF),A
mapst 04058   ; LD ($FFFF),A
mapst 0406F   ; LD ($FFFF),A
mapst 0410F   ; LD ($FFFF),A
mapst 04199   ; LD ($FFFF),A
mapst 041AF   ; LD ($FFFF),A
mapst 041BA   ; LD ($FFFF),A
mapst 041E6   ; LD ($FFFF),A
mapst 041ED   ; LD ($FFFF),A
mapst 0422C   ; LD ($FFFF),A
mapst 044CC   ; LD ($FFFF),A
mapst 045CA   ; LD ($FFFF),A
mapst 04640   ; LD ($FFFF),A
mapst 046D4   ; LD ($FFFF),A
mapst 0478E   ; LD ($FFFF),A
mapst 04802   ; LD ($FFFF),A
mapst 048C2   ; LD ($FFFF),A
mapst 0496A   ; LD ($FFFF),A
mapst 04986   ; LD ($FFFF),A
mapst 04A35   ; LD ($FFFF),A
mapst 04A61   ; LD ($FFFF),A
mapst 04ABD   ; LD ($FFFF),A
mapst 04AD2   ; LD ($FFFF),A
mapst 04B2B   ; LD ($FFFF),A
mapst 04B5B   ; LD ($FFFF),A
mapst 04C48   ; LD ($FFFF),A
mapst 04C54   ; LD ($FFFF),A
mapst 04C75   ; LD ($FFFF),A
mapst 04C9B   ; LD ($FFFF),A
mapst 04CA9   ; LD ($FFFF),A
mapst 04D03   ; LD ($FFFF),A
mapld 04D3A   # LD HL,$FFFF; LD (HL),$1E
mapst 04D4D   ; LD ($FFFF),A
mapld 04D7C   # LD HL,$FFFF; LD (HL),$1E
mapst 04EA5   ; LD ($FFFF),A
mapst 04EBA   ; LD ($FFFF),A
mapst 04ED4   ; LD ($FFFF),A
mapst 04F0D   ; LD ($FFFF),A
mapst 04F4A   ; LD ($FFFF),A
mapst 04F5C   ; LD ($FFFF),A
mapst 04F71   ; LD ($FFFF),A
mapst 04FA4   ; LD ($FFFF),A
mapld 04FC5   # LD HL,$FFFF; LD (HL),$1B
mapst 04FF2   ; LD ($FFFF),A
mapld 05029   # LD HL,$FFFF; LD (HL),$1B
mapst 05039   ; LD ($FFFF),A
mapld 0505C   # LD HL,$FFFF; LD (HL),$1D
mapld 0522C   # LD HL,$FFFF; LD (HL),$1C
mapst 0524F   ; LD ($FFFF),A
mapst 0529E   ; LD ($FFFF),A
mapst 06071   ; LD ($FFFF),A
mapst 0609C   ; LD ($FFFF),A
mapst 060B1   ; LD ($FFFF),A
mapld 06194   # LD HL,$FFFF; LD (HL),$1F
mapld 061A9   # LD HL,$FFFF; LD (HL),$1E
mapld 0625F   # LD HL,$FFFF; LD (HL),$1F
mapld 0628D   # LD HL,$FFFF; LD (HL),$1B
mapst 06359   ; LD ($FFFF),A
mapst 0638A   ; LD ($FFFF),A
mapld 064F8   # LD HL,$FFFF; LD (HL),$1B
mapld 06579   # LD HL,$FFFF; LD (HL),$1B
mapld 06601   # LD HL,$FFFF; LD (HL),$1B
mapld 06646   # LD HL,$FFFF; LD (HL),$1B
mapst 06692   ; LD ($FFFF),A
mapld 06980   # LD HL,$FFFF; LD (HL),$1B
mapst 06AED   ; LD ($FFFF),A
mapst 06B35   ; LD ($FFFF),A
mapst 06C79   ; LD ($FFFF),A
mapst 0702E   ; LD ($FFFF),A
mapst 07474   ; LD ($FFFF),A
mapst 07553   ; LD ($FFFF),A
mapst 0759E   ; LD ($FFFF),A
mapst 075C3   ; LD ($FFFF),A
mapst 07715   ; LD ($FFFF),A
mapst 07795   ; LD ($FFFF),A
mapst 077A8   ; LD ($FFFF),A
mapst 066A3   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
site 0052A   ; OUTD
site 0052C   ; OUTD
site 0052E   ; OUTD
site 00530   ; OUTD
site 00532   ; OUTD
site 00534   ; OUTD
site 00536   ; OUTD
site 00538   ; OUTD
site 0053A   ; OUTD
site 0053C   ; OUTD
site 0053E   ; OUTD
site 00540   ; OUTD
site 00542   ; OUTD
site 00544   ; OUTD
site 00546   ; OUTD
site 00548   ; OUTD
site 0054A   ; OUTD
site 0054C   ; OUTD
site 0054E   ; OUTD
site 00550   ; OUTD
site 00552   ; OUTD
site 00554   ; OUTD
site 00556   ; OUTD
site 00558   ; OUTD
site 0055A   ; OUTD
site 0055C   ; OUTD
site 0055E   ; OUTD
site 00560   ; OUTD
site 00562   ; OUTD
site 00564   ; OUTD
site 00566   ; OUTD
site 00568   ; OUTD
site 0056A   ; OUTD
site 0056C   ; OUTD
site 0056E   ; OUTD
site 00570   ; OUTD
site 00572   ; OUTD
site 00574   ; OUTD
site 00576   ; OUTD
site 00578   ; OUTD
site 0057A   ; OUTD
site 0057C   ; OUTD
site 0057E   ; OUTD
site 00580   ; OUTD
site 00582   ; OUTD
site 00584   ; OUTD
site 00586   ; OUTD
site 00588   ; OUTD
site 0058A   ; OUTD
site 0058C   ; OUTD
site 0058E   ; OUTD
site 00590   ; OUTD
site 00592   ; OUTD
site 00594   ; OUTD
site 00596   ; OUTD
site 00598   ; OUTD
site 0059A   ; OUTD
site 0059C   ; OUTD
site 0059E   ; OUTD
site 005A0   ; OUTD
site 005A2   ; OUTD
site 005A4   ; OUTD
site 005A6   ; OUTD
site 005A8   ; OUTD
site 00612   ; OUT ($BF),A
site 00615   ; OUT ($BF),A
site 00619   ; OUT ($BE),A
site 0061E   ; OUT ($BE),A
site 00741   ; OUT (C),L
site 00743   ; OUT (C),H
site 0074B   ; OUT ($BE),A
site 00750   ; OUT ($BE),A
site 00755   ; OUT ($BE),A
site 0075A   ; OUT ($BE),A
site 0075F   ; OUT ($BE),A
site 00764   ; OUT ($BE),A
site 00769   ; OUT ($BE),A
site 0076E   ; OUT ($BE),A
site 00773   ; OUT ($BE),A
site 00778   ; OUT ($BE),A
site 0077D   ; OUT ($BE),A
site 00782   ; OUT ($BE),A
site 00787   ; OUT ($BE),A
site 0078C   ; OUT ($BE),A
site 00791   ; OUT ($BE),A
site 00796   ; OUT ($BE),A
site 0079B   ; OUT ($BE),A
site 007A0   ; OUT ($BE),A
site 007A5   ; OUT ($BE),A
site 007AA   ; OUT ($BE),A
site 007AF   ; OUT ($BE),A
site 007B4   ; OUT ($BE),A
site 007B9   ; OUT ($BE),A
site 007BE   ; OUT ($BE),A
site 007C3   ; OUT ($BE),A
site 007C8   ; OUT ($BE),A
site 007CD   ; OUT ($BE),A
site 007D2   ; OUT ($BE),A
site 007D7   ; OUT ($BE),A
site 007DC   ; OUT ($BE),A
site 007E1   ; OUT ($BE),A
site 007E6   ; OUT ($BE),A
site 00A70   ; IN A,($DC)
site 00A92   ; IN A,($DC)
site 00A96   ; IN A,($DD)
site 00DEB   ; OUT ($BF),A
site 00DEE   ; OUT ($BF),A
site 00DF2   ; OUT ($BE),A
site 00DF7   ; IN A,($BE)
site 00EF4   ; IN A,($DC)
site 00F8F   ; OUT ($BE),A
site 00F96   ; OUT ($BE),A
site 01036   ; OUT ($BF),A
site 0103A   ; OUT ($BF),A
site 0103E   ; OUT ($BE),A

# Aladdin (Europe, Brazil).cht: Test mode
poke "Test mode"
gg 010-80F-E6A
endpoke

# Aladdin (Europe) (Action Replay).cht: Infinite Health
poke "Infinite health"
ar 00C1-1606
endpoke

# Aladdin (Europe) (Action Replay).cht: Invincibility
poke "Invincibility"
ar 00C4-67FF
endpoke

# Aladdin (Europe) (Action Replay).cht: Unlimited Rocks
poke "Infinite rocks"
ar 00C4-5699
endpoke

# Aladdin (Europe) (Action Replay).cht: Always Have Key
poke "Always have key"
ar 00C4-3CFF
endpoke
