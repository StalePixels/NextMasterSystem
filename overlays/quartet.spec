# Quartet (USA, Europe), CRC32 E0F34FA6, 128K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: the game uses $08, $10, $20 and $30, and $18 and $28 hold code of the
#   routines before them. $0000 is the io vector; its JP covers DI; IM 1. The game starts at
#   $0003 (LD SP,$DFF0). The game has no RST $00 and no jump or call to $0000; the reset
#   button handler at $00C9 jumps to $009E.
# - Title reveal: the title is two name tables with the same cells from $9273 (bank 2):
#   $3800 with the cells as they are, and $3000 ($09C7) with bit 3 of each high byte set, so
#   the cells use the sprite palette, which holds the title's colours. The background
#   palette is blue except the stars and the "TOP" line. The frame handler's title code
#   ($0A93, states $0ACD, $0AD9 and $0AA7 in $C04F) writes register 10 = the split line
#   ($C0CB) and register 2 = $FD ($3000) every frame, and the line handler at $018D (while
#   $C052 is not 0) writes register 2 = $FF ($3800) at the split: the title shows above the
#   line and the stars below. The line moves down 2 lines a frame, back up, then down 1 line
#   a frame. The runtime shows one name table a frame, so the Next showed the whole title,
#   and each register 2 move rebuilt the maps: the title frames took 146-178% of a frame.
#   Page 0 does the split in the $3000 table, exact to the line: split (from $0AB0, in place
#   of the register 10 write) writes the rows above the split line as the game wrote them
#   ($9273 with bit 3 set) and the rows below it as in $3800, only the rows that change. The
#   row that holds the split line gets 32 tiles of its own, made each frame from the VRAM
#   copy (see the page). Register 10 stays $FF, so no line event comes, and register 2 stays
#   $FD. splinit (from $09E0, in place of the register 10 = $FF write after the game writes
#   the $3000 table) marks all rows as title. At the end of the line's way back up ($0AE4)
#   the game writes register 2 = $FF to show the stars; splend writes all rows as in $3800
#   and keeps register 2 at $FD, which saves two rebuilds of the maps. The page's picture
#   follows the game two frames late, so spflush (from $0AC0, the frame after the last move
#   down) and sp3 (from $0AED, the next state, each frame) take the last split line on.
# - The state table at $0102 (the frame handler's state code, 11 entries) reaches the
#   sites at $5E18-$5E4E and the mapper stores at $0BEC, $5DC5, $5E21 and $5E33.
# - The game's random numbers come from LD A,R, so its random choices differ from a
#   Master System's.
name Quartet
cart E0F34FA6
hz any		; No-Intro regions USA, Europe
vector 00 io
start 0003
asm 009E0 4   ; LD DE,$8AFF; RST $08: after the title's $3000 table is written, in page 0
    rst $00
    db far_io, pg_splinit, ent_splinit
endasm
asm 00AE4 4   ; LD DE,$82FF; RST $08: all rows of the $3000 table as in $3800, register 2 stays there
    rst $00
    db far_io, pg_splend, ent_splend
endasm
asm 00AC0 4   ; LD DE,$8AFF; RST $08: the line's last move down is shown, in page 0
    rst $00
    db far_io, pg_spflush, ent_spflush
endasm
asm 00AED 4   ; LD HL,$C0CB; INC (HL): the title's next state, in page 0 (the last split line)
    rst $00
    db far_io, pg_sp3, ent_sp3
endasm
asm 00AB0 4   ; LD E,(HL); LD D,$8A; RST $08: register 10 = the title's split line, in page 0
    rst $00
    db far_io, pg_split, ent_split
endasm
site 00009   ; OUT ($BF),A
site 0000C   ; OUT ($BF),A
otir 00033   ; OUTI
site 0011A   ; IN A,($BF)
site 0016F   ; IN A,($DD)
site 0018D   ; IN A,($BF)
site 00195   ; OUT ($BF),A
site 00199   ; OUT ($BF),A
site 001A1   ; OUT ($BE),A
otir 001AE   ; OUTI
site 001BC   ; OUTI
site 001C0   ; OUT (C),A
site 001D7   ; OUT ($BE),A
site 001E4   ; OUTI
site 001FB   ; OUTI
site 00201   ; OUT (C),A
site 00224   ; OUT (C),D
otir 0025A   ; OUTI
otir 00267   ; OUTI
otir 0027D   ; OUTI
site 00289   ; OUTD
site 0028F   ; OUT ($BE),A
otir 0029A   ; OUTI
site 002B1   ; OUTI
site 002B3   ; OUTD
site 002BE   ; OTIR
site 002C1   ; OUT ($BE),A
site 002FA   ; OUT (C),D
site 002FC   ; IN A,($BE)
site 002FE   ; IN A,($BE)
site 00300   ; IN A,($BE)
site 0030A   ; OUTI
site 0030C   ; IN A,($BE)
site 0030E   ; IN A,($BE)
site 00310   ; IN A,($BE)
site 00332   ; OUT ($BE),A
site 003BC   ; OUT ($3F),A
site 003BE   ; IN A,($DD)
site 003C8   ; OUT ($3F),A
site 003CA   ; IN A,($DD)
site 003D3   ; OUT ($3F),A
site 003DD   ; IN A,($DC)
site 003E3   ; IN A,($DD)
site 0043C   ; OUT ($BE),A
site 00443   ; OUT ($BE),A
site 00447   ; IN A,($BE)
site 0044B   ; IN A,($BE)
site 00475   ; OUT ($BE),A
site 0047C   ; OUT ($BE),A
site 00484   ; OUT ($BE),A
site 0048B   ; OUT ($BE),A
site 00521   ; OUT ($BE),A
site 00528   ; OUT ($BE),A
site 00539   ; OUT ($BE),A
site 00540   ; OUT ($BE),A
site 009D2   ; OUT ($BE),A
site 009D8   ; OUT ($BE),A
site 02891   ; OUT ($BF),A
site 02894   ; OUT ($BF),A
site 028AB   ; OUTI
site 028AD   ; OUTI
site 028AF   ; OUTI
site 028B1   ; OUT ($BE),A
site 028B3   ; OUTI
site 028B5   ; OUTI
site 028B7   ; OUTI
site 028B9   ; OUT ($BE),A
site 028BB   ; OUTI
site 028BD   ; OUTI
site 028BF   ; OUTI
site 028C1   ; OUT ($BE),A
site 028C3   ; OUTI
site 028C5   ; OUTI
site 028C7   ; OUTI
site 028C9   ; OUT ($BE),A
site 028CB   ; OUTI
site 028CD   ; OUTI
site 028CF   ; OUTI
site 028D1   ; OUT ($BE),A
site 028D3   ; OUTI
site 028D5   ; OUTI
site 028D7   ; OUTI
site 028D9   ; OUT ($BE),A
site 028DB   ; OUTI
site 028DD   ; OUTI
site 028DF   ; OUTI
site 028E1   ; OUT ($BE),A
site 028E3   ; OUTI
site 028E5   ; OUTI
site 028E7   ; OUTI
site 028E9   ; OUT ($BE),A
site 02912   ; OTIR
site 02916   ; OTIR
site 03243   ; OUT ($BE),A
site 0324A   ; OUT ($BE),A
site 05E18   ; OUT ($BE),A
site 05E1C   ; OUT ($BE),A
site 05E4A   ; OUT ($BE),A
site 05E4E   ; OUT ($BE),A
site 05E6D   ; OUT ($BF),A
site 05E71   ; OUT ($BF),A
site 05E80   ; OUT ($BF),A
site 05E84   ; OUT ($BF),A
site 05EA0   ; OUT ($BE),A
site 05EAB   ; OUT ($BF),A
site 05EAF   ; OUT ($BF),A
site 05EB6   ; OTIR
site 05EDB   ; OUT ($BF),A
site 05EDF   ; OUT ($BF),A
site 05EE3   ; OUTI
site 05EE5   ; OUTI
site 05EE7   ; OUTI
site 05EE9   ; OUTI
site 05EEB   ; OUTI
site 05EED   ; OUTI
site 05EEF   ; OUTI
site 05EF1   ; OUTI
site 149B6   ; OUT ($7F),A
site 149C7   ; OUT ($7F),A
site 149E2   ; OTIR
site 149EB   ; OUT ($7F),A
site 149EF   ; OUT ($7F),A
mapst 00084   ; LD ($FFFF),A
mapst 0008C   ; LD ($FFFF),A
mapst 000CC   ; LD ($FFFF),A
mapst 000D4   ; LD ($FFFF),A
mapst 00136   ; LD ($FFFF),A
mapst 00161   ; LD ($FFFF),A
mapst 0016C   ; LD ($FFFF),A
mapst 005C0   ; LD ($FFFF),A
mapst 005EA   ; LD ($FFFF),A
mapst 008AF   ; LD ($FFFF),A
mapst 008D1   ; LD ($FFFF),A
mapst 00970   ; LD ($FFFF),A
mapst 009A7   ; LD ($FFFF),A
mapst 00BB4   ; LD ($FFFF),A
mapst 00BEC   ; LD ($FFFF),A
mapst 00C92   ; LD ($FFFF),A
mapst 00CAD   ; LD ($FFFF),A
mapst 00CD5   ; LD ($FFFF),A
mapst 00CF1   ; LD ($FFFF),A
mapst 00D5D   ; LD ($FFFF),A
mapst 00FE5   ; LD ($FFFF),A
mapst 013E0   ; LD ($FFFF),A
mapst 013F6   ; LD ($FFFF),A
mapst 02875   ; LD ($FFFF),A
mapst 02904   ; LD ($FFFF),A
mapst 03142   ; LD ($FFFF),A
mapst 0315B   ; LD ($FFFF),A
mapst 031D8   ; LD ($FFFF),A
mapst 03223   ; LD ($FFFF),A
mapst 0332F   ; LD ($FFFF),A
mapst 03383   ; LD ($FFFF),A
mapld 033A8   ; LD HL,$FFFF; LD (HL),$84
mapst 033B8   ; LD ($FFFF),A
mapld 03465   ; LD HL,$FFFF; LD (HL),$84
mapst 034FA   ; LD ($FFFF),A
mapld 03536   ; LD HL,$FFFF; LD (HL),$84
mapst 036C3   ; LD ($FFFF),A
mapst 036CB   ; LD ($FFFF),A
mapst 037A8   ; LD ($FFFF),A
mapst 037ED   ; LD ($FFFF),A
mapst 05DC5   ; LD ($FFFF),A
mapst 05E21   ; LD ($FFFF),A
mapst 05E33   ; LD ($FFFF),A
mapst 05FCF   ; LD ($FFFF),A
mapst 0648F   ; LD ($FFFF),A
mapst 0664E   ; LD ($FFFF),A
mapst 06673   ; LD ($FFFF),A
mapst 0692E   ; LD ($FFFF),A
mapst 0694E   ; LD ($FFFF),A

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Quartet (USA, Europe).cht and Quartet (USA, Europe) (Action Replay).cht, "Infinite Lives":
# RAM $C016 is the lives count, held at 9
poke "Infinite lives"
ar 00C0-1609
endpoke

# Quartet (USA, Europe).cht, "Invulnerability": RAM $C2C5 is held at $FB, and enemy hits no
# longer drain the energy number in the top row, so enemy hits do not kill the player
poke "Invincibility"
ar 00C2-C5FB
endpoke

# Quartet (USA, Europe) (Action Replay).cht, "Level Select (Replace ? With 0-5)": RAM $C00F is
# the stage. 0 space, 1 cave, 2 ice cave, 3 tech base, 4 palace, 5 grey base; other values
# draw a garbled picture
poke "Start stage ??"
ar 00C0-0F??
endpoke

# Quartet (USA, Europe) (Action Replay).cht, "Level Number (Replace ?)": RAM $C00E is the
# round number shown as RD in the top row
poke "Round number ??"
ar 00C0-0E??
endpoke

page 0 split splinit splend spflush sp3
; The title split by rows in the $3000 table. Row state in st (one byte a row): 0 stars (the
; row as in $3800), 1 title (the row from $9273 in bank 2 with bit 3 of the high byte set),
; 2-4 the split row, with its cells on tile set 2, 3 or 4 (32 tiles each, in tt). The title
; does not use these tiles; tile 256 is the blank of the "TOP" line. The split row's tiles:
; the lines above the split from the title cell's tile, the lines below from the $3800
; cell's tile, both drawn in the sprite palette. A $3800 cell in the background palette (all
; but the "TOP" line) has its pixels 0-13 made 0 and 14-15 kept: the background palette is
; $20 for 0-13, $30 and $3F for 14 and 15, the sprite palette $20, $30 and $3F at 0, 14
; and 15.
; The runtime shows a name table write at once, but a tile write only after the once-a-frame
; work converts the tile, and that work can come late in the game's frame handler, after the
; top of the next picture is drawn. So each call makes the tiles for the new split line in
; a set that no cell shows, and writes the rows for the split line of two calls before
; (pa), whose tiles are converted by then: the picture follows the game two frames late.
; When no row shows a set and none waits, the sets are cleared once.
; Runtime internals: SHADOW_PAGE 28 (the VRAM copy, pages 28-29, in slot 0 with interrupts
; off), cur_mmu (the game's slot 0 page, put back after), dirty_pages $E440 and tiles_dirty
; $E082 (part 1: the marks of tiles to convert, set as vram_put sets them).
;
; splinit: from $09E0, interrupts off, after the title's $3000 table is written: all 24 rows
; are title, and the steps that wait are split line 0, as the Master System shows the stars
; from the first frame. Writes register 10 = $FF as the game does. Returns DE = $8AFF and A = $8A, as
; the game's RST $08 leaves them; HL and BC are kept.
splinit:
        push hl
        push bc
        ld hl,st
        ld b,24
.i:     ld (hl),1
        inc hl
        djnz .i
        xor a                   ; the first two steps show line 0: all stars
        ld (pa),a
        ld (pb),a
        ld (shown),a
        ld (sa),a
        ld (sb),a
        ld a,$FF                ; the tile sets hold nothing known
        ld (xr),a
        ld (xr+1),a
        ld (xr+2),a
        pop bc
        pop hl
        ld de,$8AFF
        rst $08                 ; the game's VDP register write at $0008
        ret
; splend: from $0AE4 in the frame handler, interrupts off, at the end of the line's way back
; up, where the game shows the $3800 table (register 2 = $FF): split line 0, all stars.
; Writes register 2 = $FD: the table stays at $3000. Returns DE = $82FD.
splend: ld c,0
        call frame
        ld de,$82FD
        rst $08                 ; the game's VDP register write at $0008
        ret
; spflush: from $0AC0 in the frame handler, interrupts off, the frame after the line's last
; move down: one more step with the last split line. Then register 10 = $FF as the game
; does. Returns DE = $8AFF.
spflush:
        push hl
        ld hl,pb
        ld c,(hl)
        pop hl
        call frame
        ld de,$8AFF
        rst $08                 ; the game's VDP register write at $0008
        ret
; sp3: from $0AED, the title's next state, each frame, interrupts off: until the rows show
; the last split line, one more step with it. Then LD HL,$C0CB; INC (HL) as the game: HL and
; the flags of the INC. Keeps BC and DE.
sp3:    push bc
        ld a,(pb)
        ld c,a
        ld a,(shown)
        cp c
        call nz,frame
        pop bc
        ld hl,$C0CB
        inc (hl)
        ret
; split: from $0AB0 in the frame handler, interrupts off, HL = $C0CB, the value the game
; writes to register 10. On a Master System the line interrupt then moves the name table to
; $3800 at the end of that line: the title shows in lines 0 to (HL), the stars below. Keeps
; every register; the game then loads DE again.
split:  push af
        ld a,(hl)
        inc a                   ; the first line of stars
        jr z,.all
        cp 192
        jr c,.n
.all:   ld a,192
.n:     push bc
        ld c,a
        call frame
        pop bc
        pop af
        ret
; frame: work on the page's own stack; keeps BC, DE, HL, IX, IY.
frame:  ld (sv_sp),sp
        ld sp,stk
        push bc
        push de
        push hl
        push ix
        push iy
        call work
        pop iy
        pop ix
        pop hl
        pop de
        pop bc
        ld sp,(sv_sp)
        ret
; work: C = the first line of stars, 0-192. The mapper register $FFFF is set back as it was.
work:   ld a,c
        ld (ns),a
        ld a,($FFFF)
        ld (sv_bank),a
        ld a,$82
        rst $00
        db $13, 0               ; LD ($FFFF),A: bank 2 in slot 2
        ld a,(pa)               ; the rows for the line of two calls before
        ld (shown),a
        call rk
        xor a
        ld (row),a
.row:   ld a,(rr)               ; the state this row needs
        ld c,a
        ld a,(row)
        ld b,1
        cp c
        jr c,.want              ; above the split row: title
        ld b,0
        jr nz,.want             ; below it: stars
        ld a,(kk)
        or a
        jr z,.want              ; no title lines: stars
        ld a,(sa)
        ld b,a
.want:  ld a,(row)
        ld e,a
        ld d,0
        ld hl,st
        add hl,de
        ld a,(hl)
        cp b
        jr z,.next              ; as it was
        ld (hl),b
        ld a,b
        cp 2
        jr nc,.h
        or a
        jr z,.st
        call trow
        jr .next
.st:    call srow
        jr .next
.h:     call hrow
.next:  ld hl,row
        inc (hl)
        ld a,(hl)
        cp 24
        jr nz,.row
        ld a,(kk)               ; E not 0 when a row shows a tile set
        ld e,a
        ld a,(pb)               ; the line of the call before waits
        ld (pa),a
        ld a,(sb)
        ld (sa),a
        ld a,(ns)               ; the tiles for the new line
        ld (pb),a
        call rk
        ld a,(kk)
        or a
        jr z,.none
        ld a,(set)              ; the next set: no cell shows it, no line waits for it
        inc a
        cp 5
        jr c,.set
        ld a,2
.set:   ld (set),a
        ld (sb),a
        ld a,(rr)
        ld (row),a
        call hyb
        jr .bank
.none:  ld (sb),a               ; 0: no set
        ld a,(sa)
        or e
        jr nz,.bank             ; a row shows a set, or one waits
        ld a,(dirty)
        or a
        jr z,.bank
        xor a
        ld (dirty),a
        ld hl,obuf
        ld de,obuf+1
        ld bc,1023
        ld (hl),a
        ldir
        ld (la),a
        ld a,8
        ld (lb),a
        ld a,$FF
        ld (xr),a
        ld (xr+1),a
        ld (xr+2),a
        ld a,2
        call otile
        ld a,3
        call otile
        ld a,4
        call otile
.bank:  ld a,(sv_bank)
        rst $00
        db $13, 0               ; LD ($FFFF),A: the game's bank again
        ret
; rk: A = a split line: rr = its row (24 for line 192), kk = its lines of title in that row.
rk:     ld c,a
        and 7
        ld (kk),a
        ld a,c
        rrca
        rrca
        rrca
        and $1F
        ld (rr),a
        ret
; rowaddr: HL = (row) * 64, DE = $3000 + HL as the destination.
rowaddr:
        ld a,(row)
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ld a,h
        or $30
        ld d,a
        ld e,l
        ret
; put: buf (64 bytes) to $3000 + row * 64.
put:    call rowaddr
        ld hl,buf
        ld bc,$4001             ; 64 bytes, one run
        ld ix,64
        ld iy,64
        ld a,1                  ; the source as mapped now: this page
        jp jt_vwrite
; tcopy: tbuf = the title row from $9273 (bank 2 in slot 2), as the game wrote it to $3800.
tcopy:  call rowaddr
        ld de,$9273
        add hl,de
        ld de,tbuf
        ld bc,64
        ldir
        ret
; scopy: sbuf = the row of the $3800 table, from the VRAM copy.
scopy:  call rowaddr
        ld a,h
        or $18
        ld h,a                  ; $1800 + row * 64 in page 29
        ld a,29
        db $ED,$92,$50          ; nextreg $50,a: VRAM $2000-$3FFF in slot 0
        ld de,sbuf
        ld bc,64
        ldir
        ld a,(cur_mmu+0)
        db $ED,$92,$50          ; nextreg $50,a: the game's page back in slot 0
        ret
; trow: a row of title, bit 3 of each high byte set.
trow:   call tcopy
        ld hl,tbuf
        ld de,buf
        ld b,32
1:      ld a,(hl)
        ld (de),a
        inc hl
        inc de
        ld a,(hl)
        or $08
        ld (de),a
        inc hl
        inc de
        djnz 1B
        jp put
; srow: a row of stars, as in $3800.
srow:   call scopy
        ld hl,sbuf
        ld de,buf
        ld bc,64
        ldir
        jp put
; hrow: the split row's cells on tile set B (2-4), in the sprite palette.
hrow:   ld a,b
        call tset
        ld de,buf
        ld b,32
1:      ld a,(hl)
        ld (de),a
        inc hl
        inc de
        ld a,(hl)
        or $08
        ld (de),a
        inc hl
        inc de
        djnz 1B
        jp put
; tset: HL = the tile numbers of set A (2-4) in tt.
tset:   sub 2
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl               ; 64 bytes a set
        ld de,tt
        add hl,de
        ret
; hyb: the split row's 32 tiles into obuf and tile set (set). Line y of tile c comes from the
; title cell for y < kk, else from the $3800 cell. The set holds the tiles of row xr, kk xk
; from two calls before: in the same row only lines xk to kk (or kk to xk) change, and only
; those are made and written.
hyb:    ld a,(set)
        sub 2
        ld e,a
        ld d,0
        ld hl,xr
        add hl,de
        ld a,(rr)
        ld b,0                  ; lines 0 to 8 for another row
        ld c,8
        cp (hl)
        ld (hl),a
        ld hl,xk
        add hl,de
        ld a,(kk)
        jr nz,.lim
        ld b,(hl)               ; the same row: between the old kk and the new
        ld c,a
        cp b
        jr nc,.lim
        ld c,b
        ld b,a
.lim:   ld (hl),a
        ld a,b
        ld (la),a
        ld a,c
        ld (lb),a
        cp b
        ret z                   ; the set already holds these tiles
        call tcopy
        call scopy
        ld a,1
        ld (dirty),a
        ld ix,tbuf
        ld iy,sbuf
        ld a,(la)
        add a,a
        add a,a
        ld e,a
        ld d,0
        ld hl,obuf
        add hl,de
        ld b,32
.cell:  push hl
        ld a,(la)
        ld c,a
.line:  ld a,(kk)
        cp c
        jr z,.lo
        jr c,.lo
        ld e,(ix+0)             ; above the split: the title cell
        ld a,(ix+1)
        call pline
        jr .lnx
.lo:    ld e,(iy+0)             ; below it: the $3800 cell
        ld a,(iy+1)
        call pline
        bit 3,(iy+1)
        jr nz,.lnx              ; already in the sprite palette
        dec hl                  ; pixels 0-13 to 0, 14 and 15 kept
        ld a,(hl)
        dec hl
        and (hl)
        dec hl
        and (hl)
        ld (hl),a
        inc hl
        ld (hl),a
        inc hl
        ld (hl),a               ; planes 1-3 = m = p1 & p2 & p3
        dec hl
        dec hl
        dec hl
        and (hl)
        ld (hl),a               ; plane 0 = p0 & m
        inc hl
        inc hl
        inc hl
        inc hl
.lnx:   inc c
        ld a,(lb)
        cp c
        jr nz,.line
        pop hl
        ld de,32
        add hl,de
        inc ix
        inc ix
        inc iy
        inc iy
        djnz .cell
        ld a,(cur_mmu+0)
        db $ED,$92,$50          ; nextreg $50,a: the game's page back in slot 0
        ld a,(set)
; otile: lines la to lb-1 of each tile in obuf into tile set A (2 or 3), straight into the
; VRAM copy, with each tile's bit in dirty_pages and tiles_dirty set, as the runtime's data
; port write does (vram_put): the once-a-frame work converts them. Interrupts are off.
otile:  ld (oset),a
        ld a,(la)
        add a,a
        add a,a
        ld (lofs),a
        ld b,a
        ld a,(lb)
        add a,a
        add a,a
        sub b
        ld (lnn),a              ; bytes a tile
        xor a
        ld (oc),a
.t:     ld a,(oset)
        call tset
        ld a,(oc)
        add a,a
        ld e,a
        ld d,0
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
1:      push hl                 ; HL = the tile
        ld a,l
        and 7
        ld b,a
        ld a,1
        jr z,3F
2:      add a,a
        djnz 2B
3:      ld e,a                  ; its bit
        srl h
        rr l
        srl h
        rr l
        srl h
        rr l
        ld a,l                  ; its byte: tile / 8, the VRAM address's high byte
        ld hl,$E440             ; dirty_pages
        add a,l
        ld l,a
        ld a,e
        or (hl)
        ld (hl),a
        pop hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl               ; the tile's VRAM address
        ld a,(lofs)
        or l
        ld l,a
        ld a,h
        rlca
        rlca
        rlca
        and 1
        add a,28
        db $ED,$92,$50          ; nextreg $50,a: the VRAM copy's page in slot 0
        ld a,h
        and $1F
        ld d,a
        ld e,l
        ld a,(oc)
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ld bc,obuf
        add hl,bc
        ld a,(lofs)
        ld c,a
        ld b,0
        add hl,bc               ; the lines in obuf
        ld a,(lnn)
        ld c,a
        ldir
        ld hl,oc
        inc (hl)
        ld a,(hl)
        cp 32
        jr nz,.t
        ld a,(cur_mmu+0)
        db $ED,$92,$50          ; nextreg $50,a: the game's page back in slot 0
        ld a,1
        ld ($E082),a            ; tiles_dirty
        ret
; pline: line C of the tile of the cell E (low byte), A (high byte) from the VRAM copy, with
; the cell's flips, to (HL); HL += 4. The VRAM copy's page stays in slot 0. Keeps BC, IX, IY.
pline:  push bc
        ld b,a
        ld a,c
        bit 2,b
        jr z,1F
        xor 7                   ; vertical flip
1:      add a,a
        add a,a
        ld c,a                  ; the line's offset in the tile
        ld a,e
        and 7
        rrca
        rrca
        rrca
        or c
        ld c,a                  ; address low byte
        ld a,e
        rrca
        rrca
        rrca
        and $1F
        bit 0,b
        jr z,2F
        or $20                  ; tiles 256-511
2:      ld d,a
        rlca
        rlca
        rlca
        and 1
        add a,28
        db $ED,$92,$50          ; nextreg $50,a: the VRAM copy's page in slot 0
        ld a,d
        and $1F
        ld d,a
        ld e,c
        bit 1,b
        jr nz,.mir
        ex de,hl
        ldi
        ldi
        ldi
        ldi
        ex de,hl
        pop bc
        ret
.mir:   ld b,4                  ; horizontal flip: each byte's bits reversed
3:      ld a,(de)
        db $ED,$24              ; mirror a
        ld (hl),a
        inc de
        inc hl
        djnz 3B
        pop bc
        ret
st:     ds 24
pa:     db 192
pb:     db 192
sa:     db 0
sb:     db 0
shown:  db 192
ns:     db 0
set:    db 2
row:    db 0
rr:     db 0
kk:     db 0
dirty:  db 0
sv_bank: db 0
sv_sp:  dw 0
la:     db 0
lb:     db 8
oset:   db 0
lofs:   db 0
lnn:    db 0
oc:     db 0
xr:     db $FF, $FF, $FF
xk:     db 0, 0, 0
tt:
        dw 349, 350, 351, 352, 353, 354, 355, 356   ; set 2
        dw 357, 358, 359, 360, 361, 362, 363, 364
        dw 365, 366, 367, 368, 369, 370, 371, 372
        dw 373, 374, 375, 376, 377, 378, 379, 380
        dw 241, 242, 243, 244, 245, 246, 247, 248   ; set 3
        dw 249, 250, 251, 252, 253, 254, 255, 257
        dw 258, 259, 260, 261, 262, 263, 264, 265
        dw 266, 267, 268, 269, 270, 271, 272, 273
        dw 274, 275, 276, 277, 278, 279, 280, 281   ; set 4
        dw 282, 283, 284, 285, 286, 287, 289, 290
        dw 291, 292, 293, 294, 295, 296, 297, 298
        dw 299, 300, 301, 302, 303, 314, 315, 316
buf:    ds 64
tbuf:   ds 64
sbuf:   ds 64
obuf:   ds 1024
        ds 64
stk:
endpage
