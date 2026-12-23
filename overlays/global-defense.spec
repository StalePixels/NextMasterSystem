# Global Defense (USA, Europe, Brazil) (En), CRC32 B746A6F5, 128K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output with no reference I/O log, then decided by hand.
#
# Decisions:
# - $0021-$0037 is $FF fill, so $0028 is the io vector. The game has no RST of its own: the
#   RST $38 rows in bank 2 ($8012-$813A) are data reached through a harvested address.
# - The interrupt handler at $1062 runs the whole game. A frame event writes H scroll ($DD85,
#   at $1CE4) and runs the game logic; a line event (register 10 = $B7, line 183) goes to
#   $1133, which writes H = 0 for the status bar in lines 184-191 and writes register 10 again.
# - $113B: the runtime takes a register 10 write in the picture with no event scheduled as a
#   request for an event on the next line. The line handler's rewrite of $B7 then gave a
#   second line event 5 lines later and lost the next frame's line event, so the status bar
#   showed the play area's scroll every other frame. The block writes register 10 only when
#   the runtime's copy (vdp_regs+10) is not $B7 yet; the cave at $7EA0 does the write.
#   Register 10 starts at 0 (the register table at $003B), so the first line event still sets it.
# - $1CE4: with line interrupts on, a register 8 write moves the tilemap at once but marks the
#   copper list only when the map switch column changes, which it does not for K <= 64
#   (H $C0-$FF). The list's head then put the status bar's X (H = 0) back at line 0, and the
#   play area showed H = 0 while the Earth scrolled in. The cave at $7EB0 writes register 0
#   without IE1, then register 8, then register 0 as it was: the runtime takes the write as
#   one with line interrupts off, marks the list and the copper sets X at line 0.
# - hsplit: the status bar's H = 0 at line 183 needs its own map switch column; without the
#   switch the bar shows the wrong columns on its right.
# - $0003 checks the region with port $3F and $DD; the Next gives the export result, and the
#   Japanese path only adds a Mark III logo ($01C7, while $C011 = 0).
# - Port $F0-$F2 (FM): $0194 tests for the FM unit by writing $F2 and reading it back. The read
#   gives no match, so the game takes its PSG path. The FM driver in bank 6 is patched like
#   the rest.
# - The RET at $3057 returns through the loop's pushed BC; the game's own code, run natively.
# - $14CA-$152A (a tile mirror writer and three name table cell writers): real code that no
#   call, jump or table the scanner reads names. Their seven OUT ($BE),A get site lines all the
#   same; patching code that never runs costs nothing.
# - Banks 4 and 5 hold packed tiles that $13F6 reads from slot 2, and bank 6 above the sound
#   driver ($8000-$89B6) is data too: the cart calls code in slot 2 only at $8000, $87BD and
#   $87D0 (bank 6) and $BE0A (bank 3). Their byte patterns are false in data/scan-verdicts.tsv.
name Global Defense
cart B746A6F5
hz any		; No-Intro regions USA, Europe, Brazil
hsplit
# The line handler's H = 0 for the status bar lands about 2 lines late through the runtime, and
# lines 184-185 showed the play area's scroll. The routine gives the scroll of every line while
# register 10 is $B7: ($DD85) for lines 0-183, 0 for 184-191. The line handler only writes
# registers 8 and 10, and no code waits for a line event, so the game loses nothing without them.
rastercode global-defense-raster.asm
vector 28 io
label r10set 07EA0   ; $7E93-$7FEF (bank 1, always in slot 1): unused $FF bytes, the code caves
label hsset 07EB0
asm 0113B 8   ; LD A,$B7; OUT ($BF),A; LD A,$8A; OUT ($BF),A: register 10 only when it changes
    ld a,(vdp_regs+10)
    cp $b7
    jp nz,r10set
endasm
asm 07EA0 11  ; code cave: the line handler's register 10 write
    ld a,$b7
    rst $28
    db $05          ; OUT ($BF),A
    ld a,$8a
    rst $28
    db $05          ; OUT ($BF),A
    jp $1143
endasm
asm 01CE4 9   ; LD A,($DD85); OUT ($BF),A; LD A,$88; OUT ($BF),A: H scroll with IE1 off
    jp hsset
endasm
asm 07EB0 31  ; code cave: register 8 from $DD85 with line interrupts off for the write
    ld a,(vdp_regs+0)
    ld l,a
    and $ef
    rst $28
    db $05          ; OUT ($BF),A: register 0 without IE1
    ld a,$80
    rst $28
    db $05
    ld a,($dd85)
    rst $28
    db $05          ; OUT ($BF),A: register 8
    ld a,$88
    rst $28
    db $05
    ld a,l
    rst $28
    db $05          ; OUT ($BF),A: register 0 as it was
    ld a,$80
    rst $28
    db $05
    jp $1ced
endasm
asm 00089 2   ; IM 1 -> IM 2
    im 2
endasm
site 00005   ; OUT ($3F),A
site 00007   ; IN A,($DD)
site 00011   ; OUT ($3F),A
site 00013   ; IN A,($DD)
site 0001C   ; OUT ($3F),A
site 000A2   ; OUT ($DF),A
site 000BE   ; IN A,($BF)
site 000C7   ; OTIR
site 00100   ; OUT ($BF),A
site 00104   ; OUT ($BF),A
site 0019F   ; OUT ($3E),A
site 001A7   ; OUT ($F2),A
site 001AA   ; IN A,($F2)
site 001BC   ; OUT ($F2),A
site 001C4   ; OUT ($3E),A
site 00A7F   ; OUT ($BF),A
site 00A83   ; OUT ($BF),A
site 00AB4   ; OTIR
site 00AC1   ; OTIR
site 00BEA   ; OUT ($BF),A
site 00BEE   ; OUT ($BF),A
site 00DA5   ; OUT ($BE),A
site 00DAA   ; OUT ($BE),A
site 00DC3   ; OUT ($BF),A
site 00DC7   ; OUT ($BF),A
site 00F45   ; IN A,($DC)
site 00F4B   ; IN A,($DC)
site 00F4E   ; IN A,($DD)
site 01063   ; IN A,($BF)
site 0107E   ; IN A,($DD)
site 010B9   ; OTIR
site 010C9   ; OTIR
site 010D6   ; OTIR
site 01135   ; OUT ($BF),A
site 01139   ; OUT ($BF),A
site 01368   ; OUT ($BF),A
site 0136D   ; OUT ($BF),A
site 01376   ; OUT ($BE),A
site 01387   ; OUT ($BE),A
site 01397   ; OUT ($BE),A
site 0139C   ; OUT ($BE),A
site 013AC   ; OUT ($BE),A
site 013B2   ; OUT ($BE),A
site 013C3   ; OUT ($BF),A
site 013C8   ; OUT ($BF),A
site 013CD   ; OUT ($BE),A
site 013EA   ; OUT (C),D
site 01410   ; OUT ($BF),A
site 01415   ; OUT ($BF),A
site 0141A   ; OUT ($BE),A
site 01449   ; OUT ($BF),A
site 0144E   ; OUT ($BF),A
site 01453   ; OUT ($BE),A
site 01494   ; OUT ($BF),A
site 01497   ; OUT ($BF),A
site 0149B   ; IN A,($BE)
site 014C1   ; OUT ($BE),A
site 014E8   ; OUT ($BE),A
site 014FA   ; OUT ($BE),A
site 01500   ; OUT ($BE),A
site 0150B   ; OUT ($BE),A
site 01511   ; OUT ($BE),A
site 0151F   ; OUT ($BE),A
site 01525   ; OUT ($BE),A
site 01778   ; OUT ($BE),A
site 0177E   ; OUT ($BE),A
site 01950   ; OTIR
site 01957   ; OTIR
site 0195E   ; OTIR
site 01965   ; OTIR
site 0196C   ; OTIR
site 01A26   ; OUT ($BE),A
site 01A2B   ; OUT ($BE),A
site 01D08   ; OUT ($BE),A
site 01D11   ; OUT ($BE),A
site 02CB2   ; OUT ($BF),A
site 02CB5   ; OUT ($BF),A
site 02CB9   ; OTIR
site 02E3D   ; OUT ($BE),A
site 02E41   ; OUT ($BE),A
site 0FE29   ; OUT ($BF),A
site 0FE2D   ; OUT ($BF),A
otir 0FE36   ; OUTI
site 180F7   ; OUT (C),B
site 180FC   ; OUT ($F1),A
site 18140   ; OUT ($7F),A
site 18150   ; OUT (C),D
site 18156   ; OUT ($F1),A
site 1824B   ; OUT ($F0),A
site 18251   ; OUT ($F1),A
site 1825C   ; OUTI
site 18263   ; OUTI
site 18284   ; OUT ($7F),A
site 18288   ; OUT ($7F),A
site 182DA   ; OUT ($F0),A
site 182E1   ; OUT ($F1),A
site 182E9   ; OUT ($F0),A
site 182EF   ; OUT ($F1),A
site 183E9   ; OUT ($F0),A
site 183F0   ; OUT (C),L
site 183F9   ; OUT ($F0),A
site 18414   ; OUT (C),H
site 1841C   ; OUT ($F0),A
site 18426   ; OUT ($F1),A
site 1842E   ; OUT ($F0),A
site 18438   ; OUT ($F1),A
site 185BA   ; OUTI
site 185C1   ; OUTI
site 18615   ; OUT ($7F),A
site 1863F   ; OUT ($F0),A
site 1864D   ; OUT ($F1),A
site 186FD   ; OUT ($7F),A
site 18701   ; OUT ($7F),A
site 1871E   ; OUT ($7F),A
site 18740   ; OUT ($7F),A
site 1874F   ; OUT ($F0),A
site 1875A   ; OUT ($F1),A
site 18764   ; OUT ($F0),A
site 18772   ; OUT ($F1),A
site 187D9   ; OTIR
site 187E7   ; OUT (C),D
site 187ED   ; OUT ($F1),A
site 18828   ; OUT ($7F),A
site 18879   ; OUT ($7F),A
site 18904   ; OUT ($7F),A
site 18922   ; OUT ($7F),A
site 18962   ; OUT ($7F),A
site 1896C   ; OUT ($7F),A
site 189B4   ; OUT ($7F),A
mapst 0008D   ; LD ($FFFF),A
mapst 000EA   ; LD ($FFFF),A
mapst 00140   ; LD ($FFFF),A
mapst 001DC   ; LD ($FFFF),A
mapst 00263   ; LD ($FFFF),A
mapst 002D0   ; LD ($FFFF),A
mapst 003C7   ; LD ($FFFF),A
mapst 00414   ; LD ($FFFF),A
mapst 00422   ; LD ($FFFF),A
mapst 00430   ; LD ($FFFF),A
mapst 00490   ; LD ($FFFF),A
mapst 0049C   ; LD ($FFFF),A
mapst 005BE   ; LD ($FFFF),A
mapst 0061A   ; LD ($FFFF),A
mapst 00628   ; LD ($FFFF),A
mapst 006BB   ; LD ($FFFF),A
mapst 007F8   ; LD ($FFFF),A
mapst 0083A   ; LD ($FFFF),A
mapst 00848   ; LD ($FFFF),A
mapst 0086D   ; LD ($FFFF),A
mapst 00895   ; LD ($FFFF),A
mapst 008C3   ; LD ($FFFF),A
mapst 008FE   ; LD ($FFFF),A
mapst 00915   ; LD ($FFFF),A
mapst 0095A   ; LD ($FFFF),A
mapst 009FC   ; LD ($FFFF),A
mapst 00AC6   ; LD ($FFFF),A
mapst 00B19   ; LD ($FFFF),A
mapst 00B33   ; LD ($FFFF),A
mapst 00C50   ; LD ($FFFF),A
mapst 00D16   ; LD ($FFFF),A
mapst 00D90   ; LD ($FFFF),A
mapst 00DE6   ; LD ($FFFF),A
mapst 00F5C   ; LD ($FFFF),A
mapst 00FD4   ; LD ($FFFF),A
mapst 0108A   ; LD ($FFFF),A
mapst 010A9   ; LD ($FFFF),A
mapst 01114   ; LD ($FFFF),A
mapst 0111F   ; LD ($FFFF),A
mapst 012E3   ; LD ($FFFF),A
mapst 015A4   ; LD ($FFFF),A
mapst 01BB8   ; LD ($FFFF),A
mapst 01C5A   ; LD ($FFFF),A
mapst 028F1   ; LD ($FFFF),A
mapst 02AC2   ; LD ($FFFF),A
mapst 02ADA   ; LD ($FFFF),A
mapst 02C58   ; LD ($FFFF),A

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Global Defense (USA, Europe, Brazil).cht, "Infinite Lives": RAM $C06C is the number of
# spare ships; held at 3 the game never reaches Game Over
poke "Infinite lives"
ar 00C0-6C03
endpoke

# Global Defense (USA, Europe, Brazil).cht, "Infinite Health": RAM $C136 is the energy
# bar at the bottom of the screen (25 segments, $19 is full); held at $19 the bar never
# drops
poke "Infinite energy"
ar 00C1-3619
endpoke
