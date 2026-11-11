# Super Tetris (Taiwan) (En), CRC32 BD1CC7DF, 64K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from sitescan output with extra entry points (below), then
# decided by hand.
#
# Decisions:
# - The io vector is $20: $0011-$0037 are NOP filler that nothing runs (RST $10 is a
#   JP (HL)), and the game uses no RST but RST $08. IM 1 at $0001 becomes IM 2.
# - Bank 1 holds the sound driver at $4000. The game puts it in slot 2 and calls $8000 (play,
#   from the interrupt handler at $0388) and $8003 (stop, $05FD). The bank routine $73C0
#   writes A to $FFFF, with 0 taken as 1, so "bank 0" in $0396 is bank 1. The scanner
#   reaches the driver's PSG sites only with 1:8000 and 1:8003 as entries.
# - $0080-$00FC and $0100-$0120 are tables of jumps into the game's library routines. Their
#   targets are scanned as entries too.
# - Port $10 is read at $3CA0, $3CB0, $3D40, $3D70, $7047, $7421 and $7440, and $0C and $18
#   are written at $3CA7 and $3D74. On a Master System these ports are not decoded: the
#   runtime reads $FF and ignores the writes, as the reference (sg1000m3) does.
# - The reset path $3D40 copies $3D58-$3D63 to $C910 and runs it there; the copy carries the
#   mapst patch of $3D5E. Its JP $0000 runs the patched start again.
# - $015D-$01CF (a second sprite table upload), $0AF1-$0B34, $0D15-$0D32 and $3FC0-$3FEF are
#   code that nothing in the cart reaches (verdict unused in data/scan-verdicts.tsv).
name Super Tetris
cart BD1CC7DF
hz 60		; No-Intro region Taiwan
vector 20 io
asm 00001 2   ; IM 1 -> IM 2
    im 2
endasm
site 00045   ; IN A,($BF)
site 00179   ; OUT ($BF),A
site 0017E   ; OUT ($BF),A
site 0018E   ; OUT ($BF),A
site 00193   ; OUT ($BF),A
site 001D0   ; OUTI
site 001D2   ; OUTI
site 001D4   ; OUTI
site 001D6   ; OUTI
site 001D8   ; OUTI
site 001DA   ; OUTI
site 001DC   ; OUTI
site 001DE   ; OUTI
site 001E0   ; OUTI
site 001E2   ; OUTI
site 001E4   ; OUTI
site 001E6   ; OUTI
site 001E8   ; OUTI
site 001EA   ; OUTI
site 001EC   ; OUTI
site 001EE   ; OUTI
site 001F0   ; OUTI
site 001F2   ; OUTI
site 001F4   ; OUTI
site 001F6   ; OUTI
site 001F8   ; OUTI
site 001FA   ; OUTI
site 001FC   ; OUTI
site 001FE   ; OUTI
site 00200   ; OUTI
site 00202   ; OUTI
site 00204   ; OUTI
site 00206   ; OUTI
site 00208   ; OUTI
site 0020A   ; OUTI
site 0020C   ; OUTI
site 0020E   ; OUTI
site 00210   ; OUTI
site 00212   ; OUTI
site 00214   ; OUTI
site 00216   ; OUTI
site 00218   ; OUTI
site 0021A   ; OUTI
site 0021C   ; OUTI
site 0021E   ; OUTI
site 00220   ; OUTI
site 00222   ; OUTI
site 00224   ; OUTI
site 00226   ; OUTI
site 00228   ; OUTI
site 0022A   ; OUTI
site 0022C   ; OUTI
site 0022E   ; OUTI
site 00230   ; OUTI
site 00232   ; OUTI
site 00234   ; OUTI
site 00236   ; OUTI
site 00238   ; OUTI
site 0023A   ; OUTI
site 0023C   ; OUTI
site 0023E   ; OUTI
site 00240   ; OUTI
site 00242   ; OUTI
site 00244   ; OUTI
site 00246   ; OUTI
site 00248   ; OUTI
site 0024A   ; OUTI
site 0024C   ; OUTI
site 0024E   ; OUTI
site 00258   ; OUT ($BF),A
site 0025F   ; OUT ($BF),A
site 0026C   ; OUTI
site 0027A   ; OUT ($BF),A
site 0027F   ; OUT ($BF),A
site 00285   ; OUT ($BF),A
site 0028A   ; OUT ($BF),A
site 002FE   ; IN A,($DC)
site 0031D   ; IN A,($DD)
site 0037B   ; OUT ($BF),A
site 00380   ; OUT ($BF),A
site 00411   ; IN A,($BF)
site 0041C   ; OUTI
site 00421   ; OUT ($BE),A
site 0046A   ; IN A,($BF)
site 0068D   ; OUT ($BF),A
site 00692   ; OUT ($BF),A
site 00697   ; OUT ($BF),A
site 006A1   ; OUT ($BF),A
site 006B1   ; OUT ($BE),A
site 006BB   ; OUT ($BE),A
site 006D8   ; OUTI
site 006E0   ; OUT (C),A
site 00739   ; OUT ($BE),A
site 0073E   ; OUT ($BE),A
site 00794   ; OUT ($BE),A
site 0079E   ; OUT ($BE),A
site 00856   ; OUTI
site 00870   ; OUT ($BE),A
site 0087D   ; OUT ($BF),A
site 00883   ; OUT ($BF),A
site 0088A   ; OTIR
site 008A4   ; OUT ($BF),A
site 008A7   ; OUT ($BF),A
site 008B1   ; OUTI
site 008B3   ; OUTI
site 026E8   ; OUT ($BE),A
site 026F1   ; OUT ($BE),A
site 026F7   ; OUT ($BF),A
site 02701   ; OUT ($BF),A
site 027F3   ; OUT ($BE),A
site 027FF   ; OUT ($BE),A
site 0371E   ; IN A,($DC)
site 03A75   ; OUT ($BE),A
site 03A81   ; OUT ($BE),A
site 03A9F   ; OUT ($BF),A
site 03AA9   ; OUT ($BF),A
site 03C44   ; OUT ($BE),A
site 03C4B   ; OUT ($BE),A
site 03CA0   ; IN A,($10)
site 03CA7   ; OUT ($0C),A
site 03CB0   ; IN A,($10)
site 03D40   ; IN A,($10)
site 03D70   ; IN A,($10)
site 03D74   ; OUT ($18),A
site 040DF   ; OUT ($7F),A
site 040EE   ; OUT ($7F),A
site 04434   ; OUT ($7F),A
site 04438   ; OUT ($7F),A
site 04470   ; OTIR
site 07047   ; IN A,($10)
site 07398   ; IN A,($DC)
site 07421   ; IN A,($10)
site 0742E   ; IN A,($DC)
site 07440   ; IN A,($10)
site 07444   ; IN A,($DD)
site 0744D   ; IN A,($DC)
mapst 03D5E   ; LD ($FFFF),A
mapst 073C4   ; LD ($FFFF),A

# Super Tetris (Korea) (Unl).cht, "Disable Level Speedup Timer": RAM $C4BB is the low byte of
# the frame counter that raises the level once a minute (3600 frames); held at 0, the counter
# never reaches the limit, so the level and the falling speed stay as they are
poke "No level speed-up"
ar 00C4-BB00
endpoke
