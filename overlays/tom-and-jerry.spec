# Tom and Jerry - The Movie (Europe, Brazil) (En), CRC32 BF7B7285, 256K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output with no reference I/O log, then decided by hand.
#
# Decisions:
# - No free RST vector ($0008-$0030 are the game's), so $0000 is the io vector. The game has
#   no RST $00 of its own.
# - The draft was made from a scan with these extra entry points; without them the scanner
#   reaches about a third less code and misses I/O and mapper stores the game runs:
#   - $13F8 and $1401 end with a jump into an unrolled LDI run in RAM ($CBBF-$CBFF, built at
#     $62A2), so the scanner takes calls to them as calls that do not return. The return
#     addresses $12AD, $1327, $139B, $141D, $4B5D, $6165 and $6192 are entries.
#   - The frame handler dispatches through the table at $0201 by the mode in $C201; entries
#     $020F (the VDP update) and $0222.
#   - $0070-$0123 is a table of JP to the game's library routines; every target is an entry.
#   - 7:8000: the sound driver, called through $02B2 with the bank in B ($0F50, $0F69).
#   - 3:9A52: the end of a bank 3 state routine, reached only through JP $9A6B at $9ACD.
# - $0759-$07D7: an unrolled OUTD run that no call, jump or table names. Its OUTD get site
#   lines all the same; patching code that never runs costs nothing.
# - $01B9: the frame handler wrote the display off, did its VDP work (name table columns at
#   $1EFD, tiles at $0906, the sprite table, the palette) and wrote H and V scroll and the
#   display on at $01CE-$01EB. On the Next that work runs into the picture in scrolling
#   frames, and up to 57 lines at the top showed black. The block leaves the display on and writes
#   registers 8 and 9 from the game's scroll ($CB13, $CB16) at the start of the handler
#   (page 0, scroll_early), so the picture shows the new scroll from its first line; the
#   writes at $01CE-$01E0 write the same values again.
# - $0243 times a frame to tell PAL from NTSC ($C214). The Next gives the PAL result, as a
#   PAL Master System: the clock at $040D counts 100 a frame and the frame handler's delay
#   at $0262 runs.
# - Port $F2 (FM): $0195 writes 0 to it and never reads it; the game has no FM driver.
# - The I/O byte patterns at $87D7 and $A77B in bank 13 are graphics, the store at $5CA7 is
#   the operand of CALL $0299, and the store at $A074 is data in bank 2 reached through a
#   13th entry read past the end of the state table at $0270 (verdict false in
#   data/scan-verdicts.tsv). The other byte patterns no path reached are tile maps and
#   graphics in banks 3, 5, 9 and 11.
name Tom and Jerry - The Movie
cart BF7B7285
hz 50		; No-Intro regions Europe, Brazil
vector 00 io
start 0003
asm 001B9 11   ; LD A,($C3E1); AND $BF; OUT ($BF),A; LD A,$81; OUT ($BF),A: display off in the frame handler
    rst $00
    db far_io, pg_scroll_early, ent_scroll_early
endasm
page 0 scroll_early
scroll_early:           ; registers 8 and 9 from the game's scroll ($CB13, $CB16), as $01CE-$01E0 write them
    ld a,($cb13)
    neg
    rst $00
    db $05              ; OUT ($BF),A
    ld a,$88
    rst $00
    db $05
    ld a,($cb16)
    rst $00
    db $05
    ld a,$89
    rst $00
    db $05
    ret
endpage
asm 00029 2   ; IM 1 -> IM 2
    im 2
endasm
site 00147   ; IN A,($BF)
site 0014B   ; OUT ($BF),A
site 0014F   ; OUT ($BF),A
site 0019A   ; OUT ($3E),A
site 0019D   ; OUT ($F2),A
site 001A5   ; OUT ($3E),A
site 001A9   ; OUT ($3F),A
site 001AC   ; IN A,($BF)
site 001AE   ; IN A,($DD)
site 001D3   ; OUT ($BF),A
site 001D7   ; OUT ($BF),A
site 001DC   ; OUT ($BF),A
site 001E0   ; OUT ($BF),A
site 001E7   ; OUT ($BF),A
site 001EB   ; OUT ($BF),A
site 00233   ; OUT ($BF),A
site 00237   ; OUT ($BF),A
site 00247   ; IN A,($BF)
site 00249   ; IN A,($BF)
site 00255   ; IN A,($BF)
site 002F0   ; IN A,($DC)
site 0030D   ; IN A,($DD)
site 004CC   ; OUT (C),L
site 004CE   ; OUT (C),H
site 004D2   ; IN A,($BF)
site 004DD   ; OUT ($BF),A
site 004E0   ; OUT ($BF),A
site 004E6   ; OUT ($BE),A
site 004F3   ; OUT ($BE),A
site 00658   ; OUTI
site 0065A   ; OUTI
site 0065C   ; OUTI
site 0065E   ; OUTI
site 00660   ; OUTI
site 00662   ; OUTI
site 00664   ; OUTI
site 00666   ; OUTI
site 00668   ; OUTI
site 0066A   ; OUTI
site 0066C   ; OUTI
site 0066E   ; OUTI
site 00670   ; OUTI
site 00672   ; OUTI
site 00674   ; OUTI
site 00676   ; OUTI
site 00678   ; OUTI
site 0067A   ; OUTI
site 0067C   ; OUTI
site 0067E   ; OUTI
site 00680   ; OUTI
site 00682   ; OUTI
site 00684   ; OUTI
site 00686   ; OUTI
site 00688   ; OUTI
site 0068A   ; OUTI
site 0068C   ; OUTI
site 0068E   ; OUTI
site 00690   ; OUTI
site 00692   ; OUTI
site 00694   ; OUTI
site 00696   ; OUTI
site 00698   ; OUTI
site 0069A   ; OUTI
site 0069C   ; OUTI
site 0069E   ; OUTI
site 006A0   ; OUTI
site 006A2   ; OUTI
site 006A4   ; OUTI
site 006A6   ; OUTI
site 006A8   ; OUTI
site 006AA   ; OUTI
site 006AC   ; OUTI
site 006AE   ; OUTI
site 006B0   ; OUTI
site 006B2   ; OUTI
site 006B4   ; OUTI
site 006B6   ; OUTI
site 006B8   ; OUTI
site 006BA   ; OUTI
site 006BC   ; OUTI
site 006BE   ; OUTI
site 006C0   ; OUTI
site 006C2   ; OUTI
site 006C4   ; OUTI
site 006C6   ; OUTI
site 006C8   ; OUTI
site 006CA   ; OUTI
site 006CC   ; OUTI
site 006CE   ; OUTI
site 006D0   ; OUTI
site 006D2   ; OUTI
site 006D4   ; OUTI
site 006D6   ; OUTI
site 006D8   ; OUTI
site 006DA   ; OUTI
site 006DC   ; OUTI
site 006DE   ; OUTI
site 006E0   ; OUTI
site 006E2   ; OUTI
site 006E4   ; OUTI
site 006E6   ; OUTI
site 006E8   ; OUTI
site 006EA   ; OUTI
site 006EC   ; OUTI
site 006EE   ; OUTI
site 006F0   ; OUTI
site 006F2   ; OUTI
site 006F4   ; OUTI
site 006F6   ; OUTI
site 006F8   ; OUTI
site 006FA   ; OUTI
site 006FC   ; OUTI
site 006FE   ; OUTI
site 00700   ; OUTI
site 00702   ; OUTI
site 00704   ; OUTI
site 00706   ; OUTI
site 00708   ; OUTI
site 0070A   ; OUTI
site 0070C   ; OUTI
site 0070E   ; OUTI
site 00710   ; OUTI
site 00712   ; OUTI
site 00714   ; OUTI
site 00716   ; OUTI
site 00718   ; OUTI
site 0071A   ; OUTI
site 0071C   ; OUTI
site 0071E   ; OUTI
site 00720   ; OUTI
site 00722   ; OUTI
site 00724   ; OUTI
site 00726   ; OUTI
site 00728   ; OUTI
site 0072A   ; OUTI
site 0072C   ; OUTI
site 0072E   ; OUTI
site 00730   ; OUTI
site 00732   ; OUTI
site 00734   ; OUTI
site 00736   ; OUTI
site 00738   ; OUTI
site 0073A   ; OUTI
site 0073C   ; OUTI
site 0073E   ; OUTI
site 00740   ; OUTI
site 00742   ; OUTI
site 00744   ; OUTI
site 00746   ; OUTI
site 00748   ; OUTI
site 0074A   ; OUTI
site 0074C   ; OUTI
site 0074E   ; OUTI
site 00750   ; OUTI
site 00752   ; OUTI
site 00754   ; OUTI
site 00756   ; OUTI
site 007FC   ; OUT ($BF),A
site 00800   ; OUT ($BF),A
site 0080C   ; IN A,($BF)
site 00818   ; OUT ($BF),A
site 0081C   ; OUT ($BF),A
site 00828   ; OUT ($BE),A
site 0082B   ; OUT ($BE),A
site 00840   ; OUT ($BE),A
site 00845   ; OUT ($BE),A
site 00857   ; OUT ($BF),A
site 0085A   ; OUT ($BF),A
site 00860   ; OUTI
site 00862   ; OUTI
site 00877   ; OUT ($BF),A
site 0087A   ; OUT ($BF),A
site 00882   ; OUTI
site 00888   ; OUTI
site 0089F   ; OUT ($BE),A
site 008A2   ; OUT ($BE),A
site 008B8   ; OUT ($BE),A
site 008BD   ; OUT ($BE),A
site 008F5   ; OUTI
site 0090A   ; OUTI
site 00910   ; OUTI
site 00916   ; OUTI
site 0091C   ; OUTI
site 00922   ; OUTI
site 00928   ; OUTI
site 0092E   ; OUTI
site 00934   ; OUTI
site 0093A   ; OUTI
site 00940   ; OUTI
site 00946   ; OUTI
site 0094C   ; OUTI
site 00952   ; OUTI
site 00958   ; OUTI
site 0095E   ; OUTI
site 00964   ; OUTI
site 0096A   ; OUTI
site 00970   ; OUTI
site 00976   ; OUTI
site 0097C   ; OUTI
site 00982   ; OUTI
site 00988   ; OUTI
site 0098E   ; OUTI
site 00994   ; OUTI
site 0099A   ; OUTI
site 009A0   ; OUTI
site 009A6   ; OUTI
site 009AC   ; OUTI
site 009B2   ; OUTI
site 009B8   ; OUTI
site 009BE   ; OUTI
site 009C4   ; OUTI
site 01ED7   ; OUT ($BF),A
site 01EDD   ; OUT ($BF),A
site 01F17   ; OUT ($BF),A
site 01F1A   ; OUT ($BF),A
site 01F24   ; OUTI
site 01F26   ; OUTI
site 01F57   ; OUT ($BF),A
site 01F5C   ; OUT ($BF),A
site 01F5E   ; IN A,($BE)
site 01F64   ; OUT ($BF),A
site 01F67   ; OUT ($BF),A
site 01F6A   ; OUT ($BE),A
site 0571C   ; IN A,($BE)
site 06654   ; OUT ($BF),A
site 0665A   ; OUT ($BF),A
site 06698   ; OUT ($BE),A
site 066A9   ; OUT ($BF),A
site 066AF   ; OUT ($BF),A
site 066ED   ; OUT ($BE),A
site 066FE   ; OUT ($BF),A
site 06704   ; OUT ($BF),A
site 06742   ; OUT ($BE),A
site 06753   ; OUT ($BF),A
site 06759   ; OUT ($BF),A
site 06797   ; OUT ($BE),A
site 067A8   ; OUT ($BF),A
site 067AE   ; OUT ($BF),A
site 06817   ; OUT ($BE),A
site 0681F   ; OUT ($BF),A
site 06825   ; OUT ($BF),A
site 06876   ; OUT ($BE),A
site 06BAD   ; OUT ($BF),A
site 06BB5   ; OUT ($BF),A
site 06BBE   ; IN A,($BE)
site 073E3   ; IN A,($BE)
site 074EC   ; IN A,($BE)
site 0750F   ; IN A,($BE)
site 07BCA   ; IN A,($BE)
site 07C5D   ; IN A,($BE)
site 07D62   ; OUT (C),L
site 07D64   ; OUT (C),H
site 0C025   ; OUT ($BF),A
site 0C029   ; OUT ($BF),A
site 0DA7F   ; OUT ($BF),A
site 0DA83   ; OUT ($BF),A
site 1C1E2   ; OUT ($7F),A
site 1C308   ; OUT ($7F),A
site 1C49A   ; OTIR
site 1C5B2   ; OUT ($7F),A
site 1C5BC   ; OUT ($7F),A
site 1C5D9   ; OUT ($7F),A
site 1C6DD   ; OUT ($7F),A
site 1C76B   ; OUT ($7F),A
site 1C80D   ; OUT ($7F),A
site 1C816   ; OUT ($7F),A
site 1C826   ; OUT ($7F),A
site 1C8A2   ; OUT ($7F),A
mapst 00049   ; LD ($FFFF),A
mapldk 00151   # LD HL,$FFFC; LD (HL),$00
maphl 00157   # LD (HL),$00, HL = $FFFD
maphl 0015A   # LD (HL),$01, HL = $FFFE
maphl 0015D   # LD (HL),$02, HL = $FFFF
mapst 0023F   ; LD ($FFFF),A
mapst 002B7   ; LD ($FFFF),A
mapst 004B0   ; LD ($FFFF),A
mapst 00A23   ; LD ($FFFF),A
mapst 00A87   ; LD ($FFFF),A
mapst 00AA5   ; LD ($FFFF),A
mapst 00AB6   ; LD ($FFFF),A
mapst 00E66   ; LD ($FFFF),A
mapst 00E97   ; LD ($FFFF),A
mapst 00F83   ; LD ($FFFF),A
mapst 01203   ; LD ($FFFF),A
mapst 01293   ; LD ($FFFF),A
mapst 01342   ; LD ($FFFF),A
mapst 01428   ; LD ($FFFF),A
mapst 01437   ; LD ($FFFF),A
mapst 016EF   ; LD ($FFFF),A
mapst 01D65   ; LD ($FFFF),A
mapst 01DF7   ; LD ($FFFF),A
mapst 02571   ; LD ($FFFF),A
mapst 0257F   ; LD ($FFFF),A
mapst 0261B   ; LD ($FFFF),A
mapst 02626   ; LD ($FFFF),A
mapst 0271F   ; LD ($FFFF),A
mapst 0272D   ; LD ($FFFF),A
mapst 027D1   ; LD ($FFFF),A
mapst 027DC   ; LD ($FFFF),A
mapst 02894   ; LD ($FFFF),A
mapst 028A2   ; LD ($FFFF),A
mapst 02CC9   ; LD ($FFFF),A
mapst 02CD4   ; LD ($FFFF),A
mapst 04CC7   ; LD ($FFFF),A
mapst 04DFD   ; LD ($FFFF),A
mapst 04E05   ; LD ($FFFF),A
mapst 0592F   ; LD ($FFFF),A
mapst 0594F   ; LD ($FFFF),A
mapst 05A26   ; LD ($FFFF),A
mapst 05F14   ; LD ($FFFF),A
mapst 05F5C   ; LD ($FFFF),A
mapst 05FA2   ; LD ($FFFF),A
mapst 0616C   ; LD ($FFFF),A
mapst 06186   ; LD ($FFFF),A
mapst 06198   ; LD ($FFFF),A
mapst 062B6   ; LD ($FFFF),A
mapst 06425   ; LD ($FFFF),A
mapst 06486   ; LD ($FFFF),A
mapst 0655C   ; LD ($FFFF),A
mapst 06579   ; LD ($FFFF),A
mapst 065E2   ; LD ($FFFF),A
mapst 06626   ; LD ($FFFF),A
mapst 0687F   ; LD ($FFFF),A
mapst 06BC4   ; LD ($FFFF),A
mapst 06C1E   ; LD ($FFFF),A
mapst 06C24   ; LD ($FFFF),A
mapst 06CAC   ; LD ($FFFF),A
mapst 06F32   ; LD ($FFFF),A
mapst 06F4C   ; LD ($FFFF),A
mapst 07060   ; LD ($FFFF),A
mapst 07068   ; LD ($FFFF),A
mapst 0707E   ; LD ($FFFF),A
mapst 07088   ; LD ($FFFF),A
mapst 071A5   ; LD ($FFFF),A
mapst 071B0   ; LD ($FFFF),A
mapst 071CF   ; LD ($FFFF),A
mapst 0722F   ; LD ($FFFF),A
mapst 0723A   ; LD ($FFFF),A
mapst 072B9   ; LD ($FFFF),A
mapst 072C4   ; LD ($FFFF),A
mapst 072F0   ; LD ($FFFF),A
mapst 07304   ; LD ($FFFF),A
mapst 076A4   ; LD ($FFFF),A
mapst 076D1   ; LD ($FFFF),A
mapst 07703   ; LD ($FFFF),A
mapst 079A9   ; LD ($FFFF),A
mapst 079E6   ; LD ($FFFF),A
mapst 002C0   # LD ($FFFF),A; after POP AF; 32 bytes of valid code before it
site 00759   ; OUTD
site 0075B   ; OUTD
site 0075D   ; OUTD
site 0075F   ; OUTD
site 00761   ; OUTD
site 00763   ; OUTD
site 00765   ; OUTD
site 00767   ; OUTD
site 00769   ; OUTD
site 0076B   ; OUTD
site 0076D   ; OUTD
site 0076F   ; OUTD
site 00771   ; OUTD
site 00773   ; OUTD
site 00775   ; OUTD
site 00777   ; OUTD
site 00779   ; OUTD
site 0077B   ; OUTD
site 0077D   ; OUTD
site 0077F   ; OUTD
site 00781   ; OUTD
site 00783   ; OUTD
site 00785   ; OUTD
site 00787   ; OUTD
site 00789   ; OUTD
site 0078B   ; OUTD
site 0078D   ; OUTD
site 0078F   ; OUTD
site 00791   ; OUTD
site 00793   ; OUTD
site 00795   ; OUTD
site 00797   ; OUTD
site 00799   ; OUTD
site 0079B   ; OUTD
site 0079D   ; OUTD
site 0079F   ; OUTD
site 007A1   ; OUTD
site 007A3   ; OUTD
site 007A5   ; OUTD
site 007A7   ; OUTD
site 007A9   ; OUTD
site 007AB   ; OUTD
site 007AD   ; OUTD
site 007AF   ; OUTD
site 007B1   ; OUTD
site 007B3   ; OUTD
site 007B5   ; OUTD
site 007B7   ; OUTD
site 007B9   ; OUTD
site 007BB   ; OUTD
site 007BD   ; OUTD
site 007BF   ; OUTD
site 007C1   ; OUTD
site 007C3   ; OUTD
site 007C5   ; OUTD
site 007C7   ; OUTD
site 007C9   ; OUTD
site 007CB   ; OUTD
site 007CD   ; OUTD
site 007CF   ; OUTD
site 007D1   ; OUTD
site 007D3   ; OUTD
site 007D5   ; OUTD
site 007D7   ; OUTD

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Tom and Jerry - The Movie (Europe, Brazil).cht, "Infinite Health": RAM $C439 is Tom's
# health (8 is full); the code holds it at 8
poke "Infinite health"
ar 00C4-3908
endpoke

# Tom and Jerry - The Movie (Europe, Brazil).cht, "Invulnerability": RAM $C42B is the hit
# timer; held at $90 a hit is ignored, so Tom does not flash and loses no health
poke "Invincibility"
ar 00C4-2B90
endpoke

# Tom and Jerry - The Movie (Europe) (Action Replay).cht, "Infinite Continues": RAM $CB80
# is the continue count shown on the Game Over screen; the code holds it at 9
poke "Infinite continues"
ar 00CB-8009
endpoke
