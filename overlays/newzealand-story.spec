# NewZealand Story, The (Europe), CRC32 C660FF34, 256K, Sega mapper.
# Drafted by tools/mkspec.py from the sitescan output with a 600 s reference I/O log and entry
# points for the screens the log did not reach, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the io vector, and the game starts at
#   $0003. The game has no RST $00 and no jump to $0000 of its own.
# - The interrupt handler at $0038 jumps through the word at $DEBF ($7B1C, $7B55 or $7C40), and
#   the foreground through the word at $DEBD ($7C27, $7C2F or $7C38); the routines at $6D56-$6D95
#   store them.
# - All code runs from banks 0, 1 and 2. Slot 2 holds bank 2 whenever code runs there; the other
#   banks are graphics, maps and other data.
# - $737D (LD (HL),C) writes $00, $01 and $02 to $FFFD-$FFFF at power-on, the mapping the
#   runtime starts with, and is left as it is.
# - $1577 writes the bit-reverse table into cart bytes $0100-$01FF, which already hold it: the
#   same values, so the store at $1582 is left as it is.
# - $7385 encodes the text at $6F43-$71DB in place (SUB $37) at power-on. A Master System cart
#   ignores the writes and the ending ($7225) reads the text as the cart has it. The store at
#   $7394 is taken out, so the text stays as the cart has it on the Next too.
# - The two HALTs ($7C6C, $7C79) wait for the button state that the interrupt handler writes to
#   $DDBB, and need no patch.
# - $3418 waits E x 65536 passes of DEC HL; LD A,H; OR L; JR NZ (26 cycles a pass). The
#   TecMagik logo ($73FB) and the story screen ($6E4A) wait with E = 6, about 2.9 s on a
#   Master System, and the level card ($77D1) with E = 3. On the Next the loop ran about 8
#   times faster and the logo showed for about 30 frames. $3418 jumps to dwait, in the unused
#   $FF bytes at $004A-$0063, which far-calls page 0 dstart, then dstep until the Next's line
#   counter has run E x 7473 lines (65536 x 26 / 228 cycles a line). When the game has
#   interrupts on, they stay on during the wait and come in dwait's own instructions, outside
#   $2000-$3FFF: dwait turns them off before each far call, and the entries return with them
#   off and A = 1 when the game had them on, for dwait to turn them on again. Interrupts taken
#   in the far call or in the page ran the game's handler with the page still in $2000-$3FFF,
#   and the game crashed.
# - $2F43 fills the name table with the word in DE, 3 passes of 256 words, called directly
#   ($2F70, $7492, $B5FA) and through $2F40 and $2F6A. Some callers have interrupts on, and
#   the game's handler at $7C40 writes register 8 through the control port, which moves the
#   VDP address. On a Master System the fill ends before the next interrupt; on the Next the
#   trapped loop took about 3 frames, the interrupt came in the middle and the last 8 rows
#   (the high-score table after a game over) were not cleared. $2F43 far-calls page 1 nfill,
#   which writes the 1536 bytes with jt_vwrite; the cave turns interrupts off for the far
#   call, as dwait does, and on again after it when the game had them on.
# - $8F9A, $8FC1 and $8FE8 (bank 2, also entered at $8F95, $8F9E, $8FC5 and $8FEC) upload 128
#   bytes of the player's tiles to VRAM $0240, $01C0 and $0140, with two control writes and
#   interrupts on. The game's handler reads the status port, which clears the control latch,
#   and writes the sprite table. On a Master System the upload ends before the next
#   interrupt; on the Next, at a round start where the frame overruns, the interrupt came
#   between the two control writes, the block went to $0041 and the score's digit tiles 2-6
#   were wrong until the next round start. Each upload from its LD B,$80 is a cave that
#   far-calls a page 1 entry (up240, up1c0, up140), which writes the block with jt_vwrite;
#   the cave turns interrupts off for the far call, as dwait does, and on again after it
#   when the game had them on.
name The NewZealand Story
cart C660FF34
hz 50		; No-Intro region Europe
vector 00 io
start 0003
asm 07394 1   ; LD (HL),A: the store into the cart's text (see the header)
endasm
asm 03418 3   ; LD HL,$0000: the delay loop (see the header) jumps to dwait
    jp dwait
endasm
label dwait 0004A
asm 0004A 26  ; unused $FF bytes after the interrupt vector: dwait
    ld a,i
    di
    rst $00
    db far_io, pg_dstart, ent_dstart
dl: di
    rst $00
    db far_io, pg_dstep, ent_dstep
    jr c,dx
    or a
    jr z,dl
    ei
    jr dl
dx: or a
    jr z,dz
    ei
dz: xor a
    ret
endasm

asm 02F43 26  ; the name table fill (see the header) far-calls page 1 nfill
    ld a,i
    di
    push af
    rst $00
    db far_io, pg_nfill, ent_nfill
    pop af
    jp po,nf_x
    ei
nf_x: ld a,d
    ld bc,0
    ret
endasm

asm 08FAB 22  ; LD B,$80: the tile upload (see the header) far-calls page 1 up240
    ld a,i
    di
    rst $00
    db far_io, pg_up240, ent_up240
    or a
    jr z,up240_x
    ei
up240_x: dec hl
    ld a,(hl)                ; A = the last byte written, as the game's loop leaves it
    inc hl
    ret
endasm

asm 08FD2 22  ; LD B,$80: the tile upload (see the header) far-calls page 1 up1c0
    ld a,i
    di
    rst $00
    db far_io, pg_up1c0, ent_up1c0
    or a
    jr z,up1c0_x
    ei
up1c0_x: dec hl
    ld a,(hl)                ; A = the last byte written, as the game's loop leaves it
    inc hl
    ret
endasm

asm 08FF9 22  ; LD B,$80: the tile upload (see the header) far-calls page 1 up140
    ld a,i
    di
    rst $00
    db far_io, pg_up140, ent_up140
    or a
    jr z,up140_x
    ei
up140_x: dec hl
    ld a,(hl)                ; A = the last byte written, as the game's loop leaves it
    inc hl
    ret
endasm

page 0 dstart dstep
; dstart, dstep: in place of the loop at $3418 (E x 65536 passes of 26 cycles at 3.55 MHz, 228
; cycles a line), which waits E x 7473 lines (E = 0 is 256 units, as the loop). The cave
; dwait calls dstart, then dstep until it returns carry: each dstep adds the lines drawn
; since the last read (NextRegs $1E and $1F, modulo 311, the 50 Hz frame), so interrupts
; taken between the calls still count. dwait calls both with interrupts off; dstart gets
; the game's interrupt state as P/V from dwait's LD A,I and keeps it in ie. Both return with
; interrupts off and A = 1 when the game had them on (0 when off), and dwait turns them on
; again in the game's own code. Both run on the page's own stack.
; dstart keeps BC, DE and HL. dstep keeps BC and D: no carry before the end, with HL and E
; kept; carry at the end, with HL = 0 and E = 0, as the loop leaves them.
dstart: ld a,0                  ; P/V: the game's IFF2, from dwait's LD A,I
        jp po,ds1
        inc a
ds1:    ld (ie),a               ; 1: interrupts were on
        ld (gsp),sp
        ld sp,stk_top
        push hl
        ld a,e
        ld (units),a
        ld hl,7473
        ld (left),hl
        push bc
        call rdln
        pop bc
        ld (lprev),hl
        pop hl
        ld sp,(gsp)
        ld a,(ie)
        ret

dstep:  di
        ld (gsp),sp
        ld sp,stk_top
        push bc
        push de
        push hl
        call rdln
        ld de,(lprev)
        ld (lprev),hl
        or a
        sbc hl,de               ; the lines since the last read
        jr nc,d_pos
        ld de,311
        add hl,de
d_pos:  ex de,hl
        ld hl,(left)
        or a
        sbc hl,de
        jr c,d_unit
        jr z,d_unit
        ld (left),hl
        jr d_nc
d_unit: ld hl,units             ; this unit is over
        dec (hl)
        jr z,d_end
        ld hl,7473
        ld (left),hl
d_nc:   pop hl
        pop de
        pop bc
        ld sp,(gsp)
        ld a,(ie)
        or a                    ; no carry: not yet
        ret
d_end:  pop hl
        pop de
        pop bc
        ld e,0
        ld hl,0
        ld sp,(gsp)
        ld a,(ie)
        scf                     ; carry: the wait is over
        ret

; rdln: HL = the line the Next draws (0-310), read twice until both reads agree. Changes A,
; F, BC. Called with interrupts off.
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
units:  db 0
gsp:    dw 0
ie:     db 0
        ds 32
stk_top:
endpage

page 1 nfill up240 up1c0 up140
; nfill: in place of the fill at $2F43, which writes the word in DE (E first) to the 32x24
; name table at $3800, 3 passes of 256 words. The cave calls it with interrupts off, so the
; 1536 bytes go to VRAM with no game interrupt in the middle, as on a Master System where
; the fill ends before the next frame. Keeps BC, DE, HL, IX and IY; the cave sets A = D and
; BC = 0, as the game's loop leaves them. Runs on the page's own stack.
nfill:  ld (nf_sp),sp
        ld sp,nf_top
        push bc
        push de
        push hl
        push ix
        push iy
        ld hl,nf_buf            ; one row: 32 copies of the word
        ld b,32
nf_1:   ld (hl),e
        inc hl
        ld (hl),d
        inc hl
        djnz nf_1
        ld hl,nf_buf
        ld de,$3800
        ld bc,$4018             ; 24 runs of 64 bytes
        ld ix,0                 ; every run from the same row
        ld iy,64
        ld a,1                  ; the source as mapped now: nf_buf
        call jt_vwrite
        pop iy
        pop ix
        pop hl
        pop de
        pop bc
        ld sp,(nf_sp)
        ret

; up240, up1c0, up140: in place of the uploads at $8FAB, $8FD2 and $8FF9, which write 128
; bytes from HL to VRAM $0240, $01C0 and $0140. The caves call them with interrupts off and
; the game's interrupt state as P/V from LD A,I, so the block goes to VRAM with no game
; interrupt between the control writes and the data. The source is read as the game sees it
; ($8FD2 reads from $3D54 up). Return HL + 128, B = 0, C, DE, IX and IY kept, interrupts
; off and A = 1 when the game had them on (0 when off). Run on the page's own stack.
up240:  ld (up_de),de
        ld de,$0240
        jr up
up1c0:  ld (up_de),de
        ld de,$01C0
        jr up
up140:  ld (up_de),de
        ld de,$0140
up:     ld a,0                  ; P/V: the game's IFF2, from the cave's LD A,I
        jp po,up_1
        inc a
up_1:   ld (up_ie),a
        ld (nf_sp),sp
        ld sp,nf_top
        push bc
        push ix
        push iy
        ld bc,$8001             ; one run of 128 bytes
        ld ix,128
        ld iy,128
        xor a                   ; the source as the game sees it
        call jt_vwrite
        ld de,128
        add hl,de
        pop iy
        pop ix
        pop bc
        ld b,0
        ld de,(up_de)
        ld sp,(nf_sp)
        ld a,(up_ie)
        ret

nf_sp:  dw 0
up_de:  dw 0
up_ie:  db 0
nf_buf: ds 64
        ds 32
nf_top:
endpage
site 00039   ; IN A,($BF)
site 00202   ; OUT ($BF),A
site 00206   ; OUT ($BF),A
site 00209   ; OUT ($BE),A
site 01590   ; OUT ($BF),A
site 01594   ; OUT ($BF),A
site 015A5   ; OUT ($BE),A
site 015AA   ; OUT ($BE),A
site 015AF   ; OUT ($BE),A
site 015B4   ; OUT ($BE),A
site 015B9   ; OUT ($BE),A
site 015BE   ; OUT ($BE),A
site 015C3   ; OUT ($BE),A
site 015C8   ; OUT ($BE),A
site 015CD   ; OUT ($BE),A
site 015D2   ; OUT ($BE),A
site 015D7   ; OUT ($BE),A
site 015DC   ; OUT ($BE),A
site 015E1   ; OUT ($BE),A
site 015E6   ; OUT ($BE),A
site 015EB   ; OUT ($BE),A
site 015F0   ; OUT ($BE),A
site 015F5   ; OUT ($BE),A
site 015FA   ; OUT ($BE),A
site 015FF   ; OUT ($BE),A
site 01604   ; OUT ($BE),A
site 01609   ; OUT ($BE),A
site 0160E   ; OUT ($BE),A
site 01613   ; OUT ($BE),A
site 01618   ; OUT ($BE),A
site 0161D   ; OUT ($BE),A
site 01622   ; OUT ($BE),A
site 01627   ; OUT ($BE),A
site 0162C   ; OUT ($BE),A
site 01631   ; OUT ($BE),A
site 01636   ; OUT ($BE),A
site 0163B   ; OUT ($BE),A
site 01640   ; OUT ($BE),A
site 0164B   ; OUT ($BF),A
site 0164F   ; OUT ($BF),A
site 0165D   ; OUTI
site 0165F   ; OUTI
site 01661   ; OUTI
site 01663   ; OUTI
site 01665   ; OUTI
site 01667   ; OUTI
site 01669   ; OUTI
site 0166B   ; OUTI
site 0166D   ; OUTI
site 0166F   ; OUTI
site 01671   ; OUTI
site 01673   ; OUTI
site 01675   ; OUTI
site 01677   ; OUTI
site 01679   ; OUTI
site 0167B   ; OUTI
site 0167D   ; OUTI
site 0167F   ; OUTI
site 01681   ; OUTI
site 01683   ; OUTI
site 01685   ; OUTI
site 01687   ; OUTI
site 01689   ; OUTI
site 0168B   ; OUTI
site 0168D   ; OUTI
site 0168F   ; OUTI
site 01691   ; OUTI
site 01693   ; OUTI
site 01695   ; OUTI
site 01697   ; OUTI
site 01699   ; OUTI
site 0169B   ; OUTI
site 016AC   ; OUT ($BF),A
site 016B0   ; OUT ($BF),A
site 016B7   ; OUTI
site 016B9   ; OUTI
site 016BB   ; OUTI
site 016BD   ; OUTI
site 016BF   ; OUTI
site 016C1   ; OUTI
site 016C3   ; OUTI
site 016C5   ; OUTI
site 016C7   ; OUTI
site 016C9   ; OUTI
site 016CB   ; OUTI
site 016CD   ; OUTI
site 016CF   ; OUTI
site 016D1   ; OUTI
site 016D3   ; OUTI
site 016D5   ; OUTI
site 016D7   ; OUTI
site 016D9   ; OUTI
site 016DB   ; OUTI
site 016DD   ; OUTI
site 016DF   ; OUTI
site 016E1   ; OUTI
site 016E3   ; OUTI
site 016E5   ; OUTI
site 016E7   ; OUTI
site 016E9   ; OUTI
site 016EB   ; OUTI
site 016ED   ; OUTI
site 016EF   ; OUTI
site 016F1   ; OUTI
site 016F3   ; OUTI
site 016F5   ; OUTI
site 016F7   ; OUTI
site 016F9   ; OUTI
site 016FB   ; OUTI
site 016FD   ; OUTI
site 016FF   ; OUTI
site 01701   ; OUTI
site 01703   ; OUTI
site 01705   ; OUTI
site 01707   ; OUTI
site 01709   ; OUTI
site 0170B   ; OUTI
site 0170D   ; OUTI
site 0170F   ; OUTI
site 01711   ; OUTI
site 01713   ; OUTI
site 01715   ; OUTI
site 01717   ; OUTI
site 01719   ; OUTI
site 0171B   ; OUTI
site 0171D   ; OUTI
site 0171F   ; OUTI
site 01721   ; OUTI
site 01723   ; OUTI
site 01725   ; OUTI
site 01727   ; OUTI
site 01729   ; OUTI
site 0172B   ; OUTI
site 0172D   ; OUTI
site 0172F   ; OUTI
site 01731   ; OUTI
site 01733   ; OUTI
site 01735   ; OUTI
site 01739   ; OUT ($BF),A
site 0173C   ; OUT ($BF),A
site 01743   ; OUTI
site 01746   ; OUTI
site 01749   ; OUTI
site 0174C   ; OUTI
site 0174F   ; OUTI
site 01752   ; OUTI
site 01755   ; OUTI
site 01758   ; OUTI
site 0175B   ; OUTI
site 0175E   ; OUTI
site 01761   ; OUTI
site 01764   ; OUTI
site 01767   ; OUTI
site 0176A   ; OUTI
site 0176D   ; OUTI
site 01770   ; OUTI
site 01773   ; OUTI
site 01776   ; OUTI
site 01779   ; OUTI
site 0177C   ; OUTI
site 0177F   ; OUTI
site 01782   ; OUTI
site 01785   ; OUTI
site 01788   ; OUTI
site 0178B   ; OUTI
site 0178E   ; OUTI
site 01791   ; OUTI
site 01794   ; OUTI
site 01797   ; OUTI
site 0179A   ; OUTI
site 0179D   ; OUTI
site 017A0   ; OUTI
site 017B0   ; OUT ($BF),A
site 017B4   ; OUT ($BF),A
site 017BB   ; OUTI
site 017BD   ; OUTI
site 017BF   ; OUTI
site 017C1   ; OUTI
site 017C3   ; OUTI
site 017C5   ; OUTI
site 017C7   ; OUTI
site 017C9   ; OUTI
site 017CB   ; OUTI
site 017CD   ; OUTI
site 017CF   ; OUTI
site 017D1   ; OUTI
site 017D3   ; OUTI
site 017D5   ; OUTI
site 017D7   ; OUTI
site 017D9   ; OUTI
site 017DB   ; OUTI
site 017DD   ; OUTI
site 017E2   ; OUTD
site 017E4   ; OUTD
site 017E6   ; OUTD
site 017E8   ; OUTD
site 017EA   ; OUTD
site 017EC   ; OUTD
site 017EE   ; OUTD
site 017F0   ; OUTD
site 017F2   ; OUTD
site 017F4   ; OUTD
site 017F6   ; OUTD
site 017F8   ; OUTD
site 017FA   ; OUTD
site 017FC   ; OUTD
site 017FE   ; OUTD
site 01800   ; OUTD
site 01802   ; OUTD
site 01804   ; OUTD
site 01806   ; OUTD
site 01808   ; OUTD
site 0180A   ; OUTD
site 0180C   ; OUTD
site 0180E   ; OUTD
site 01810   ; OUTD
site 01812   ; OUTD
site 01814   ; OUTD
site 01816   ; OUTD
site 01818   ; OUTD
site 0181A   ; OUTD
site 0181C   ; OUTD
site 0181E   ; OUTD
site 01820   ; OUTD
site 01822   ; OUTD
site 01824   ; OUTD
site 01826   ; OUTD
site 01828   ; OUTD
site 0182A   ; OUTD
site 0182C   ; OUTD
site 0182E   ; OUTD
site 01830   ; OUTD
site 01832   ; OUTD
site 01834   ; OUTD
site 01836   ; OUTD
site 01838   ; OUTD
site 0183A   ; OUTD
site 0183C   ; OUTD
site 01840   ; OUT ($BF),A
site 01843   ; OUT ($BF),A
site 0184B   ; OUTI
site 0184E   ; OUTI
site 01851   ; OUTI
site 01854   ; OUTI
site 01857   ; OUTI
site 0185A   ; OUTI
site 0185D   ; OUTI
site 01860   ; OUTI
site 01863   ; OUTI
site 01866   ; OUTI
site 01869   ; OUTI
site 0186C   ; OUTI
site 0186F   ; OUTI
site 01872   ; OUTI
site 01875   ; OUTI
site 01878   ; OUTI
site 0187B   ; OUTI
site 0187E   ; OUTI
site 01881   ; OUTI
site 01884   ; OUTI
site 01887   ; OUTI
site 0188A   ; OUTI
site 0188D   ; OUTI
site 01890   ; OUTI
site 01893   ; OUTI
site 01896   ; OUTI
site 01899   ; OUTI
site 0189C   ; OUTI
site 0189F   ; OUTI
site 018A2   ; OUTI
site 018A5   ; OUTI
site 018A8   ; OUTI
site 018AB   ; OUTI
site 018AE   ; OUTI
site 018B1   ; OUTI
site 018B4   ; OUTI
site 018BF   ; OUTD
site 018C2   ; OUTD
site 018C5   ; OUTD
site 018C8   ; OUTD
site 018CB   ; OUTD
site 018CE   ; OUTD
site 018D1   ; OUTD
site 018D4   ; OUTD
site 018D7   ; OUTD
site 018DA   ; OUTD
site 018DD   ; OUTD
site 018E0   ; OUTD
site 018E3   ; OUTD
site 018E6   ; OUTD
site 018E9   ; OUTD
site 018EC   ; OUTD
site 018EF   ; OUTD
site 018F2   ; OUTD
site 018F5   ; OUTD
site 018F8   ; OUTD
site 018FB   ; OUTD
site 018FE   ; OUTD
site 01901   ; OUTD
site 02F63   ; OUT ($BF),A
site 02F67   ; OUT ($BF),A
site 02F7B   ; OUT ($BF),A
site 02F7F   ; OUT ($BF),A
site 02F84   ; OUT ($BF),A
site 02F88   ; OUT ($BF),A
site 02FB7   ; OUT ($BE),A
site 03106   ; OUT ($BF),A
site 0310B   ; OUT ($BF),A
site 03121   ; OUT ($BE),A
site 03127   ; OUT ($BE),A
site 033B9   ; OUT ($BF),A
site 033BE   ; OUT ($BF),A
site 033C1   ; OUT ($BE),A
site 033C6   ; OUT ($BE),A
site 033E0   ; OUT ($BF),A
site 033E5   ; OUT ($BF),A
site 033E8   ; OUT ($BE),A
site 033ED   ; OUT ($BE),A
site 03401   ; OUT ($BF),A
site 03405   ; OUT ($BF),A
site 0340E   ; OUT ($BF),A
site 03412   ; OUT ($BF),A
site 0345E   ; OUT ($BF),A
site 03462   ; OUT ($BF),A
site 0347A   ; OUT ($BE),A
site 0347E   ; OUT ($BE),A
site 03482   ; OUT ($BE),A
site 03485   ; OUT ($BE),A
site 034B7   ; OUT ($BF),A
site 034BB   ; OUT ($BF),A
site 034D4   ; OUT ($BE),A
site 034D7   ; OUT ($BE),A
site 034DB   ; OUT ($BE),A
site 034DD   ; OUT ($BE),A
site 0350F   ; OUT ($BF),A
site 03513   ; OUT ($BF),A
site 0352C   ; OUT ($BE),A
site 03530   ; OUT ($BE),A
site 03532   ; OUT ($BE),A
site 03534   ; OUT ($BE),A
site 03566   ; OUT ($BF),A
site 0356A   ; OUT ($BF),A
site 03572   ; OUT ($BE),A
site 0358E   ; OUT ($BF),A
site 03592   ; OUT ($BF),A
site 0359C   ; OUT ($BE),A
site 035A0   ; OUT ($BE),A
site 035A2   ; OUT ($BE),A
site 035A4   ; OUT ($BE),A
site 035C5   ; OUT ($BF),A
site 035C9   ; OUT ($BF),A
site 03600   ; OUT ($BE),A
site 03606   ; OUT ($BE),A
site 0360C   ; OUT ($BE),A
site 03612   ; OUT ($BE),A
site 03683   ; OUT ($BF),A
site 03687   ; OUT ($BF),A
site 036A0   ; OUT ($BE),A
site 036A6   ; OUT ($BE),A
site 036AC   ; OUT ($BE),A
site 036B2   ; OUT ($BE),A
site 036F0   ; OUT ($BF),A
site 036F4   ; OUT ($BF),A
site 0370D   ; OUT ($BE),A
site 03713   ; OUT ($BE),A
site 03719   ; OUT ($BE),A
site 0371F   ; OUT ($BE),A
site 0377B   ; OUT ($BF),A
site 0377F   ; OUT ($BF),A
site 0379A   ; OUT ($BE),A
site 037A0   ; OUT ($BE),A
site 037A6   ; OUT ($BE),A
site 037AC   ; OUT ($BE),A
site 037DD   ; OUT ($BF),A
site 037E1   ; OUT ($BF),A
site 037EB   ; OUT ($BE),A
site 037EF   ; OUT ($BE),A
site 037F3   ; OUT ($BE),A
site 037F7   ; OUT ($BE),A
site 03801   ; OUT ($BF),A
site 03805   ; OUT ($BF),A
site 0380E   ; OUT ($BE),A
site 0381E   ; OUT ($BE),A
site 0382E   ; OUT ($BE),A
site 0383F   ; OUT ($BE),A
site 04AEB   ; OUT ($BF),A
site 04AEE   ; OUT ($BF),A
site 04AF5   ; OUT ($BF),A
site 04AF9   ; OUT ($BF),A
site 04B02   ; OUT ($BE),A
site 04B0C   ; OUT ($BF),A
site 04B10   ; OUT ($BF),A
site 04B16   ; OUT ($BE),A
site 04B21   ; OUT ($BF),A
site 04B25   ; OUT ($BF),A
site 0503F   ; OUT ($BF),A
site 05042   ; OUT ($BF),A
site 05071   ; OUT ($BE),A
site 0509A   ; OUT ($BF),A
site 0509D   ; OUT ($BF),A
site 05102   ; OUT ($BE),A
site 05279   ; OUT ($7F),A
site 05329   ; OUT ($7F),A
site 05332   ; OUT ($7F),A
site 05341   ; OUT ($7F),A
site 0534B   ; OUT ($7F),A
site 05354   ; OUT ($7F),A
site 05363   ; OUT ($7F),A
site 0536D   ; OUT ($7F),A
site 05376   ; OUT ($7F),A
site 05385   ; OUT ($7F),A
site 05390   ; OUT ($7F),A
site 0539D   ; OUT ($7F),A
site 053A6   ; OUT ($7F),A
site 053B1   ; OUT ($7F),A
site 053C1   ; OUT ($7F),A
site 053CA   ; OUT ($7F),A
site 053CE   ; OUT ($7F),A
site 053E0   ; OUT ($7F),A
site 053E8   ; OUT ($7F),A
site 06D65   ; OUT ($BF),A
site 06D69   ; OUT ($BF),A
site 06D6D   ; OUT ($BF),A
site 06D71   ; OUT ($BF),A
site 06D75   ; OUT ($BF),A
site 06D79   ; OUT ($BF),A
site 06DB9   ; OUT ($BF),A
site 06DBD   ; OUT ($BF),A
site 06DC6   ; OUT ($BE),A
site 06DCC   ; OUT ($BE),A
site 06E52   ; OUT ($BF),A
site 06E55   ; OUT ($BF),A
site 06E63   ; OUT ($BE),A
site 06E68   ; OUT ($BE),A
site 06E72   ; OUT ($BF),A
site 06E75   ; OUT ($BF),A
site 06E80   ; OUT ($BE),A
site 06E82   ; OUT ($BE),A
site 06EBF   ; OUT ($BF),A
site 06EC3   ; OUT ($BF),A
site 06ECC   ; OUT ($BF),A
site 06ED0   ; OUT ($BF),A
site 06EDB   ; OUT ($BE),A
site 06EE0   ; OUT ($BE),A
site 06EE6   ; OUT ($BE),A
site 06EEC   ; OUT ($BE),A
site 06F2C   ; OUT ($BF),A
site 06F30   ; OUT ($BF),A
site 06F36   ; OUT ($BE),A
site 06F3C   ; OUT ($BE),A
site 072E0   ; OUT ($BF),A
site 072E3   ; OUT ($BF),A
site 072EE   ; OUT ($BE),A
site 072F1   ; OUT ($BE),A
site 07317   ; OUT ($BF),A
site 0731B   ; OUT ($BF),A
site 0732C   ; OUT ($BE),A
site 07337   ; OUT ($BE),A
site 0733B   ; OUT ($BF),A
site 0733E   ; OUT ($BF),A
site 07357   ; OUT ($BE),A
site 0735E   ; OUT ($BE),A
site 073D2   ; OUT ($BF),A
site 073D6   ; OUT ($BF),A
site 073DC   ; OUT ($BE),A
site 073E1   ; OUT ($BE),A
site 073F0   ; OUT ($BF),A
site 073F4   ; OUT ($BF),A
site 07441   ; OUT ($BF),A
site 07445   ; OUT ($BF),A
site 074B1   ; OUT ($BF),A
site 074B5   ; OUT ($BF),A
site 074DA   ; OUT ($BF),A
site 074DE   ; OUT ($BF),A
site 07517   ; OUT ($BF),A
site 0751A   ; OUT ($BF),A
site 0752F   ; OUT ($BE),A
site 07533   ; OUT ($BE),A
site 0756C   ; OUT ($BF),A
site 0756F   ; OUT ($BF),A
site 07584   ; OUT ($BE),A
site 07588   ; OUT ($BE),A
site 07605   ; OUT ($BF),A
site 07608   ; OUT ($BF),A
site 0761D   ; OUT ($BE),A
site 07621   ; OUT ($BE),A
site 07666   ; OUT ($BF),A
site 0766A   ; OUT ($BF),A
site 076B2   ; OUT ($BF),A
site 076B6   ; OUT ($BF),A
site 076DB   ; OUT ($BF),A
site 076DF   ; OUT ($BF),A
site 07949   ; OUT ($BF),A
site 0794C   ; OUT ($BF),A
site 0797F   ; OUT ($BE),A
site 079AB   ; OUT ($BF),A
site 079AE   ; OUT ($BF),A
site 079DA   ; OUT ($BE),A
site 079EA   ; OUT ($BF),A
site 079ED   ; OUT ($BF),A
site 07A1D   ; OUT ($BE),A
site 07A24   ; OUT ($BE),A
site 07A75   ; OUT ($BF),A
site 07A79   ; OUT ($BF),A
site 07A88   ; OUT ($BE),A
site 07A96   ; IN A,($BF)
site 07AB3   ; OUT ($BF),A
site 07AB7   ; OUT ($BF),A
site 07AC8   ; OUT ($BE),A
site 07AE4   ; OUT ($BF),A
site 07AE8   ; OUT ($BF),A
site 07AED   ; OUT ($BE),A
site 07B55   ; IN A,($DD)
site 07B5C   ; IN A,($DC)
site 07BB2   ; OUT ($BF),A
site 07BB6   ; OUT ($BF),A
site 07BB9   ; OUT ($BE),A
site 07BBC   ; OUT ($BE),A
site 07C32   ; OUT ($BF),A
site 07C36   ; OUT ($BF),A
site 07C41   ; OUT ($BF),A
site 07C45   ; OUT ($BF),A
site 07C47   ; IN A,($DD)
site 07C4E   ; IN A,($DC)
site 0B450   ; OUT ($BF),A
site 0B454   ; OUT ($BF),A
site 0B461   ; OUT ($BE),A
site 0B46D   ; OUT ($BF),A
site 0B471   ; OUT ($BF),A
site 0B480   ; OUT ($BE),A
site 0B485   ; OUT ($BE),A
site 0B49C   ; OUT ($BE),A
site 0B4A1   ; OUT ($BE),A
site 0B4EC   ; OUT ($BF),A
site 0B4F0   ; OUT ($BF),A
site 0B4FB   ; OUT ($BE),A
site 0B501   ; OUT ($BE),A
site 0B50D   ; OUT ($BE),A
site 0B510   ; OUT ($BE),A
site 0B517   ; OUT ($BF),A
site 0B51B   ; OUT ($BF),A
site 0B51F   ; OUT ($BE),A
site 0B546   ; OUT ($BF),A
site 0B549   ; OUT ($BF),A
site 0B54E   ; OUT ($BE),A
site 0B555   ; OUT ($BE),A
site 0B590   ; OUT ($BF),A
site 0B593   ; OUT ($BF),A
site 0B598   ; OUT ($BE),A
site 0B5A5   ; OUT ($BE),A
site 0B5BB   ; OUT ($BF),A
site 0B5BF   ; OUT ($BF),A
site 0B5C5   ; OUT ($BE),A
site 0B5C8   ; OUT ($BE),A
site 0B5FF   ; OUT ($BF),A
site 0B603   ; OUT ($BF),A
site 0B61D   ; OUT ($BF),A
site 0B621   ; OUT ($BF),A
site 0B627   ; OUT ($BE),A
site 0B62B   ; OUT ($BE),A
mapst 02FC9   ; LD ($FFFF),A
mapst 03059   ; LD ($FFFF),A
mapst 03162   ; LD ($FFFF),A
mapst 05047   ; LD ($FFFF),A
mapst 050B3   ; LD ($FFFF),A
mapst 050DE   ; LD ($FFFF),A
mapst 06DA5   ; LD ($FFFF),A
mapst 06E45   ; LD ($FFFF),A
mapst 07225   ; LD ($FFFF),A
mapst 0723A   ; LD ($FFFF),A
mapst 072AE   ; LD ($FFFF),A
mapst 072D4   ; LD ($FFFF),A
mapst 073C4   ; LD ($FFFF),A
mapst 07420   ; LD ($FFFF),A
mapst 0744C   ; LD ($FFFF),A
mapst 0748C   ; LD ($FFFF),A
mapst 074A9   ; LD ($FFFF),A
mapst 0765D   ; LD ($FFFF),A
mapst 07A70   ; LD ($FFFF),A
mapst 07A93   ; LD ($FFFF),A
mapst 07ABF   ; LD ($FFFF),A
mapst 07AD1   ; LD ($FFFF),A
mapst 07ADA   ; LD ($FFFF),A
mapst 07AF7   ; LD ($FFFF),A

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# NewZealand Story, The (Europe).cht and New Zealand Story, The (Europe) (Action Replay).cht,
# "Infinite Lives": RAM $DDEC is the lives count, held at 3
poke "Infinite lives"
ar 00DD-EC03
endpoke

# NewZealand Story, The (Europe).cht, "Start with ?? Lives, instead of 3": the load of the
# starting lives count; the game starts with the chosen number
poke "Start lives ??"
gg ??6-768-E66
endpoke

# NewZealand Story, The (Europe).cht, "Infinite Time": RAM $DDFB is the time left on the
# level, held at its maximum, so the HURRY UP warning and the chasing ghost never come
poke "Infinite time"
ar 00DD-FBFF
endpoke

# NewZealand Story, The (Europe).cht, "Invulnerability": RAM $DE16 is the player's hit timer,
# held at the value that a new life starts with, so enemies do not hurt the kiwi
poke "Invincibility"
ar 00DE-1678
endpoke

# NewZealand Story, The (Europe).cht, "Weapon Modifier": RAM $DE12 is the kiwi's weapon.
# 00 arrow, 01 bomb, 02 laser, 03 fire, 04 ice, 05 balloon-shaped shot
poke "Weapon ??"
ar 00DE-12??
endpoke

# NewZealand Story, The (Europe).cht, "Infinite Time Underwater": RAM $DDE5 is the air left
# under water, held at its maximum
poke "Infinite air"
ar 00DD-E5FF
endpoke
