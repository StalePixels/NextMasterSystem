# Taito Chase H.Q. (Europe), CRC32 85CFC9C9, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the vector. The game starts at
#   $0003. No code path in the cart uses an RST.
# - The main loop runs a set of tasks: the loop at $0399 calls each task's handler through
#   the table at $0435 (handler, data area): $3541, $3C72, $408B, $451D, $22B6 and $10B9.
#   $125F jumps through the table at $12B0 (indexed by ($C20E), entries $12C4-$17CC). The
#   scanner reads neither table; their code is scanned with --entry and its sites are here.
# - The road scrolls line by line. The line interrupt handler (copied from ROM $0533 to
#   $DF00) sets register 8 from the table at $DD00 on every line from 87. The rastercode
#   routine works out the same 192 values from RAM once a frame. The sites of the copied
#   code are patched in the ROM source and keep their plain inline code.
# - With the rastercode table in use the game gets no line interrupts. The frame wait at
#   $0459 waits at $046D for ($DF10), which only the line handler writes, to pass $30
#   (line 136), and would wait for ever. The cave there waits for the V counter to reach
#   line 136-191 instead, so the table at $DD00 still changes only after line 136.
# - Unused code (no call, jump, address load or table word names it): the register 1
#   write at $07AF, the VRAM copy at $07F4 and the name table word write at $085D.
# - Banks 2-15 hold data only: no call or jump goes into slot 2. The byte scan rows there,
#   and the one at $755B (a table of $79xx words in bank 1), are data.
name Taito Chase H.Q.
cart 85CFC9C9
hz 50
# No free RST vector: $0000-$0002 (DI; IM 1) becomes the vector,
# the game starts at $0003 (the framework does DI and IM 2).
vector 00 io
start 0003
site 00039   ; IN A,($BF)
site 0032E   ; OUT ($3E),A
site 00332   ; OUT ($3F),A
site 00374   ; OUT (C),L
site 00376   ; OUT (C),H
site 0037B   ; OUT (C),L
site 0037D   ; OUT (C),H
site 00479   ; OUT ($BF),A
site 0047D   ; OUT ($BF),A
site 004B4   ; OUT ($BF),A
site 004B8   ; OUT ($BF),A
site 004BD   ; OUT ($BF),A
site 004C1   ; OUT ($BF),A
site 004CD   ; OUT ($BF),A
site 004D1   ; OUT ($BF),A
site 004FA   ; OUT ($BF),A
site 004FE   ; OUT ($BF),A
site 00506   ; OUT ($BF),A
site 0050A   ; OUT ($BF),A
site 0052B   ; IN A,($BF)
site 00538   ; IN A,($7E)
site 00545   ; OUT ($BF),A
site 00549   ; OUT ($BF),A
site 00550   ; OUT ($BF),A
site 00554   ; OUT ($BF),A
site 0075A   ; OUT ($BF),A
site 00762   ; OUT ($BF),A
site 00767   ; OUTI
site 00769   ; OUTI
site 007C8   ; OUT ($BF),A
site 007CC   ; OUT ($BF),A
site 007CE   ; IN A,($BF)
site 007DD   ; OUT ($BF),A
site 007E0   ; OUT ($BF),A
site 00809   ; OUT ($BF),A
site 0080E   ; OUT ($BF),A
site 0081C   ; OUTI
site 0081E   ; OUTI
site 00820   ; OUTI
site 00822   ; OUTI
site 00824   ; OUTI
site 00826   ; OUTI
site 00828   ; OUTI
site 0082A   ; OUTI
site 0082C   ; OUTI
site 0082E   ; OUTI
site 00830   ; OUTI
site 00832   ; OUTI
site 00834   ; OUTI
site 00836   ; OUTI
site 00838   ; OUTI
site 0083A   ; OUTI
site 00846   ; OUTI
site 00848   ; OUTI
site 0084A   ; OUTI
site 0084C   ; OUTI
site 0084E   ; OUTI
site 00850   ; OUTI
site 00852   ; OUTI
site 00854   ; OUTI
site 0085A   ; OTIR
site 00873   ; OUT ($BF),A
site 0087B   ; OUT ($BF),A
site 00880   ; OUTI
site 00882   ; OUTI
site 00888   ; OUT ($BF),A
site 0088D   ; OUT ($BF),A
site 00892   ; OUT ($BE),A
site 00897   ; OUT ($BE),A
site 008CF   ; OUT ($BF),A
site 008D4   ; OUT ($BF),A
site 008DB   ; OUT ($BE),A
site 00B88   ; OUT ($DE),A
site 00B8A   ; IN A,($DC)
site 00B94   ; IN A,($DD)
site 00BA7   ; IN A,($DD)
site 00F91   ; IN A,($BF)
site 0472C   ; OUT ($7F),A
site 04744   ; OUT ($7F),A
site 0474D   ; OUT ($7F),A
site 0476F   ; OUT ($7F),A
site 04778   ; OUT ($7F),A
site 04786   ; OUT ($7F),A
site 0478A   ; OUT ($7F),A
site 04BC4   ; OUT ($7F),A
site 04BC8   ; OUT ($7F),A
site 04BCC   ; OUT ($7F),A
site 04BD0   ; OUT ($7F),A
site 04CED   ; OUT ($7F),A
site 04D06   ; OUT ($7F),A
mapldk 00319   # LD HL,$FFFC; LD (HL),$80
maphl 0031F   # LD (HL),$00, HL = $FFFD
maphl 00322   # LD (HL),$01, HL = $FFFE
maphl 00325   # LD (HL),$02, HL = $FFFF
mapst 00524   ; LD ($FFFF),A
mapst 0060F   ; LD ($FFFF),A
mapst 0069E   ; LD ($FFFF),A
mapst 022D3   ; LD ($FFFF),A
# The frame wait: wait for line 136-191 by the V counter, not for ($DF10).
asm 0046D 9   ; LD HL,$DF10 : LD A,$30 : CP (HL) : JP NC,$0472
    rst 0
    db $0A        ; IN A,($7E)
    sub $88
    cp $38
    jr nc,$-6
endasm
# The line interrupt handler at $DF00 is copied from ROM $0533-$0559; its I/O is patched
# in the ROM source. With the raster hook its interrupts are not delivered.
plain 00545
plain 00549
plain 00550
plain 00554
rastercode chase-hq-raster.asm

# Taito Chase H.Q. (Europe).cht, "Infinite Turbo's": RAM $C282 is the turbos left; held at 3
# the TURBO count stays full however often the turbo is used
poke "Infinite turbos"
ar 00C2-8203
endpoke

# Taito Chase H.Q. (Europe).cht, "Infinite Time": RAM $C238 is the seconds left, in
# binary; held at $36 the clock never reaches 0
poke "Infinite time"
ar 00C2-3836
endpoke

# Taito Chase H.Q. (Europe).cht, "Infinite Continues": RAM $C222 is the continues left;
# held at 3 each continue leaves it at 3
poke "Infinite continues"
ar 00C2-2203
endpoke

# Taito Chase H.Q. (Europe) (Action Replay).cht, "Level Select (Replace X With 0-2 To
# Change The Round)": RAM $C221 is the round, 0 to 2 for rounds 1 to 3
poke "Start round"
ar 00C2-21??
endpoke

# Taito Chase H.Q. (Europe) (Action Replay).cht, "Level Select (Replace X With 0-4 To
# Change The Stage)": RAM $C220 is the stage, 0 to 4 for stages 1 to 5
poke "Start stage"
ar 00C2-20??
endpoke
