# Dynamite Duke (Europe, Brazil) (En), CRC32 07306947, 256K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output with a 600 s reference I/O log and the
# entry 2:8000, then decided by hand.
#
# Decisions:
# - $0000-$0002 (DI; IM 1) is the io vector, as mkspec.py drafts it (no RST vector holds $FF
#   bytes), and the game starts at $0003. No code path or recording uses RST $00 or HALT, or reaches $0028
#   (DI; IM 1; JP $0265).
# - The interrupt handler at $0038 reads the status port. A line interrupt jumps to the state's
#   line routine from the table at $007D (by $C200): the play routine $00E6 sets the playfield's
#   H scroll at line 30 below the status bar. A frame interrupt runs $012C: when the foreground
#   has set $C201 it runs the step's frame work (the sprite table and palette upload at $0D5B),
#   then the state's register writes from the table at $038C (H scroll 0 for the status bar,
#   the line counter).
# - $0D5B uploads the sprite table in the game's order in one frame and in reverse order in the
#   next (bit 0 of $C20E). The reverse copy ($0D81-$0DA4: OTDR, then OUTI and OUTD pairs) is
#   single traps on the Next, and it delays the frame handler's H scroll 0 past the runtime's
#   once-a-frame work: the status bar's lower rows then show the playfield's H scroll in every
#   other frame. The cave at $0D81 far-calls page 0 (spr), which writes the same bytes with two
#   jt_vwrite calls.
# - Code runs from slot 2 only in bank 2 (the play routines, $19F0 calls $8000 with bank 2 in
#   slot 2) and bank 11 (the sound driver, called through the bank call routine at $0900).
#   Banks 3-10 and 12-15 begin with the text "BANK n START"; no code path or recording runs
#   code in them.
# - The OUTD run $0EB5-$0FB3 (128 OUTD and a RET) and the routines $10D6 and $113A (mapper
#   stores at $10F6 and $1159) are named nowhere in the cart; their sites are patched all the same.
# - $32A6 writes a rectangle of name table cells (the title text among others; it has callers
#   in banks 1 and 2), one OUT a byte with interrupts off: 270 single traps for the title
#   text, about two thirds of a frame, so the picture showed the text half written. The cave at $32A6 far-calls
#   page 0 (rect), which writes the rectangle with one jt_vwrite call.
name Dynamite Duke
cart 07306947
hz 50		; No-Intro regions Europe, Brazil
# The line routines $00AB (demo) and $00E6 (play) write the playfield's H at line 30, and the
# Master System shows it from line 32. Through the runtime the write lands about 1.5 lines late:
# line 32 showed the status bar's H = 0 and line 33 changed partway along. The routine gives
# the scroll of every line in states 2 and 4 while register 10 is $1E: 0 for lines 0-31,
# -($C902) for lines 32-191. The line routines only write registers 8 and 0, and no code
# waits for a line event, so the game loses nothing without them.
rastercode dynamite-duke-raster.asm
vector 00 io
start 0003
site 0003D   ; IN A,($BF)
site 000A0   ; OUT ($BF),A
site 000A4   ; OUT ($BF),A
site 000B0   ; OUT ($BF),A
site 000B4   ; OUT ($BF),A
site 000BB   ; OUT ($BF),A
site 000BF   ; OUT ($BF),A
site 000D3   ; OUT ($BF),A
site 000D7   ; OUT ($BF),A
site 000DF   ; OUT ($BF),A
site 000E3   ; OUT ($BF),A
site 000EB   ; OUT ($BF),A
site 000EF   ; OUT ($BF),A
site 000F6   ; OUT ($BF),A
site 000FA   ; OUT ($BF),A
site 00102   ; OUT ($BF),A
site 00106   ; OUT ($BF),A
site 0010D   ; OUT ($BF),A
site 00111   ; OUT ($BF),A
site 00119   ; OUT ($BF),A
site 0011D   ; OUT ($BF),A
site 00124   ; OUT ($BF),A
site 00128   ; OUT ($BF),A
site 0015B   ; OUT ($BF),A
site 0015F   ; OUT ($BF),A
site 00174   ; IN A,($DD)
site 00184   ; OUT ($BF),A
site 00188   ; OUT ($BF),A
site 00198   ; OUT ($BF),A
site 0019C   ; OUT ($BF),A
site 001A1   ; OUT ($BF),A
site 001A5   ; OUT ($BF),A
site 001AD   ; OUT ($BF),A
site 001B1   ; OUT ($BF),A
site 001B5   ; OUT ($BF),A
site 001B9   ; OUT ($BF),A
site 001BD   ; OUT ($BF),A
site 001C1   ; OUT ($BF),A
site 001C9   ; OUT ($BF),A
site 001CD   ; OUT ($BF),A
site 001D1   ; OUT ($BF),A
site 001D5   ; OUT ($BF),A
site 001DD   ; OUT ($BF),A
site 001E1   ; OUT ($BF),A
site 001E5   ; OUT ($BF),A
site 001E9   ; OUT ($BF),A
site 001ED   ; OUT ($BF),A
site 001F1   ; OUT ($BF),A
site 001F6   ; OUT ($BF),A
site 001FA   ; OUT ($BF),A
site 00202   ; OUT ($BF),A
site 00206   ; OUT ($BF),A
site 0020A   ; OUT ($BF),A
site 0020E   ; OUT ($BF),A
site 00212   ; OUT ($BF),A
site 00216   ; OUT ($BF),A
site 0021B   ; OUT ($BF),A
site 0021F   ; OUT ($BF),A
site 00224   ; OUT ($BF),A
site 00228   ; OUT ($BF),A
site 0023A   ; OUT ($BF),A
site 0023E   ; OUT ($BF),A
site 00243   ; OUT ($BF),A
site 00247   ; OUT ($BF),A
site 00277   ; IN A,($BF)
site 0027B   ; OUT ($BF),A
site 0027F   ; OUT ($BF),A
site 002F8   ; OUT ($F2),A
site 002FD   ; OUT ($3E),A
site 00301   ; OUT ($3F),A
site 00345   ; IN A,($BF)
site 00347   ; IN A,($BF)
site 00353   ; IN A,($BF)
site 003A7   ; OUT ($3F),A
site 003A9   ; IN A,($DD)
site 003B3   ; OUT ($3F),A
site 003B5   ; IN A,($DD)
site 00945   ; OUT ($BF),A
site 00949   ; OUT ($BF),A
site 00967   ; OUT ($BF),A
site 0096B   ; OUT ($BF),A
site 00970   ; IN A,($DC)
site 0098F   ; IN A,($DD)
site 00CE9   ; IN A,($DC)
site 00D17   ; IN A,($BF)
site 00D22   ; OUT ($BF),A
site 00D25   ; OUT ($BF),A
site 00D2B   ; OUT ($BE),A
site 00D38   ; OUT ($BE),A
site 00D55   ; OUT ($BF),A
site 00D58   ; OUT ($BF),A
site 00D8E   ; OTDR (after the cave at $0D81, which jumps past it)
site 00D9D   ; OUTI (after the cave at $0D81, which jumps past it)
site 00D9F   ; OUTD (after the cave at $0D81, which jumps past it)
site 00DB4   ; OUTI
site 00DB6   ; OUTI
site 00DB8   ; OUTI
site 00DBA   ; OUTI
site 00DBC   ; OUTI
site 00DBE   ; OUTI
site 00DC0   ; OUTI
site 00DC2   ; OUTI
site 00DC4   ; OUTI
site 00DC6   ; OUTI
site 00DC8   ; OUTI
site 00DCA   ; OUTI
site 00DCC   ; OUTI
site 00DCE   ; OUTI
site 00DD0   ; OUTI
site 00DD2   ; OUTI
site 00DD4   ; OUTI
site 00DD6   ; OUTI
site 00DD8   ; OUTI
site 00DDA   ; OUTI
site 00DDC   ; OUTI
site 00DDE   ; OUTI
site 00DE0   ; OUTI
site 00DE2   ; OUTI
site 00DE4   ; OUTI
site 00DE6   ; OUTI
site 00DE8   ; OUTI
site 00DEA   ; OUTI
site 00DEC   ; OUTI
site 00DEE   ; OUTI
site 00DF0   ; OUTI
site 00DF2   ; OUTI
site 00DF4   ; OUTI
site 00DF6   ; OUTI
site 00DF8   ; OUTI
site 00DFA   ; OUTI
site 00DFC   ; OUTI
site 00DFE   ; OUTI
site 00E00   ; OUTI
site 00E02   ; OUTI
site 00E04   ; OUTI
site 00E06   ; OUTI
site 00E08   ; OUTI
site 00E0A   ; OUTI
site 00E0C   ; OUTI
site 00E0E   ; OUTI
site 00E10   ; OUTI
site 00E12   ; OUTI
site 00E14   ; OUTI
site 00E16   ; OUTI
site 00E18   ; OUTI
site 00E1A   ; OUTI
site 00E1C   ; OUTI
site 00E1E   ; OUTI
site 00E20   ; OUTI
site 00E22   ; OUTI
site 00E24   ; OUTI
site 00E26   ; OUTI
site 00E28   ; OUTI
site 00E2A   ; OUTI
site 00E2C   ; OUTI
site 00E2E   ; OUTI
site 00E30   ; OUTI
site 00E32   ; OUTI
site 00E34   ; OUTI
site 00E36   ; OUTI
site 00E38   ; OUTI
site 00E3A   ; OUTI
site 00E3C   ; OUTI
site 00E3E   ; OUTI
site 00E40   ; OUTI
site 00E42   ; OUTI
site 00E44   ; OUTI
site 00E46   ; OUTI
site 00E48   ; OUTI
site 00E4A   ; OUTI
site 00E4C   ; OUTI
site 00E4E   ; OUTI
site 00E50   ; OUTI
site 00E52   ; OUTI
site 00E54   ; OUTI
site 00E56   ; OUTI
site 00E58   ; OUTI
site 00E5A   ; OUTI
site 00E5C   ; OUTI
site 00E5E   ; OUTI
site 00E60   ; OUTI
site 00E62   ; OUTI
site 00E64   ; OUTI
site 00E66   ; OUTI
site 00E68   ; OUTI
site 00E6A   ; OUTI
site 00E6C   ; OUTI
site 00E6E   ; OUTI
site 00E70   ; OUTI
site 00E72   ; OUTI
site 00E74   ; OUTI
site 00E76   ; OUTI
site 00E78   ; OUTI
site 00E7A   ; OUTI
site 00E7C   ; OUTI
site 00E7E   ; OUTI
site 00E80   ; OUTI
site 00E82   ; OUTI
site 00E84   ; OUTI
site 00E86   ; OUTI
site 00E88   ; OUTI
site 00E8A   ; OUTI
site 00E8C   ; OUTI
site 00E8E   ; OUTI
site 00E90   ; OUTI
site 00E92   ; OUTI
site 00E94   ; OUTI
site 00E96   ; OUTI
site 00E98   ; OUTI
site 00E9A   ; OUTI
site 00E9C   ; OUTI
site 00E9E   ; OUTI
site 00EA0   ; OUTI
site 00EA2   ; OUTI
site 00EA4   ; OUTI
site 00EA6   ; OUTI
site 00EA8   ; OUTI
site 00EAA   ; OUTI
site 00EAC   ; OUTI
site 00EAE   ; OUTI
site 00EB0   ; OUTI
site 00EB2   ; OUTI
site 00FB6   ; OUTI
site 00FBB   ; OUTI
site 00FC0   ; OUTI
site 00FC5   ; OUTI
site 00FCA   ; OUTI
site 00FCF   ; OUTI
site 00FD4   ; OUTI
site 00FD9   ; OUTI
site 00FDE   ; OUTI
site 00FE3   ; OUTI
site 00FE8   ; OUTI
site 00FED   ; OUTI
site 00FF2   ; OUTI
site 00FF7   ; OUTI
site 00FFC   ; OUTI
site 01001   ; OUTI
site 01006   ; OUTI
site 0100B   ; OUTI
site 01010   ; OUTI
site 01015   ; OUTI
site 0101A   ; OUTI
site 0101F   ; OUTI
site 01024   ; OUTI
site 01029   ; OUTI
site 0102E   ; OUTI
site 01033   ; OUTI
site 01038   ; OUTI
site 0103D   ; OUTI
site 01042   ; OUTI
site 01047   ; OUTI
site 0104C   ; OUTI
site 01051   ; OUTI
site 01060   ; OUT ($BE),A
site 01063   ; OUT ($BE),A
site 0107E   ; OUT ($BE),A
site 01081   ; OUT ($BE),A
site 014E0   ; OUT ($BF),A
site 014E3   ; OUT ($BF),A
site 014E6   ; OUT ($BE),A
site 014F1   ; OUT ($BE),A
site 02494   ; OUT ($BF),A
site 02497   ; OUT ($BF),A
site 02FA8   ; OUT ($BF),A
site 02FAB   ; OUT ($BF),A
site 02FB0   ; OUT ($BE),A
site 02FB8   ; OUT ($BE),A
site 02FD9   ; OUT ($BF),A
site 02FDC   ; OUT ($BF),A
site 02FE1   ; OUT ($BE),A
site 02FE9   ; OUT ($BE),A
site 02FF2   ; OUT ($BE),A
site 02FFA   ; OUT ($BE),A
site 03003   ; OUT ($BE),A
site 0300B   ; OUT ($BE),A
site 030A2   ; OUT ($BF),A
site 030A5   ; OUT ($BF),A
site 030A8   ; OUT ($BE),A
site 030B0   ; OUT ($BE),A
site 030B8   ; OUT ($BE),A
site 030C0   ; OUT ($BE),A
site 030C8   ; OUT ($BE),A
site 030D0   ; OUT ($BE),A
site 030D8   ; OUT ($BE),A
site 030E0   ; OUT ($BE),A
site 030E8   ; OUT ($BE),A
site 030F0   ; OUT ($BE),A
site 030FE   ; OUT ($BF),A
site 03101   ; OUT ($BF),A
site 03104   ; OUT ($BE),A
site 0310C   ; OUT ($BE),A
site 03114   ; OUT ($BE),A
site 0311C   ; OUT ($BE),A
site 03124   ; OUT ($BE),A
site 0312C   ; OUT ($BE),A
site 03134   ; OUT ($BE),A
site 0313C   ; OUT ($BE),A
site 03144   ; OUT ($BE),A
site 0314C   ; OUT ($BE),A
site 03154   ; OUT ($BE),A
site 0315C   ; OUT ($BE),A
site 03164   ; OUT ($BE),A
site 0316C   ; OUT ($BE),A
site 032B6   ; OUT ($BE),A
site 032C1   ; OUT ($BE),A
site 033F3   ; OUT ($BE),A
site 033FC   ; OUT ($BE),A
site 0341A   ; OUT ($BE),A
site 03423   ; OUT ($BE),A
site 034FA   ; OUT ($BE),A
site 03502   ; OUT ($BE),A
site 0354B   ; IN A,($BF)
site 0354E   ; OUT ($BF),A
site 03552   ; OUT ($BF),A
site 03556   ; OUT ($3F),A
site 03596   ; OUT ($BE),A
site 0359A   ; OUT ($BE),A
site 042FD   ; OUTI
site 04302   ; OUTI
site 04307   ; OUTI
site 0430C   ; OUTI
site 04311   ; OUTI
site 04316   ; OUTI
site 0431B   ; OUTI
site 04320   ; OUTI
site 04325   ; OUTI
site 0432A   ; OUTI
site 0432F   ; OUTI
site 04334   ; OUTI
site 04339   ; OUTI
site 0433E   ; OUTI
site 04343   ; OUTI
site 04348   ; OUTI
site 0434D   ; OUTI
site 04352   ; OUTI
site 04357   ; OUTI
site 0435C   ; OUTI
site 04361   ; OUTI
site 04366   ; OUTI
site 0436B   ; OUTI
site 04370   ; OUTI
site 04375   ; OUTI
site 0437A   ; OUTI
site 0437F   ; OUTI
site 04384   ; OUTI
site 04389   ; OUTI
site 0438E   ; OUTI
site 04393   ; OUTI
site 04398   ; OUTI
site 04B9E   ; OUT ($BF),A
site 04BA1   ; OUT ($BF),A
site 04BA3   ; OUT ($BE),A
site 04BAB   ; OUT ($BE),A
site 04BB3   ; OUT ($BE),A
site 04BBB   ; OUT ($BE),A
site 04BC3   ; OUT ($BE),A
site 04BCB   ; OUT ($BE),A
site 04BD3   ; OUT ($BE),A
site 04BDB   ; OUT ($BE),A
site 04BE3   ; OUT ($BE),A
site 04BEB   ; OUT ($BE),A
site 04BF3   ; OUT ($BE),A
site 04BFB   ; OUT ($BE),A
site 04C03   ; OUT ($BE),A
site 04C0B   ; OUT ($BE),A
site 04DD0   ; OUT ($BF),A
site 04DD4   ; OUT ($BF),A
site 2C19E   ; OUT ($7F),A
site 2C26A   ; OUT ($7F),A
site 2C401   ; OTIR
site 2C517   ; OUT ($7F),A
site 2C521   ; OUT ($7F),A
site 2C53E   ; OUT ($7F),A
site 2C642   ; OUT ($7F),A
site 2C6CE   ; OUT ($7F),A
site 2C77A   ; OUT ($7F),A
site 2C78A   ; OUT ($7F),A
site 2C7E7   ; OUT ($7F),A
site 2C804   ; OUT ($7F),A
mapldk 00281   # LD HL,$FFFC; LD (HL),$00
maphl 00287   # LD (HL),$00, HL = $FFFD
maphl 0028A   # LD (HL),$01, HL = $FFFE
maphl 0028D   # LD (HL),$02, HL = $FFFF
mapst 00905   ; LD ($FFFF),A
mapst 0090E   ; LD ($FFFF),A
mapst 01517   ; LD ($FFFF),A
mapst 01567   ; LD ($FFFF),A
mapst 0180A   ; LD ($FFFF),A
mapst 0181A   ; LD ($FFFF),A
mapst 01845   ; LD ($FFFF),A
mapst 01855   ; LD ($FFFF),A
mapst 01866   ; LD ($FFFF),A
mapst 0186C   ; LD ($FFFF),A
mapst 0187D   ; LD ($FFFF),A
mapst 01ADC   ; LD ($FFFF),A
mapst 01AEF   ; LD ($FFFF),A
mapst 01B0A   ; LD ($FFFF),A
mapst 01B1A   ; LD ($FFFF),A
mapst 01B44   ; LD ($FFFF),A
mapst 01B4A   ; LD ($FFFF),A
mapst 01B5D   ; LD ($FFFF),A
mapst 01B78   ; LD ($FFFF),A
mapst 01B88   ; LD ($FFFF),A
mapst 01BB2   ; LD ($FFFF),A
mapst 01BB8   ; LD ($FFFF),A
mapst 01BCB   ; LD ($FFFF),A
mapst 01BE6   ; LD ($FFFF),A
mapst 01BF6   ; LD ($FFFF),A
mapst 01C20   ; LD ($FFFF),A
mapst 01C26   ; LD ($FFFF),A
mapst 01C39   ; LD ($FFFF),A
mapst 01C54   ; LD ($FFFF),A
mapst 01C64   ; LD ($FFFF),A
mapst 01C8E   ; LD ($FFFF),A
mapst 01C94   ; LD ($FFFF),A
mapst 01CA7   ; LD ($FFFF),A
mapst 01CC2   ; LD ($FFFF),A
mapst 01CD2   ; LD ($FFFF),A
mapst 01CFC   ; LD ($FFFF),A
mapst 01D02   ; LD ($FFFF),A
mapst 01D15   ; LD ($FFFF),A
mapst 01D30   ; LD ($FFFF),A
mapst 01D40   ; LD ($FFFF),A
mapst 01D6A   ; LD ($FFFF),A
mapst 01D70   ; LD ($FFFF),A
mapst 01D83   ; LD ($FFFF),A
mapst 01D9E   ; LD ($FFFF),A
mapst 01DAE   ; LD ($FFFF),A
mapst 01DD8   ; LD ($FFFF),A
mapst 01DDE   ; LD ($FFFF),A
mapst 01DF1   ; LD ($FFFF),A
mapst 01E0C   ; LD ($FFFF),A
mapst 01E2A   ; LD ($FFFF),A
mapst 01E47   ; LD ($FFFF),A
mapst 01E4D   ; LD ($FFFF),A
mapst 0214A   ; LD ($FFFF),A
mapst 0215A   ; LD ($FFFF),A
mapst 02175   ; LD ($FFFF),A
mapst 02185   ; LD ($FFFF),A
mapst 021AE   ; LD ($FFFF),A
mapst 021B4   ; LD ($FFFF),A
mapst 021C4   ; LD ($FFFF),A
mapst 021DF   ; LD ($FFFF),A
mapst 021EF   ; LD ($FFFF),A
mapst 021FF   ; LD ($FFFF),A
mapst 0221D   ; LD ($FFFF),A
mapst 02223   ; LD ($FFFF),A
mapst 02233   ; LD ($FFFF),A
mapst 0224E   ; LD ($FFFF),A
mapst 0225E   ; LD ($FFFF),A
mapst 02287   ; LD ($FFFF),A
mapst 0228D   ; LD ($FFFF),A
mapst 0229D   ; LD ($FFFF),A
mapst 022B8   ; LD ($FFFF),A
mapst 022C8   ; LD ($FFFF),A
mapst 022D8   ; LD ($FFFF),A
mapst 02301   ; LD ($FFFF),A
mapst 0248F   ; LD ($FFFF),A
mapst 024A3   ; LD ($FFFF),A
mapst 02626   ; LD ($FFFF),A
mapst 0264B   ; LD ($FFFF),A
mapst 03A3E   ; LD ($FFFF),A
mapst 03A4E   ; LD ($FFFF),A
mapst 03A58   ; LD ($FFFF),A
mapst 03A68   ; LD ($FFFF),A
mapst 03A87   ; LD ($FFFF),A
mapst 03A9C   ; LD ($FFFF),A
mapst 03ABE   ; LD ($FFFF),A
mapst 03AD3   ; LD ($FFFF),A
mapst 041D7   ; LD ($FFFF),A
mapst 041EE   ; LD ($FFFF),A
mapst 046D3   ; LD ($FFFF),A
mapst 04706   ; LD ($FFFF),A
mapst 047CE   ; LD ($FFFF),A
mapst 047DF   ; LD ($FFFF),A
mapst 047E5   ; LD ($FFFF),A
mapst 047F6   ; LD ($FFFF),A
mapst 04876   ; LD ($FFFF),A
mapst 04889   ; LD ($FFFF),A
mapst 048DA   ; LD ($FFFF),A
mapst 04912   ; LD ($FFFF),A
mapst 04930   ; LD ($FFFF),A
mapst 0497E   ; LD ($FFFF),A
mapst 049A9   ; LD ($FFFF),A
mapst 04E00   ; LD ($FFFF),A
mapst 04E10   ; LD ($FFFF),A
mapst 04E20   ; LD ($FFFF),A
mapst 04E33   ; LD ($FFFF),A
mapst 04F62   ; LD ($FFFF),A
mapst 04F7A   ; LD ($FFFF),A
mapst 04F80   ; LD ($FFFF),A
mapst 04FB5   ; LD ($FFFF),A
mapst 04FBB   ; LD ($FFFF),A
mapst 04FDF   ; LD ($FFFF),A
mapst 04FF1   ; LD ($FFFF),A
mapst 05010   ; LD ($FFFF),A
mapst 05021   ; LD ($FFFF),A
mapst 05079   ; LD ($FFFF),A
mapst 0533E   ; LD ($FFFF),A
mapst 05359   ; LD ($FFFF),A
mapst 053F5   ; LD ($FFFF),A
mapst 05406   ; LD ($FFFF),A
mapst 0541E   ; LD ($FFFF),A
mapst 054B6   ; LD ($FFFF),A
mapst 054C6   ; LD ($FFFF),A
mapst 054D7   ; LD ($FFFF),A
mapst 0592E   ; LD ($FFFF),A
mapst 0595B   ; LD ($FFFF),A
mapst 05982   ; LD ($FFFF),A
mapst 0599E   ; LD ($FFFF),A
mapst 05A05   ; LD ($FFFF),A
mapst 08002   ; LD ($FFFF),A
mapst 010F6   ; LD ($FFFF),A
mapst 01159   # LD ($FFFF),A; after LD A,(HL); 32 bytes of valid code before it
site 00EB5   ; OUTD
site 00EB7   ; OUTD
site 00EB9   ; OUTD
site 00EBB   ; OUTD
site 00EBD   ; OUTD
site 00EBF   ; OUTD
site 00EC1   ; OUTD
site 00EC3   ; OUTD
site 00EC5   ; OUTD
site 00EC7   ; OUTD
site 00EC9   ; OUTD
site 00ECB   ; OUTD
site 00ECD   ; OUTD
site 00ECF   ; OUTD
site 00ED1   ; OUTD
site 00ED3   ; OUTD
site 00ED5   ; OUTD
site 00ED7   ; OUTD
site 00ED9   ; OUTD
site 00EDB   ; OUTD
site 00EDD   ; OUTD
site 00EDF   ; OUTD
site 00EE1   ; OUTD
site 00EE3   ; OUTD
site 00EE5   ; OUTD
site 00EE7   ; OUTD
site 00EE9   ; OUTD
site 00EEB   ; OUTD
site 00EED   ; OUTD
site 00EEF   ; OUTD
site 00EF1   ; OUTD
site 00EF3   ; OUTD
site 00EF5   ; OUTD
site 00EF7   ; OUTD
site 00EF9   ; OUTD
site 00EFB   ; OUTD
site 00EFD   ; OUTD
site 00EFF   ; OUTD
site 00F01   ; OUTD
site 00F03   ; OUTD
site 00F05   ; OUTD
site 00F07   ; OUTD
site 00F09   ; OUTD
site 00F0B   ; OUTD
site 00F0D   ; OUTD
site 00F0F   ; OUTD
site 00F11   ; OUTD
site 00F13   ; OUTD
site 00F15   ; OUTD
site 00F17   ; OUTD
site 00F19   ; OUTD
site 00F1B   ; OUTD
site 00F1D   ; OUTD
site 00F1F   ; OUTD
site 00F21   ; OUTD
site 00F23   ; OUTD
site 00F25   ; OUTD
site 00F27   ; OUTD
site 00F29   ; OUTD
site 00F2B   ; OUTD
site 00F2D   ; OUTD
site 00F2F   ; OUTD
site 00F31   ; OUTD
site 00F33   ; OUTD
site 00F35   ; OUTD
site 00F37   ; OUTD
site 00F39   ; OUTD
site 00F3B   ; OUTD
site 00F3D   ; OUTD
site 00F3F   ; OUTD
site 00F41   ; OUTD
site 00F43   ; OUTD
site 00F45   ; OUTD
site 00F47   ; OUTD
site 00F49   ; OUTD
site 00F4B   ; OUTD
site 00F4D   ; OUTD
site 00F4F   ; OUTD
site 00F51   ; OUTD
site 00F53   ; OUTD
site 00F55   ; OUTD
site 00F57   ; OUTD
site 00F59   ; OUTD
site 00F5B   ; OUTD
site 00F5D   ; OUTD
site 00F5F   ; OUTD
site 00F61   ; OUTD
site 00F63   ; OUTD
site 00F65   ; OUTD
site 00F67   ; OUTD
site 00F69   ; OUTD
site 00F6B   ; OUTD
site 00F6D   ; OUTD
site 00F6F   ; OUTD
site 00F71   ; OUTD
site 00F73   ; OUTD
site 00F75   ; OUTD
site 00F77   ; OUTD
site 00F79   ; OUTD
site 00F7B   ; OUTD
site 00F7D   ; OUTD
site 00F7F   ; OUTD
site 00F81   ; OUTD
site 00F83   ; OUTD
site 00F85   ; OUTD
site 00F87   ; OUTD
site 00F89   ; OUTD
site 00F8B   ; OUTD
site 00F8D   ; OUTD
site 00F8F   ; OUTD
site 00F91   ; OUTD
site 00F93   ; OUTD
site 00F95   ; OUTD
site 00F97   ; OUTD
site 00F99   ; OUTD
site 00F9B   ; OUTD
site 00F9D   ; OUTD
site 00F9F   ; OUTD
site 00FA1   ; OUTD
site 00FA3   ; OUTD
site 00FA5   ; OUTD
site 00FA7   ; OUTD
site 00FA9   ; OUTD
site 00FAB   ; OUTD
site 00FAD   ; OUTD
site 00FAF   ; OUTD
site 00FB1   ; OUTD
site 00FB3   ; OUTD
site 2C771   ; OUT ($7F),A
asm 00D81 9    ; $0D81: LD HL,$7F00 : CALL $0D54 : LD HL,$C33F, the reversed sprite table copy $0D81-$0DA4
    rst $00
    db far_io, pg_spr, ent_spr
    jp $0DA5
endasm
asm 032A6 7    ; $32A6: PUSH BC : PUSH DE : PUSH HL : DI : CALL $0D54, the rectangle writer $32A6-$32D2
    rst $00
    db far_io, pg_rect, ent_rect
    ret
endasm
page 0 spr rect
; spr: as the game's $0D81-$0DA4, the sprite table copy in reverse order (the frames with
; bit 0 of $C20E clear): the 64 Y bytes $C33F down to $C300 to VRAM $3F00, then the X and
; pattern pairs ($C3BE,$C3BF) down to ($C340,$C341) to VRAM $3F80. The page builds both
; in its own buffers and writes each with one jt_vwrite call. Returns as the game's loop
; leaves the registers: HL = $C33E, B = 0, C = $BE, A = $7F, Z set; DE kept.
spr:    ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        pop bc
        ld a,c
        ld (sfl),a              ; bit 2 (P/V) = the interrupt state at the site
        push de
        push ix
        push iy
        ld hl,$C33F
        ld de,ybuf
        ld b,64
.y:     ld a,(hl)
        ld (de),a
        dec hl
        inc de
        djnz .y
        ld hl,$C3BE
        ld de,xbuf
        ld b,64
.x:     ld a,(hl)
        ld (de),a
        inc hl
        inc de
        ld a,(hl)
        ld (de),a
        inc de
        dec hl
        dec hl
        dec hl
        djnz .x
        ld ix,64
        ld iy,64
        ld hl,ybuf
        ld de,$3F00
        ld bc,$4001             ; one run of 64 bytes
        ld a,1                  ; the source as mapped now: this page
        call jt_vwrite
        ld hl,xbuf
        ld de,$3F80
        ld bc,$8001             ; one run of 128 bytes
        ld a,1
        call jt_vwrite
        pop iy
        pop ix
        pop de
        ld sp,(gsp)
        ld hl,$C33E
        ld bc,$00BE
        ld a,(sfl)
        and 4
        ld a,$7F
        jr z,.di
        cp a
        ei
        ret
.di:    cp a
        ret
; rect: as the game's $32A6-$32D2, the name table rectangle writer: C rows of B cells (2 bytes
; each) from the source DE, row after row, to the VRAM address in HL (bits 14 and 15 are the
; VDP command), the next row $40 further on. One jt_vwrite call for the whole rectangle; rows
; of more than 128 cells take two calls each. The game's routine turns interrupts off and on
; again at its end; so does the entry. Returns as the game's routine leaves the registers: BC,
; DE, HL and IX kept, A = the last byte written, Z set.
rect:   di
        ld (gsp),sp
        ld sp,stk
        push ix
        push iy
        push hl
        push de
        push bc
        ld a,h
        and $3F
        ld h,a
        ex de,hl                ; HL = source, DE = VRAM address
        ld iy,$40
        ld a,b
        dec a
        cp 128
        jr nc,.long             ; B = 0 (256 cells) or more than 128 cells
        ld a,b
        add a,a
        ld b,a                  ; bytes a row (256 is 0)
        ld ixl,a
        ld ixh,0
        or a
        jr nz,.one
        inc ixh                 ; 128 cells: a source step of 256
.one:   xor a                   ; the source as the game sees it
        call jt_vwrite
        jr .last
.long:  ld a,b                  ; cells a row over 128 (0 = 256): per row, 256 bytes then the rest
        ld (rcells),a
.row:   push bc
        push de
        ld bc,$0001
        ld ix,$40
        xor a
        call jt_vwrite          ; the first 128 cells
        inc h
        inc d
        ld a,(rcells)
        sub 128
        add a,a
        ld b,a                  ; the bytes left (0 = 256)
        xor a
        call jt_vwrite
        ld a,b
        or a
        jr nz,.rl
        inc h
        jr .rn
.rl:    add a,l
        ld l,a
        jr nc,.rn
        inc h
.rn:    pop de
        ex de,hl
        ld bc,$40
        add hl,bc
        ex de,hl
        pop bc
        dec c
        jr nz,.row
.last:  pop bc                  ; A = the last byte: source + C rows of 2B bytes, less 1
        pop de
        push de
        push bc
        ld h,0
        ld l,b
        add hl,hl               ; 2B (B = 0: 512)
        ld a,b
        or a
        jr nz,.n0
        ld hl,512
.n0:    ld b,0                  ; HL = 2B x C, with C = 0 as 256
        ld a,c
        ex de,hl                ; DE = 2B, HL = source
        or a
        jr z,.c256
.mul:   add hl,de
        dec a
        jr nz,.mul
        jr .m1
.c256:  ld b,0
.m2:    add hl,de
        djnz .m2
.m1:    dec hl
        call jt_peek
        ld (ra),a
        pop bc
        pop de
        pop hl
        pop iy
        pop ix
        ld sp,(gsp)
        ld a,(ra)
        cp a
        ei
        ret
rcells: db 0
ra:     db 0
sfl:    db 0
gsp:    dw 0
ybuf:   ds 64
xbuf:   ds 128
        ds 128
stk:
endpage

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Dynamite Duke (Europe, Brazil).cht, "Infinite Lives": RAM $C981 is the LEFT counter on the
# screen, held at 1
poke "Infinite lives"
ar 00C9-8101
endpoke

# Dynamite Duke (Europe, Brazil).cht, "Infinite Credits (Continues)": RAM $C993 is the number
# of continues, held at 9
poke "Infinite continues"
ar 00C9-9309
endpoke

# Dynamite Duke (Europe, Brazil).cht, "Duke Is Always Invincible": RAM $C414 is the hit
# protection timer, held at $32; the life bar stays full
poke "Invincibility"
ar 00C4-1432
endpoke

# Dynamite Duke (Europe) (Action Replay).cht, "Infinite Ammo - Hundred's Digit", "Ten's Digit"
# and "One's Digit": RAM $C984 to $C986 are the three digits of the GUN count, held at 999
poke "Infinite ammo"
ar 00C9-8409
ar 00C9-8509
ar 00C9-8609
endpoke

# Dynamite Duke (Europe, Brazil).cht, "Infinite D-Punches": RAM $C982 is the D-punch count
# (the D symbols on the screen), held at 5
poke "Infinite D-punches"
ar 00C9-8205
endpoke

# Dynamite Duke (Europe, Brazil).cht, "Normal Gun Acts Like Rapid Fire Shot": RAM $C41C is the
# gun's fire delay, held at $FF; the gun fires on every frame and uses ammo faster
poke "Rapid fire"
ar 00C4-1CFF
endpoke
