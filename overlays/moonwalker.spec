# Michael Jackson's Moonwalker (USA, Europe, Brazil) (En), CRC32 56CC906B, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector ($0028 is the end of the RST $20 routine): $0000-$0002 (DI; IM 1)
#   becomes the io vector, and the game starts at $0003 (JP $0200). The game has no RST $00
#   of its own.
# - The frame interrupt handler ($02F7) runs the whole game frame with interrupts off; the
#   foreground only waits for it (RST $18, $02D6). The reset button ($DD bit 4) restarts the
#   game through the IM 1 at $032E.
# - $0572 tells a 60 Hz Master System from a 50 Hz one with a counted loop between two frame
#   flags and keeps the result in $C008 (1 for 60 Hz). On the Next the loop ends long before
#   the frame does, so the game always found 50 Hz. Page 0 rate reads the Next's rate from
#   NextReg $05 bit 2 instead. $C008 sets $DE00 at each game start ($0257: $80 at 60 Hz, 0 at
#   50 Hz) and picks a short wait in the frame handler ($03BE).
# - $04F0 (bank 0) and $8105 (bank 13) clear all of VRAM, one OUT ($BE),A a byte. Through
#   the runtime that took about 7,000,000 cycles (12 frames) at each screen load. Page 0 vclr
#   writes the 16K with one jt_vwrite call, about 3,000,000 cycles.
# - The I/O byte patterns that no path reached: $04E3-$04EF is a VRAM copy routine that
#   nothing in the cart calls (verdict unused); the others are data (verdict false).
name Michael Jackson's Moonwalker
cart 56CC906B
hz any		; No-Intro regions USA, Europe, Brazil
vector 00 io
start 0003
asm 00201 2   ; IM 1 -> IM 2
    im 2
endasm
asm 0032E 2   ; IM 1 -> IM 2 (the reset button's restart)
    im 2
endasm
asm 00572 31  ; the 50/60 Hz test: $C008 from the Next's rate (page 0 rate)
    di
    rst $00
    db far_io, pg_rate, ent_rate
    ld ($C008),a
    ret
endasm
site 00009   ; OUT ($BF),A
site 0000C   ; OUT ($BF),A
site 00305   ; IN A,($BF)
site 0030C   ; OUT ($BF),A
site 00310   ; OUT ($BF),A
site 00315   ; OUT ($BF),A
site 00319   ; OUT ($BF),A
site 00326   ; IN A,($DD)
site 00372   ; OUT ($BF),A
site 00376   ; OUT ($BF),A
site 0037D   ; OUTI
site 0037F   ; OUTI
site 00381   ; OUTI
site 00383   ; OUTI
site 00385   ; OUTI
site 00387   ; OUTI
site 00389   ; OUTI
site 0038B   ; OUTI
site 0038D   ; OUTI
site 0038F   ; OUTI
site 00391   ; OUTI
site 00393   ; OUTI
site 00395   ; OUTI
site 00397   ; OUTI
site 00399   ; OUTI
site 0039B   ; OUTI
site 0039D   ; OUTI
site 0039F   ; OUTI
site 003A1   ; OUTI
site 003A3   ; OUTI
site 003A5   ; OUTI
site 003A7   ; OUTI
site 003A9   ; OUTI
site 003AB   ; OUTI
site 003AD   ; OUTI
site 003AF   ; OUTI
site 003B1   ; OUTI
site 003B3   ; OUTI
site 003B5   ; OUTI
site 003B7   ; OUTI
site 003B9   ; OUTI
site 003BB   ; OUTI
site 003EF   ; OUTI
site 00400   ; OUTI
site 00402   ; OUTI
site 00411   ; OUT ($DE),A
site 00413   ; IN A,($DC)
asm 004F7 9   ; the VRAM clear loop of $04F0 (16K zero bytes), through page 0 (vclr)
    rst $00
    db far_io, pg_vclr, ent_vclr
    ret
endasm
site 0050B   ; OUT ($BE),A
site 00542   ; OUT ($3F),A
site 00544   ; IN A,($DD)
site 0054E   ; OUT ($3F),A
site 00550   ; IN A,($DD)
site 00559   ; OUT ($3F),A
site 00597   ; OTIR
site 006E0   ; OUT ($BE),A
site 006F1   ; OUT ($BE),A
site 00717   ; OUT ($BE),A
site 0072B   ; OUT ($BE),A
site 00735   ; OUT ($BE),A
site 0076D   ; OUT ($BE),A
site 007C9   ; IN A,($BF)
site 00885   ; IN A,($BF)
site 00F71   ; IN A,($BF)
site 0166A   ; OUT ($BF),A
site 0166D   ; OUT ($BF),A
site 01674   ; OUT ($BE),A
site 0167C   ; OUT ($BE),A
site 01697   ; OUT ($BF),A
site 0169A   ; OUT ($BF),A
site 016A1   ; OUT ($BE),A
site 016A9   ; OUT ($BE),A
site 024A8   ; OUT ($BF),A
site 024AC   ; OUT ($BF),A
otir 024C3   ; OUTI
site 024DD   ; OUT ($BE),A
site 024E2   ; OUT ($BE),A
site 024E7   ; OUT ($BE),A
site 024ED   ; OUT ($BE),A
site 024F2   ; OUT ($BE),A
site 024F7   ; OUT ($BE),A
site 024FC   ; OUT ($BE),A
site 02502   ; OUT ($BE),A
site 02507   ; OUT ($BE),A
site 0250C   ; OUT ($BE),A
site 02511   ; OUT ($BE),A
site 02517   ; OUT ($BE),A
site 0251C   ; OUT ($BE),A
site 02521   ; OUT ($BE),A
site 02526   ; OUT ($BE),A
site 0252C   ; OUT ($BE),A
site 02531   ; OUT ($BE),A
site 02536   ; OUT ($BE),A
site 0253B   ; OUT ($BE),A
site 02541   ; OUT ($BE),A
site 02546   ; OUT ($BE),A
site 0254B   ; OUT ($BE),A
site 02550   ; OUT ($BE),A
site 02556   ; OUT ($BE),A
site 0255B   ; OUT ($BE),A
site 02560   ; OUT ($BE),A
site 02565   ; OUT ($BE),A
site 0256B   ; OUT ($BE),A
site 02570   ; OUT ($BE),A
site 02575   ; OUT ($BE),A
site 0257A   ; OUT ($BE),A
site 02580   ; OUT ($BE),A
site 04260   ; OUT ($BE),A
site 04895   ; IN A,($BF)
site 04AD2   ; OUT ($BE),A
site 08D69   ; IN A,($BF)
site 08E8C   ; IN A,($BF)
site 0BADB   ; IN A,($BE)
site 0BAE3   ; OUT ($BE),A
site 0BB09   ; IN A,($BE)
site 0BB0F   ; IN A,($BE)
site 0BB24   ; OUT ($BE),A
site 0BC72   ; OUT ($BE),A
site 0BCB8   ; OUT ($BE),A
site 0BCBE   ; OUT ($BE),A
site 0BD03   ; IN A,($BF)
site 227F0   ; IN A,($BF)
site 23954   ; OUT ($BE),A
site 2395A   ; OUT ($BE),A
site 23961   ; OUT ($BE),A
site 23967   ; OUT ($BE),A
site 2397F   ; OUT ($BE),A
site 23985   ; OUT ($BE),A
site 2398D   ; OUT ($BE),A
site 23D02   ; IN A,($BF)
site 23E0F   ; OUT ($BE),A
site 23E15   ; OUT ($BE),A
site 2DD6D   ; OUT ($BE),A
site 2DD73   ; OUT ($BE),A
site 2DD94   ; OUT ($BE),A
site 2DDAF   ; IN A,($BF)
site 3402D   ; IN A,($BF)
site 340DC   ; OUT ($BE),A
asm 3410C 9   ; the VRAM clear loop of $8105 bank 13 (16K zero bytes), through page 0 (vclr)
    rst $00
    db far_io, pg_vclr, ent_vclr
    ret
endasm
site 34146   ; IN A,($BF)
site 347F8   ; OUT ($BE),A
site 347FE   ; OUT ($BE),A
site 34816   ; OUT ($BF),A
site 3481A   ; OUT ($BF),A
site 3481F   ; OUT ($BF),A
site 34823   ; OUT ($BF),A
site 34825   ; IN A,($BF)
site 34840   ; IN A,($BF)
site 34988   ; OUT ($BE),A
site 3498E   ; OUT ($BE),A
site 3995D   ; IN A,($BF)
site 3C1B2   ; OUT ($7F),A
site 3C2AA   ; OUT ($7F),A
site 3C2B1   ; OUT ($7F),A
site 3C448   ; OTIR
site 3C55E   ; OUT ($7F),A
site 3C568   ; OUT ($7F),A
site 3C585   ; OUT ($7F),A
site 3C689   ; OUT ($7F),A
site 3C715   ; OUT ($7F),A
site 3C7B7   ; OUT ($7F),A
site 3C7C3   ; OUT ($7F),A
site 3C7D3   ; OUT ($7F),A
site 3C847   ; OUT ($7F),A
mapst 00208   ; LD ($FFFC),A
mapst 0020C   ; LD ($FFFD),A
mapst 00211   ; LD ($FFFE),A
mapst 00354   ; LD ($FFFF),A
mapst 0035D   ; LD ($FFFF),A
mapst 00532   ; LD ($FFFF),A
mapst 0078E   ; LD ($FFFF),A
mapst 0079A   ; LD ($FFFF),A
mapst 0249D   ; LD ($FFFF),A
mapst 04243   ; LD ($FFFF),A
page 0 rate vclr
; rate: A = 1 when the Next runs at 60 Hz (NextReg $05 bit 2), else 0. Keeps BC.
rate:
    push bc
    ld bc,$243B
    ld a,$05
    out (c),a
    inc b
    in a,(c)
    pop bc
    rrca
    rrca
    and 1
    ret
; vclr: the VRAM clear loops ($04F7, $810C bank 13): B*256 zero bytes from the VDP address
; that RST $08 set (C is 0 at both callers). Returns BC = 0, A = 0 and Z, as the loop ends.
vclr:
    push ix
    push iy
    ld de,(vdp_addr)
    ld c,b
    ld b,0
    ld hl,zbuf
    ld ix,0
    ld iy,256
    ld a,1
    call jt_vwrite
    pop iy
    pop ix
    ld bc,0
    xor a
    ret
zbuf:
    ds 256,0
endpage

# Michael Jackson's Moonwalker (USA, Europe, Brazil).cht, "Infinite Hat": RAM $C090 is
# nonzero while Michael has the hat; Button 1 then throws the hat instead of kicking
poke "Always have hat"
ar 00C0-9012
endpoke

# Michael Jackson's Moonwalker (USA, Europe) (Action Replay).cht, "Invulnerability":
# RAM $C571 is the timer after a hit, held at $2E; no hit takes any health
poke "Invulnerability"
ar 00C5-712E
endpoke

# Michael Jackson's Moonwalker (USA, Europe, Brazil).cht, "Infinite Health": the game no
# longer stores the lowered health, so the health bar stays full
poke "Infinite health"
gg 3AC-8EC-2A2
endpoke

# Michael Jackson's Moonwalker (USA, Europe, Brazil).cht, "Infinite Lives": the game no
# longer lowers the life count when Michael dies
poke "Infinite lives"
gg B67-EBF-3BE
endpoke

# Michael Jackson's Moonwalker (USA, Europe, Brazil).cht, "Start with ?? Lives, instead of
# 2": the byte the game loads into the life count ($C067) at the start of a new game; the
# game's own value is 3
poke "Start lives ??"
gg ??9-EBF-E66
endpoke
