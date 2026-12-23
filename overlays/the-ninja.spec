# Ninja, The (USA, Europe, Brazil) (En), CRC32 66A15BD9, 128K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector ($0018 and $0020 are inside the RST $10 routine, $0030 inside the
#   RST $28 routine): $0000-$0002 (DI; IM 1) becomes the io vector, and the game starts at $0003
#   (LD SP,$DFFF). The game has no RST $00 of its own.
# - The reset button ($DD bit 4, read in the frame handler at $0881) restarts the game with
#   JP Z,$0000 at $088C; it jumps to $0003.
# - The object dispatcher at $0B41 jumps through the handler table at $0D2F; entries $01-$44
#   are the handlers. The scan also read the words after them, which point to the sprite
#   layout data at $0FAB-$15C5, and decoded that data as code: the store LD ($0000),A at
#   $1186 there is not code (verdict false), and the spec has no line for it.
# - $0811 copies BC bytes from DE to VRAM or CRAM, one OUT ($BE),A a byte; screen loads copy
#   up to $600 bytes with it. Page 0 vcopy writes a VRAM copy with one jt_vwrite call and
#   sends a CRAM copy (the palettes) byte by byte through the runtime, as the game does.
# - $07B9 clears the name table, 896 words, one OUT ($BE),A a byte: about 870,000 cycles
#   through the runtime at each screen load. Page 0 nclr writes it with one jt_vwrite call,
#   about 310,000 cycles.
# - The I/O byte patterns that no path reached are tables, graphics and data (verdict false).
# - The stage with $CDC8 = 4 has scroll bands: its line handler ($01D6) writes register 8 every
#   16 lines from line 55, from the table at $CD3A. The rastercode routine the-ninja-raster.asm
#   works out each line's H from $CD0A and that table once a frame, so each band starts at the
#   line where it starts on a Master System. The game then gets no line interrupts, and no code
#   of it waits for one.
name The Ninja
cart 66A15BD9
hz any		; No-Intro regions USA, Europe, Brazil
vector 00 io
start 0003
rastercode the-ninja-raster.asm
site 00009   ; OUT ($BF),A
site 0000C   ; OUT ($BF),A
site 00039   ; IN A,($BF)
site 0017A   ; OUT ($BF),A
site 0017E   ; OUT ($BF),A
site 00183   ; OUT ($BF),A
site 00187   ; OUT ($BF),A
site 0018C   ; OUT ($BF),A
site 00190   ; OUT ($BF),A
site 001D7   ; IN A,($7E)
site 001DF   ; OUT ($BF),A
site 001E3   ; OUT ($BF),A
site 001F2   ; OUT ($BF),A
site 001F6   ; OUT ($BF),A
site 0024D   ; OUT ($BE),A
site 00257   ; OUT ($BE),A
site 00286   ; OUT ($BE),A
site 00292   ; OUT ($BE),A
site 002C3   ; OUTI
site 002C5   ; OUTI
site 002C7   ; OUTI
site 002C9   ; OUTI
site 002CB   ; OUTI
site 002CD   ; OUTI
site 002CF   ; OUTI
site 002D1   ; OUTI
site 002D3   ; OUTI
site 002D5   ; OUTI
site 002D7   ; OUTI
site 002D9   ; OUTI
site 002DB   ; OUTI
site 002DD   ; OUTI
site 002DF   ; OUTI
site 002E1   ; OUTI
site 002E3   ; OUTI
site 002E5   ; OUTI
site 002E7   ; OUTI
site 002E9   ; OUTI
site 002EB   ; OUTI
site 002ED   ; OUTI
site 002EF   ; OUTI
site 002F1   ; OUTI
site 002F3   ; OUTI
site 002F5   ; OUTI
site 002F7   ; OUTI
site 002F9   ; OUTI
site 002FB   ; OUTI
site 002FD   ; OUTI
site 002FF   ; OUTI
site 00301   ; OUTI
site 00303   ; OUTI
site 00305   ; OUTI
site 00307   ; OUTI
site 00309   ; OUTI
site 0030B   ; OUTI
site 0030D   ; OUTI
site 0030F   ; OUTI
site 00311   ; OUTI
site 00313   ; OUTI
site 00315   ; OUTI
site 00317   ; OUTI
site 00319   ; OUTI
site 0031B   ; OUTI
site 0031D   ; OUTI
site 0031F   ; OUTI
site 00321   ; OUTI
site 00323   ; OUTI
site 00325   ; OUTI
site 00327   ; OUTI
site 00329   ; OUTI
site 0032B   ; OUTI
site 0032D   ; OUTI
site 0032F   ; OUTI
site 00331   ; OUTI
site 00333   ; OUTI
site 00335   ; OUTI
site 00337   ; OUTI
site 00339   ; OUTI
site 0033B   ; OUTI
site 0033D   ; OUTI
site 0033F   ; OUTI
site 00341   ; OUTI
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
otir 003E6   ; OUTI
site 005BA   ; OUT ($BF),A
site 005BE   ; OUT ($BF),A
asm 007C0 14  ; the name table clear loop of $07B9 (896 words $0120), through page 0 (nclr)
    rst $00
    db far_io, pg_nclr, ent_nclr
    ret
endasm
site 007D6   ; OUT ($BE),A
site 007EE   ; OUT ($BE),A
site 007F5   ; OUT ($BE),A
asm 00813 10  ; the VRAM copy loop of $0811 (BC bytes from DE), through page 0 (vcopy)
    rst $00
    db far_io, pg_vcopy, ent_vcopy
    ret
endasm
site 0081F   ; OUT ($BF),A
site 00823   ; OUT ($BF),A
site 0082A   ; OUT ($BF),A
site 0082E   ; OUT ($BF),A
site 00837   ; OTIR
site 0085C   ; OUT ($BE),A
site 00876   ; IN A,($DC)
site 00881   ; IN A,($DD)
asm 0088C 3   ; JP Z,$0000 after the reset button: $0000 is the io vector
    jp z,$0003
endasm
site 008B1   ; OTIR
site 008BD   ; OTIR
site 008EF   ; OUT ($BE),A
site 00911   ; OUT ($BE),A
site 0091A   ; IN A,($BE)
site 0092E   ; OUT ($BE),A
site 00931   ; IN A,($BE)
site 00942   ; OUT ($BF),A
site 00946   ; OUT ($BF),A
site 0094B   ; OUT ($BF),A
site 0094F   ; OUT ($BF),A
site 009AE   ; OUT ($BE),A
site 009B7   ; OUT ($BE),A
site 0223F   ; OUT ($BE),A
site 02247   ; OUT ($BF),A
site 0224B   ; OUT ($BF),A
site 0224F   ; OUT ($BF),A
site 02253   ; OUT ($BF),A
site 02284   ; OUT ($BE),A
site 02289   ; OUT ($BE),A
site 038C1   ; OUT ($BF),A
site 038C5   ; OUT ($BF),A
site 039CC   ; OUT ($BF),A
site 039D0   ; OUT ($BF),A
site 03D14   ; OUT ($BE),A
site 03D92   ; OUT ($BE),A
site 03DA1   ; OUT ($BE),A
site 03DA6   ; IN A,($BE)
site 03E9B   ; OUT ($BF),A
site 03E9F   ; OUT ($BF),A
site 03ED0   ; OUT ($BE),A
site 03EFF   ; OUT ($BE),A
site 03FD3   ; OUT ($BE),A
site 03FD7   ; IN A,($BE)
site 03FE6   ; OUT ($BE),A
site 1C146   ; OUT ($7F),A
site 1C4A5   ; OUT ($7F),A
site 1C507   ; OUT ($7F),A
site 1C521   ; OTIR
site 1C52B   ; OUT ($7F),A
site 1C52F   ; OUT ($7F),A
mapst 00145   ; LD ($FFFF),A
mapst 00153   ; LD ($FFFF),A
mapst 001BA   ; LD ($FFFF),A
mapst 001C3   ; LD ($FFFF),A
mapst 002AA   ; LD ($FFFF),A
mapst 00356   ; LD ($FFFF),A
mapst 0042B   ; LD ($FFFF),A
mapst 00433   ; LD ($FFFF),A
mapst 0060F   ; LD ($FFFF),A
mapst 00648   ; LD ($FFFF),A
mapst 006BB   ; LD ($FFFF),A
mapst 006D4   ; LD ($FFFF),A
mapst 021AD   ; LD ($FFFF),A
mapst 021B5   ; LD ($FFFF),A
mapst 021CD   ; LD ($FFFF),A
mapst 021E6   ; LD ($FFFF),A
mapst 02217   ; LD ($FFFF),A
mapst 02257   ; LD ($FFFF),A
mapst 022BD   ; LD ($FFFF),A
mapst 024B6   ; LD ($FFFF),A
mapst 03B7F   ; LD ($FFFF),A
mapst 03C2A   ; LD ($FFFF),A
mapst 03C38   ; LD ($FFFF),A
mapst 03CCA   ; LD ($FFFF),A
mapst 03EAC   ; LD ($FFFF),A
mapst 03EBB   ; LD ($FFFF),A
mapst 03F03   ; LD ($FFFF),A
mapst 0400E   ; LD ($FFFF),A

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Ninja, The (USA, Europe, Brazil).cht, "Infinite Lives": RAM $CDC0 is the lives
# left; held at 9 a death no longer costs a life
poke "Infinite lives"
ar 00CD-C009
endpoke

# Ninja, The (USA, Europe, Brazil).cht, "Invincibility": RAM $CEA3 is the player's
# hit state; held at 1 an enemy that touches the ninja no longer kills him
poke "Invincibility"
ar 00CE-A301
endpoke

# Ninja, The (USA, Europe, Brazil).cht, "Start with ?? Lives, instead of 2 - Both Players":
# the cart byte $03F9 is the number of lives a new game starts with (default 2)
poke "Start lives"
gg ??3-F9F-E62
endpoke

page 0 vcopy nclr
; vcopy: the VRAM copy loop at $0813: BC bytes (1 to 65535) from DE to the VDP address that
; RST $08 set, with one jt_vwrite call; a copy to CRAM (VDP code 3, the palettes) goes byte by
; byte through the runtime's data port write, which jt_vwrite does not do. Returns DE moved on by BC, BC = 0, A = 0 and Z, HL kept, as the loop ends.
vcopy:  ld a,i
        di
        ld a,$FB
        jp pe,.on
        xor a
.on:    ld (.ei),a
        ld (gsp),sp
        ld sp,stk
        push ix
        push iy
        push hl
        ld (sorg),de
        ld (src),de
        ld (cnt),bc
        ld hl,(vdp_addr)
        ld (vad),hl
        ld a,(vdp_code)
        cp 3
        jr z,.cram
        ld a,b
        or a
        jr z,.rest
        ld c,b                  ; whole 256-byte runs
        ld b,0
        ld hl,(src)
        ld de,(vad)
        ld ix,256
        ld iy,256
        xor a
        call jt_vwrite
        ld a,(cnt+1)
        ld hl,(src)
        add a,h
        ld h,a
        ld (src),hl
        ld a,(cnt+1)
        ld hl,(vad)
        add a,h
        ld h,a
        ld (vad),hl
.rest:  ld a,(cnt)
        or a
        jr z,.done
        ld b,a                  ; the bytes left
        ld c,1
        ld hl,(src)
        ld de,(vad)
        ld ix,256
        ld iy,256
        xor a
        call jt_vwrite
        jr .done
.cram:  ld hl,(sorg)            ; colours: byte by byte through the data port, as the game
.cl:    call jt_peek            ; A = the byte the game sees at HL
        rst $00
        db $04                  ; OUT ($BE),A
        inc hl
        dec bc
        ld a,b
        or c
        jr nz,.cl
.done:  ld hl,(sorg)
        ld de,(cnt)
        add hl,de
        ex de,hl
        pop hl
        pop iy
        pop ix
        ld sp,(gsp)
        ld bc,0
        xor a
.ei:    nop                     ; EI when interrupts were on
        ret
; nclr: the name table clear loop at $07C0: 896 words $0120 (tile $120) from the VDP address
; that RST $08 set ($3800). Returns HL = 0, A = 0 and Z, as the loop ends; BC and DE kept.
nclr:   ld a,i
        di
        ld a,$FB
        jp pe,.on
        xor a
.on:    ld (.ei),a
        ld (gsp),sp
        ld sp,stk
        push ix
        push iy
        push de
        push bc
        ld hl,nbuf
        ld de,(vdp_addr)
        ld b,128
        ld c,14
        ld ix,0
        ld iy,128
        ld a,1
        call jt_vwrite
        pop bc
        pop de
        pop iy
        pop ix
        ld sp,(gsp)
        ld hl,0
        xor a
.ei:    nop                     ; EI when interrupts were on
        ret
sorg:   dw 0
src:    dw 0
cnt:    dw 0
vad:    dw 0
gsp:    dw 0
        ds 64
stk:
nbuf:
        dup 64
        db $20,$01
        edup
endpage
