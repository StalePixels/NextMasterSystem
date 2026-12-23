# Time Soldiers (USA, Europe, Brazil) (En), CRC32 51BD14BE, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from the sitescan output with a 600 s reference I/O log, then
# decided by hand.
#
# Decisions:
# - The io vector is $20 ($0020-$0022 hold $FF). RST $08 is a RET and RST $10 a short
#   delay loop; the game uses both after VDP control writes. The game has no RST $00.
# - The interrupt handler at $0038 only counts frames ($D01C, $D01D) and reads the status
#   port; the game waits for the count in its main loop.
# - $0100, $0103 and $0106 are a table of jumps: $0103 restarts the game without the
#   power-on delay, $0106 goes to $0B7F (bank 2 to slot 2, then $4003), and $0100 to $0B91,
#   a test screen (CHR BANK, COL R G B, COL BANK, SOUND). Their I/O and mapper sites are
#   patched; $0B91 is found by the scan only with $0100 as an entry.
# - $0A28 is the far call: bank H to slot 2, then a call of $80L, then the old bank (kept
#   in $DFFF) back. The far jump next to it at $0A3A and the VDP routine at $1447 are named
#   nowhere in the cart; their sites are patched all the same.
# - The input routines $0315 and $0387 can record the pads into $3C00-$3C02 and
#   $3E00-$3E02, cart ROM, when $D01E asks for it. Nothing in the cart sets those values
#   ($D01E is only ever 0 or 1 from the game's own code), and the reference wrote no cart
#   byte in 600 s, so the stores stay as they are.
# - Bank 7 is the sound driver, PSG and FM. The FM detect at $02ED-$0312 goes through the
#   runtime like every other port.
name Time Soldiers
cart 51BD14BE
hz any		; No-Intro regions USA, Europe, Brazil

# Time Soldiers (USA, Europe, Brazil).cht, "Infinite Lives P1": RAM $C013 is player 1's
# spare lives; the game takes one at each death and the code holds it at 9
poke "Infinite lives"
ar 00C0-1309
endpoke

# Time Soldiers (USA, Europe, Brazil).cht, "Invincible": RAM $D356 is a timer that runs
# after a hit; held at $4E, a hit that would kill the player no longer does
poke "Invincibility"
ar 00D3-564E
endpoke

vector 20 io
asm 00112 2   ; IM 1 -> IM 2
    im 2
endasm
site 00049   ; IN A,($BF)
site 00127   ; IN A,($BF)
site 00165   ; OUT ($BF),A
site 0016D   ; OUT ($BF),A
site 00171   ; OUT ($BE),A
site 00175   ; OUT ($BE),A
site 001A4   ; OUT ($BE),A
site 001A8   ; OUT ($BE),A
site 001CB   ; OUT ($BE),A
site 001CF   ; OUT ($BE),A
site 001E1   ; OUT ($BF),A
site 001E7   ; OUT ($BF),A
site 00219   ; OUT ($BE),A
site 00247   ; OUT ($BF),A
site 0024C   ; OUT ($BF),A
site 0025C   ; OUT ($BF),A
site 00261   ; OUT ($BF),A
site 0029D   ; IN A,($BF)
site 002A7   ; OUT ($BF),A
site 002AB   ; OUT ($BF),A
site 002B4   ; OUT ($3F),A
site 002B8   ; OUT ($3E),A
site 002D9   ; OUT ($BF),A
site 002DE   ; OUT ($BF),A
site 002E2   ; OUT ($BE),A
site 002ED   ; OUT ($F2),A
site 002EF   ; IN A,($F2)
site 002F8   ; OUT ($F2),A
site 002FA   ; IN A,($F2)
site 00312   ; OUT ($F2),A
site 0034B   ; IN A,($DC)
site 00353   ; IN A,($DD)
site 0036D   ; IN A,($DC)
site 00375   ; IN A,($DD)
site 00391   ; IN A,($DC)
site 00397   ; IN A,($DD)
site 003C9   ; IN A,($DC)
site 003E0   ; IN A,($DC)
site 00493   ; OUT ($BF),A
site 0049B   ; OUT ($BF),A
site 004B0   ; OUT ($BE),A
site 004B4   ; OUT ($BE),A
site 0056B   ; OUT ($BF),A
site 00570   ; OUT ($BF),A
site 00579   ; OUT ($BE),A
site 0057D   ; OUT ($BE),A
site 0079C   ; OUT ($BF),A
site 007A1   ; OUT ($BF),A
site 007AA   ; OUT ($BE),A
site 007BB   ; OUT ($BF),A
site 007C0   ; OUT ($BF),A
site 007C6   ; OUT ($BE),A
site 0088E   ; OUT ($BF),A
site 00896   ; OUT ($BF),A
site 00A0B   ; OUT ($BF),A
site 00A12   ; OUT ($BF),A
site 00A1D   ; OUT ($BF),A
site 00A24   ; OUT ($BF),A
site 00AEF   ; OUT ($3F),A
site 00AF1   ; IN A,($DD)
site 00AFB   ; OUT ($3F),A
site 00AFD   ; IN A,($DD)
site 00B05   ; OUT ($3F),A
site 00B14   ; IN A,($DD)
site 00B4E   ; IN A,($DD)
site 00B91   ; IN A,($BF)
site 010EF   ; OUT ($BF),A
site 010F5   ; OUT ($BF),A
site 01121   ; OUT ($BF),A
site 01129   ; OUT ($BF),A
site 01198   ; OUT ($BE),A
site 011AE   ; OUT ($BE),A
site 01379   ; OUT ($BF),A
site 01383   ; OUT ($BF),A
site 0138A   ; OUT ($BF),A
site 0144A   ; OUT ($BF),A: the routine at $1447, which nothing in the cart names
site 01450   ; OUT ($BF),A: the routine at $1447, which nothing in the cart names
site 01454   ; OUT ($BF),A: the routine at $1447, which nothing in the cart names
site 0145D   ; OUT ($BF),A
site 01461   ; OUT ($BF),A
site 01464   ; IN A,($BE)
site 0149C   ; OUT ($BF),A
site 014A7   ; OUT ($BF),A
site 014B1   ; OUT ($BE),A
site 014B8   ; OUT ($BE),A
site 014BD   ; OUT ($BE),A
site 014EF   ; OUT ($BE),A
site 014F3   ; OUT ($BE),A
site 01516   ; OUT ($BF),A
site 0151D   ; OUT ($BF),A
site 0152B   ; OUT ($BF),A
site 01534   ; OUT ($BF),A
site 0153D   ; IN A,($BE)
site 01544   ; IN A,($BE)
site 0155E   ; IN A,($BE)
site 01566   ; OUT ($BF),A
site 0156C   ; OUT ($BF),A
site 01596   ; OUT ($BF),A
site 015A1   ; OUT ($BF),A
site 015A5   ; OUT ($BE),A
site 015AC   ; OUT ($BE),A
site 015B4   ; OUT ($BE),A
site 015BA   ; OUT ($BF),A
site 015C0   ; OUT ($BF),A
site 1C0DB   ; OUT ($7F),A
site 1C0F0   ; OUT ($F0),A
site 1C0F7   ; OUT ($F1),A
site 1C101   ; OUT ($F0),A
site 1C10A   ; OUT ($F1),A
site 1C185   ; OUT ($7F),A
site 1C18F   ; OUT ($F0),A
site 1C196   ; OUT ($F1),A
site 1C19E   ; OUT ($F0),A
site 1C1B0   ; OUT ($F1),A
site 1C1F9   ; OUT ($7F),A
site 1C20B   ; OUT ($7F),A
site 1C234   ; OUT ($F0),A
site 1C239   ; OUT ($F1),A
site 1C240   ; OUT ($F0),A
site 1C24B   ; OUT ($F1),A
site 1C2D6   ; OUT ($7F),A
site 1C33F   ; OUT ($F0),A
site 1C346   ; OUT ($F1),A
site 1C350   ; OUT ($F0),A
site 1C359   ; OUT ($F1),A
site 1C3EF   ; OUT ($F0),A
site 1C3FC   ; OUT ($F1),A
site 1C409   ; OUT ($F0),A
site 1C41B   ; OUT ($F1),A
site 1C41E   ; OUT ($F0),A
site 1C427   ; OUT ($F0),A
site 1C438   ; OUT ($F0),A
site 1C49A   ; OUT ($F0),A
site 1C49F   ; OUT ($F1),A
site 1C4AF   ; OUT ($F0),A
site 1C4BC   ; OUT ($F1),A
site 1C610   ; OUT ($F0),A
site 1C619   ; OUT ($F1),A
site 1C627   ; OUT ($F0),A
site 1C62E   ; OUT ($F1),A
site 1C63B   ; OUT ($F0),A
site 1C640   ; OUT ($F1),A
mapst 00119   ; LD ($FFFC),A
mapst 0011C   ; LD ($FFFD),A
mapst 00120   ; LD ($FFFE),A
mapst 00124   ; LD ($FFFF),A
mapst 001F3   ; LD ($FFFF),A
mapst 0022B   ; LD ($FFFF),A
mapst 0023A   ; LD ($FFFF),A
mapst 002BC   ; LD ($FFFC),A
mapst 002BF   ; LD ($FFFD),A
mapst 002C3   ; LD ($FFFE),A
mapst 002C7   ; LD ($FFFF),A
mapst 00A2D   ; LD ($FFFF),A
mapst 00A36   ; LD ($FFFF),A
mapst 00A3B   ; LD ($FFFF),A: the far jump at $0A3A, which nothing in the cart names
mapst 00B88   ; LD ($FFFF),A
mapst 00FC7   ; LD ($FFFF),A
mapst 00FD6   ; LD ($FFFF),A
mapst 01020   ; LD ($FFFF),A
mapst 01036   ; LD ($FFFF),A
mapst 01079   ; LD ($FFFF),A
mapst 010BC   ; LD ($FFFF),A
mapst 01145   ; LD ($FFFF),A
mapst 011BB   ; LD ($FFFF),A
mapst 011E3   ; LD ($FFFF),A
mapst 0124A   ; LD ($FFFF),A
mapst 01256   ; LD ($FFFF),A
mapst 01299   ; LD ($FFFF),A
mapst 012D3   ; LD ($FFFF),A
mapst 013D2   ; LD ($FFFF),A
mapst 013DF   ; LD ($FFFF),A
mapst 01407   ; LD ($FFFF),A
mapst 01442   ; LD ($FFFF),A
mapst 015CB   ; LD ($FFFF),A
mapst 01951   ; LD ($FFFF),A
