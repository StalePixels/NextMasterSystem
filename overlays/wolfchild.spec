# Wolfchild (Europe, Brazil) (En), CRC32 1F8EFA1D, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from the sitescan output with hand entry points and a 600 s
# reference I/O log, then decided by hand.
#
# Decisions:
# - $0030-$0037 are bytes that no path reaches and no RST names (the game uses no RST), so
#   $30 is the io vector. IM 1 at $0000 becomes IM 2.
# - $0071-$00BF are bytes between the pause handler and $00C0 that no path, call, jump or
#   address load reaches (leftover code with mapper stores to $FFFC and $FFFD and jumps into
#   slot 2). They hold the code caves of this spec, and their mapper stores get no lines.
# - Entry points by hand: the game state handlers in the table at $048A (12 low bytes, then
#   12 high bytes; two entries are 0), the table at $0B66 (8 entries), the bank 12 table at
#   $A4E1 (level set-up routines in bank 0), and $2AFF (a bank switch around $0BF2, called
#   from object scripts).
# - $4191 tells PAL from NTSC: after two HALTs it counts passes of a 39-cycle loop until the
#   frame counter (IY+0) changes, and sets bit 2 of (IY+5) (the NTSC path) unless H of the
#   count is 7. Through the Next's speed the count is far over $07FF and the game took the
#   NTSC path. The count is replaced with $0700, as on a PAL Master System.
# - The HALTs that count frames (fades, pauses, the title loop, the menu's frame wait) wait
#   for the game's frame interrupt through halt_io, each in a cave.
# - In play the frame handler ($3281) writes the sprite table with the OUTI chain $4248 (A
#   blocks of 32) and a name table column with the loop $333E, and the foreground uploads
#   flipped sprite tiles through the bit-reverse table at $C400 ($4296). Through the runtime
#   these took up to about 470,000 cycles a frame, and play made a step every 2.45 frames
#   where a Master System makes one every 2. Page 0 writes them with jt_vwrite (o32, colw,
#   rcopy); play now steps every 2.00 frames.
# - The entries also run from the frame handler, so a far call must not be cut by an
#   interrupt: each entry runs with interrupts off and returns carry set when they were on,
#   and the patch turns them on again after the far call.
# - $428C (the plain sprite tile upload of the list at $2DFD) is A blocks of 32 bytes: in
#   LD B,$40 : OUTI : DJNZ both OUTI and DJNZ count B down. It goes to `o32` like $4248.
name Wolfchild
cart 1F8EFA1D
hz 50		; No-Intro regions Europe, Brazil
vector 30 io
asm 00000 2   ; IM 1 -> IM 2
    im 2
endasm
asm 04191 6   ; LD HL,0; EI; HALT; HALT: the PAL test's count -> the PAL count
    ld hl,$0700
    jp $41A2
endasm

# Wolfchild (Europe) (Action Replay).cht: Infinite Lives
poke "Infinite lives"
ar 00C1-0009
endpoke

# Wolfchild (Europe) (Action Replay).cht: Infinite Energy
poke "Infinite energy"
ar 00C1-0107
endpoke

# Wolfchild (Europe, Brazil).cht: Invulnerability
poke "Invincibility"
ar 00C1-0C2E
endpoke

# HALT caves in $0071-$00B7.
label cv_h3264 00071
label cv_h3bc2 0007A
label cv_h3cd7 00081
label cv_h3f85 00088
label cv_h412b 00090
label cv_h415f 00098
label cv_h4364 0009F
label cv_h4371 000A8
label cv_h4395 000B0
asm 00071 9   ; cave: HALT; HALT; HALT ($3264)
    rst $30
    db halt_io
    rst $30
    db halt_io
    rst $30
    db halt_io
    jp $3267
endasm
asm 0007A 7   ; cave: HALT; DJNZ $3BC2 ($3BC2, 200 frames)
.l: rst $30
    db halt_io
    djnz .l
    jp $3BC5
endasm
asm 00081 7   ; cave: HALT; HALT; JR $3CC5 ($3CD7, the title loop)
    rst $30
    db halt_io
    rst $30
    db halt_io
    jp $3CC5
endasm
asm 00088 8   ; cave: HALT; LD A,(IY+0) ($3F85, the menu's frame wait)
    rst $30
    db halt_io
    ld a,(iy+0)
    jp $3F89
endasm
asm 00090 8   ; cave: HALT; LD BC,$7DC0 ($412B)
    rst $30
    db halt_io
    ld bc,$7DC0
    jp $412F
endasm
asm 00098 7   ; cave: HALT; BIT 4,(IY+0); RET ($415F)
    rst $30
    db halt_io
    bit 4,(iy+0)
    ret
endasm
asm 0009F 9   ; cave: HALT; SET 0,(IY+5) ($4364, fade)
    rst $30
    db halt_io
    set 0,(iy+5)
    jp $4369
endasm
asm 000A8 8   ; cave: HALT; SUB (IY+$28) ($4371, fade out)
    rst $30
    db halt_io
    sub (iy+$28)
    jp $4375
endasm
asm 000B0 8   ; cave: HALT; ADD A,(IY+$28) ($4395, fade in)
    rst $30
    db halt_io
    add a,(iy+$28)
    jp $4399
endasm
asm 03264 3   ; HALT; HALT; HALT
    jp cv_h3264
endasm
asm 03BC2 3   ; HALT; DJNZ $3BC2
    jp cv_h3bc2
endasm
asm 03CD7 4   ; HALT; HALT; JR $3CC5
    jp cv_h3cd7
endasm
asm 03F85 4   ; HALT; LD A,(IY+0)
    jp cv_h3f85
endasm
asm 0412B 4   ; HALT; LD BC,$7DC0
    jp cv_h412b
endasm
asm 0415F 6   ; HALT; BIT 4,(IY+0); RET
    jp cv_h415f
endasm
asm 04364 5   ; HALT; SET 0,(IY+5)
    jp cv_h4364
endasm
asm 04371 4   ; HALT; SUB (IY+$28)
    jp cv_h4371
endasm
asm 04395 4   ; HALT; ADD A,(IY+$28)
    jp cv_h4395
endasm

# Code page 0: the VDP copies of the frame handler and of the screen and tile loaders, through
# jt_vwrite. Runtime internals used: vdp_code, vdp_addr. The frame handler calls these entries
# too, so an entry must not be cut by an interrupt: each one turns interrupts off for its whole
# run and returns carry set when they were on, and the patch turns them on again in game code
# after the far call has returned.
page 0 o32 rcopy colw
; ioff: interrupts off; ief = 1 when they were on. Keeps every register but F.
ioff:
    push af
    ld a,i              ; P/V = IFF2
    di
    ld a,0
    jp po,.was_off
    inc a
.was_off:
    ld (ief),a
    pop af
    ret
; o32 replaces $4248: A blocks of 32 OUTI from HL to port C. Leaves HL + n, B - n (n = 32A)
; and A = 0, as the chain does. VRAM writes to port $BE are copied into rbuf, up to 1024
; bytes at a time, and written from there with jt_vwrite; anything else (the palette load at
; $4450, code 3) goes through OTIR, 32 bytes at a time.
o32:
    call ioff
    push ix
    push iy
    push de
    ld e,32
    call ocopy
oend:
    pop de
    pop iy
    pop ix
    ld a,(ief)
    rra                 ; carry: interrupts were on
    ld a,0
    ret
ocopy:                  ; A = blocks, E = block size, B and C the game's
    ld d,a
    ld a,c
    cp $BE
    jr nz,.slow
    ld a,(vdp_code)
    cp 1
    jr nz,.slow
    ld a,h              ; a source in $2000-$3FFF would read this page
    and $E0
    cp $20
    jr z,.slow
    push bc             ; the game's B and C
    ld a,d              ; BC = n = blocks * block size
    push hl
    ld hl,0
    ld d,0
.mul:
    add hl,de
    dec a
    jr nz,.mul
    ld b,h
    ld c,l
    pop hl
    push bc             ; n
.ch:                    ; BC = bytes left, HL = source: up to 1024 bytes into rbuf, then out
    ld a,b
    or c
    jr z,.end
    push bc
    ld a,b
    cp 4
    jr c,.m
    ld bc,1024
.m:
    push bc
    ld de,rbuf
    ldir
    pop bc              ; this chunk
    push hl
    push bc
    ld a,c              ; runs of 32 bytes (one tile): C = chunk / 32
    srl b
    rra
    srl b
    rra
    srl b
    rra
    srl b
    rra
    srl b
    rra
    ld c,a
    ld b,32
    ld hl,rbuf
    ld de,(vdp_addr)
    ld ix,32
    ld iy,32
    ld a,1              ; rbuf is in this page
    call jt_vwrite
.next:
    pop bc              ; this chunk
    pop de              ; source
    pop hl              ; bytes left
    or a
    sbc hl,bc
    ld b,h
    ld c,l
    ex de,hl
    jr .ch
.end:
    pop de              ; n
    pop bc
    ld a,b
    sub e
    ld b,a
    ret
.slow:                  ; D = blocks, E = block size
    ld a,e
    ld e,b              ; the game's B
.sl:
    ld b,a
    push af
    rst $30
    db $B3              ; OTIR: B bytes from HL to port C
    pop af
    ld b,a
    ld a,e
    sub b
    ld e,a
    ld a,b
    dec d
    jr nz,.sl
    ld b,e
    ret

; rcopy replaces $4296: B blocks of 32 bytes from HL to the data port, each byte through the
; bit-reverse table at $C400 (LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC L, INC HL after the
; 32nd). Up to 32 blocks are reversed into rbuf, then written with one jt_vwrite call.
; Leaves B = 0, C = $BE, D = $C4, E = the last source byte, A = the last byte written.
rcopy:
    call ioff
    push ix
    push iy
    exx
    push de             ; the game's alternate DE
    exx
    ld d,$C4
.chunk:
    ld a,b
    cp 33
    jr c,.k
    ld a,32
.k:
    ld c,a              ; blocks in this chunk
    push bc
    exx
    ld de,rbuf
    exx
.blk:
    ld b,32
.by:
    ld e,(hl)
    ld a,(de)
    exx
    ld (de),a
    inc de
    exx
    inc l
    djnz .by
    dec l
    inc hl
    dec c
    jr nz,.blk
    pop bc
    push de
    push bc
    push hl
    ld hl,rbuf
    ld de,(vdp_addr)
    ld b,32
    ld ix,32
    ld iy,32
    ld a,1              ; rbuf is in this page
    call jt_vwrite
    pop hl
    pop bc
    pop de
    ld a,b
    sub c
    ld b,a
    jr nz,.chunk
    exx
    pop de
    exx
    pop iy
    pop ix
    ld c,$BE
    ld a,(ief)
    rra
    ld a,(de)
    ret

; colw replaces the loop $333E-$334B: 28 name table cells (2 bytes each, from HL) down the
; column at $3800 + A, one row ($40) apart, the row's high byte from the table at $335A.
; Leaves HL + 56, B = 0, C = $BE, A as it was, alternate HL = $335A + 28 and alternate
; B - 28, as the loop does.
colw:
    call ioff
    ld (sva),a
    push ix
    push iy
    push de
    ld e,a
    ld d,$38
    ld b,2
    ld c,28
    ld ix,2
    ld iy,$40
    xor a
    call jt_vwrite
    ld de,56
    add hl,de
    ld bc,$00BE
    exx
    ld hl,$335A+28
    ld a,b
    sub 28
    ld b,a
    exx
    pop de
    pop iy
    pop ix
    ld a,(ief)
    rra
    ld a,(sva)
    ret

ief:
    db 0
sva:
    db 0
rbuf:
    ds 1024
endpage

# Each far call is followed by EI when the entry returns carry set (interrupts were on).
asm 04248 7   ; OUTI; OUTI; OUTI; OUTI (part) -> page o32
    rst $30
    db far_io, pg_o32, ent_o32
    ret nc
    ei
    ret
endasm
asm 0428C 10  ; LD B,$40; OUTI; DJNZ $428E; DEC A; JR NZ,$428C; RET: A blocks of 32 (OUTI and DJNZ both count B) -> page o32, B = 0
    rst $30
    db far_io, pg_o32, ent_o32
    ld b,0
    ret nc
    ei
    ret
endasm
asm 04296 7   ; LD D,$C4; LD E,(HL); LD A,(DE); OUT ($BE),A; INC L -> page rcopy
    rst $30
    db far_io, pg_rcopy, ent_rcopy
    ret nc
    ei
    ret
endasm
asm 0333E 14  ; the column loop $333E-$334B -> page colw
    rst $30
    db far_io, pg_colw, ent_colw
    jr nc,.n
    ei
.n:
endasm

site 00054   ; IN A,($BF)
site 00E6A   ; OUTI
site 00E6C   ; OUTI
site 00E6F   ; OUT (C),A
site 00E72   ; OUT (C),A
site 030AA   ; OUTI
site 032F4   ; IN A,($DC)
site 03309   ; IN A,($DD)
site 03311   ; IN A,($BF)
site 03659   ; OUT ($BF),A
site 0365D   ; OUT ($BF),A
site 036AE   ; OUTI
site 036B0   ; OUTI
site 036B2   ; OUTI
site 036B4   ; OUTI
site 036D0   ; OUT ($BF),A
site 036D4   ; OUT ($BF),A
site 03D2E   ; OUT ($BE),A
site 03D33   ; OUT ($BE),A
site 03D83   ; OUT ($BE),A
site 03D89   ; OUT ($BE),A
site 03D8F   ; OUT ($BF),A
site 03D96   ; OUT ($BF),A
site 03E3A   ; OUT ($BE),A
site 03E46   ; OUT ($BE),A
site 03ED6   ; OUT ($BE),A
site 03EDC   ; OUT ($BE),A
site 03F52   ; OUT ($BE),A
site 03F59   ; OUT ($BE),A
site 04040   ; IN A,($DC)
site 0407D   ; OUTI
site 04080   ; OUTI
site 04086   ; OUTI
site 04088   ; OUTI
site 040EA   ; OUT ($BF),A
site 040F0   ; OUT ($BF),A
site 040FF   ; OUT ($BE),A
site 04106   ; OUT ($BE),A
site 041F5   ; OUT ($BF),A
site 041FC   ; OUT ($BF),A
site 04205   ; OUT ($BF),A
site 0420C   ; OUT ($BF),A
site 0421C   ; OUTI
site 04235   ; OUT (C),B
site 0423E   ; OUT ($BF),A
site 04245   ; OUT ($BF),A
site 04250   ; OUTI
site 04252   ; OUTI
site 04254   ; OUTI
site 04256   ; OUTI
site 04258   ; OUTI
site 0425A   ; OUTI
site 0425C   ; OUTI
site 0425E   ; OUTI
site 04260   ; OUTI
site 04262   ; OUTI
site 04264   ; OUTI
site 04266   ; OUTI
site 04268   ; OUTI
site 0426A   ; OUTI
site 0426C   ; OUTI
site 0426E   ; OUTI
site 04270   ; OUTI
site 04272   ; OUTI
site 04274   ; OUTI
site 04276   ; OUTI
site 04278   ; OUTI
site 0427A   ; OUTI
site 0427C   ; OUTI
site 0427E   ; OUTI
site 04280   ; OUTI
site 04282   ; OUTI
site 04284   ; OUTI
site 04286   ; OUTI
site 0429F   ; OUT ($BE),A
site 042A4   ; OUT ($BE),A
site 042A9   ; OUT ($BE),A
site 042AE   ; OUT ($BE),A
site 042B3   ; OUT ($BE),A
site 042B8   ; OUT ($BE),A
site 042BD   ; OUT ($BE),A
site 042C2   ; OUT ($BE),A
site 042C7   ; OUT ($BE),A
site 042CC   ; OUT ($BE),A
site 042D1   ; OUT ($BE),A
site 042D6   ; OUT ($BE),A
site 042DB   ; OUT ($BE),A
site 042E0   ; OUT ($BE),A
site 042E5   ; OUT ($BE),A
site 042EA   ; OUT ($BE),A
site 042EF   ; OUT ($BE),A
site 042F4   ; OUT ($BE),A
site 042F9   ; OUT ($BE),A
site 042FE   ; OUT ($BE),A
site 04303   ; OUT ($BE),A
site 04308   ; OUT ($BE),A
site 0430D   ; OUT ($BE),A
site 04312   ; OUT ($BE),A
site 04317   ; OUT ($BE),A
site 0431C   ; OUT ($BE),A
site 04321   ; OUT ($BE),A
site 04326   ; OUT ($BE),A
site 0432B   ; OUT ($BE),A
site 04330   ; OUT ($BE),A
site 04335   ; OUT ($BE),A
site 0433F   ; OUT ($BF),A
site 04344   ; OUT ($BF),A
site 04347   ; OUT ($BE),A
site 0434B   ; OUT ($BF),A
site 04352   ; OUT ($BF),A
site 04358   ; OUTI
site 0444E   ; OUT ($BF),A
site 04454   ; OUT ($BF),A
site 04495   ; OUTI
site 044DE   ; OUT ($BF),A
site 044E5   ; OUT ($BF),A
site 044EC   ; IN A,($BE)
site 044F4   ; OUT ($BE),A
site 0455B   ; OUT ($BE),A
site 0458A   ; OUT ($7F),A
site 0458E   ; OUT ($7F),A
site 04592   ; OUT ($7F),A
site 04596   ; OUT ($7F),A
site 045B4   ; OUT ($7F),A
site 045CB   ; OUT ($7F),A
site 045DF   ; OUT ($7F),A
site 045EE   ; OUT ($7F),A
site 04605   ; OUT ($7F),A
site 04619   ; OUT ($7F),A
site 04637   ; OUT ($7F),A
site 0464A   ; OUT ($7F),A
site 04661   ; OUT ($7F),A
site 04667   ; OUT ($7F),A
site 04681   ; OUT ($7F),A
site 04698   ; OUT ($7F),A
site 046AC   ; OUT ($7F),A
site 04709   ; OUT ($7F),A
site 04E20   ; OUT ($7F),A
site 04F73   ; OUT ($7F),A
site 04F85   ; OUT ($7F),A
site 04F93   ; OUT ($7F),A
mapst 0000B   ; LD ($FFFC),A
mapst 0000E   ; LD ($FFFD),A
mapst 00012   ; LD ($FFFE),A
mapst 00051   ; LD ($FFFF),A
mapst 000C5   ; LD ($FFFF),A
mapst 00D13   ; LD ($FFFF),A
mapst 00E86   ; LD ($FFFF),A
mapst 00FA9   ; LD ($FFFF),A
mapst 00FE9   ; LD ($FFFF),A
mapst 00FF0   ; LD ($FFFF),A
mapst 01032   ; LD ($FFFF),A
mapst 01192   ; LD ($FFFF),A
mapst 01199   ; LD ($FFFF),A
mapst 012AB   ; LD ($FFFF),A
mapst 02075   ; LD ($FFFF),A
mapst 02081   ; LD ($FFFF),A
mapst 02B08   ; LD ($FFFF),A
mapst 02B16   ; LD ($FFFF),A
mapst 02D39   ; LD ($FFFF),A
mapst 02D9A   ; LD ($FFFF),A
mapst 02E0F   ; LD ($FFFF),A
mapst 02E22   ; LD ($FFFF),A
mapst 02F5A   ; LD ($FFFF),A
mapst 02F68   ; LD ($FFFF),A
mapst 02F81   ; LD ($FFFF),A
mapst 02F93   ; LD ($FFFF),A
mapst 03158   ; LD ($FFFF),A
mapst 03457   ; LD ($FFFF),A
mapst 0364E   ; LD ($FFFF),A
mapst 0366C   ; LD ($FFFF),A
mapst 03677   ; LD ($FFFF),A
mapst 036C4   ; LD ($FFFF),A
mapst 03715   ; LD ($FFFF),A
mapst 0395F   ; LD ($FFFF),A
mapst 03AE5   ; LD ($FFFF),A
mapst 03AF5   ; LD ($FFFF),A
mapst 03B2A   ; LD ($FFFF),A
mapst 03B38   ; LD ($FFFF),A
mapst 03B90   ; LD ($FFFF),A
mapst 03B99   ; LD ($FFFF),A
mapst 03C85   ; LD ($FFFF),A
mapst 03EF8   ; LD ($FFFF),A
mapst 03F12   ; LD ($FFFF),A
mapst 03F27   ; LD ($FFFF),A
mapst 03F33   ; LD ($FFFF),A
mapst 03F44   ; LD ($FFFF),A
mapst 04075   ; LD ($FFFF),A
mapst 040C3   ; LD ($FFFF),A
mapst 040D1   ; LD ($FFFF),A
mapst 04385   ; LD ($FFFF),A
mapst 0441C   ; LD ($FFFF),A
