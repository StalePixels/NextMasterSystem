# Tecmo World Cup '93 (Europe), CRC32 5A1C3DDE, 256K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output with reference I/O logs (600 s of random
# input, 180 s with no input) and the scan entries below, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the vector. The game starts at
#   $0003. No code path in the cart uses RST $00. The reset button path ($00DB) sets IM 1
#   again at $00F3; that becomes IM 2.
# - Scan entries: the main loop's state table at $015A (RST $18 at $0156): $4038, $56B8,
#   $53AC, $713E, $7685, $08C9, $5B6C, $70D3, $62BF, $64AF, $687B, $6A88, $16FE, and $013C;
#   the interrupt handler's table at $01A8 (RST $10 at $0193): $0226, $01FB, $0231, $01B0;
#   the player state table at $1B8E: $1C0D-$1BAC; the ball state table at $ADC5 in bank 2:
#   $AE59-$ADDF; the table at $2B06: $2B16-$2C54; the bank 10 routines $A02D, $A208, $A342,
#   $A409 and $A595, called after a constant bank switch; and the code after each call of a
#   routine that ends in a jump into the RAM chains ($0217, $02E9, $01EF, $021A, $02EC,
#   $01CC, $0259, $0D49, $14E2, $1504, $1722).
# - At power-on $0739 builds two VRAM copy chains in RAM: 256 OUTI and a RET at $D9BE, and
#   64 copies of the 9 bytes at $0774 (OUTI, OUTI, OUTI, OUT ($BE),A, INC HL) and a RET at
#   $DBBF. The game enters the first chain at $D9BE (256 bytes), $DABE (128), $DB3E (64)
#   and $DB7E (32), and the second only at $DBBF: 64 rows of a tile, three planes from the
#   source and the fourth from A. Each call or jump into a chain becomes a call or jump to
#   a cave at $7F00 in bank 1 (padding before the header), which far-calls page 0: chain
#   writes B bytes with one jt_vwrite call, or with an OTIR through the runtime when the
#   VDP code is 3 (the palette, from $0310 and $A2B7 in bank 10); tile3 writes the 256
#   bytes with two jt_vwrite calls. The chains stay in RAM as a fallback for an entry
#   that no scan or log found: the builder writes RST $00 and the OUTI code ($C7 $A3)
#   instead of ED A3, and the sites at $0774-$077A, which the builder copies, keep their
#   plain inline codes.
# - The frame handler states $01B0, $01FB and $0231 turn the display off at their start and
#   on at their end. Their display-off writes are skipped (blocks below): on the Next the
#   display-on write came inside the picture.
# - Unused code (no call, jump, address load or table word names it): the palette
#   routine at $0486 with its VRAM write at $048A-$0492.
# - Banks 9 and 14 hold data only: no scan entry or recording reaches code there.
name Tecmo World Cup '93
cart 5A1C3DDE
hz 50		; No-Intro region Europe
vector 00 io
start 0003
asm 000F3 2   ; IM 1 -> IM 2
    im 2
endasm
site 0003A   ; IN A,($BF)
site 00070   ; IN A,($BF)
site 00074   ; OUT ($BF),A
site 00078   ; OUT ($BF),A
site 000E8   ; OUT ($BF),A
site 000EC   ; OUT ($BF),A
site 000FF   ; OUT ($F2),A
site 00107   ; OUT ($3E),A
site 0010B   ; OUT ($3F),A
site 00112   ; IN A,($BF)
site 00114   ; IN A,($BF)
site 00120   ; IN A,($BF)
site 00142   ; OUT ($BF),A
site 00146   ; OUT ($BF),A
site 00176   ; IN A,($DD)
site 001D1   ; OUT ($BF),A
site 001D5   ; OUT ($BF),A
site 001DA   ; OUT ($BF),A
site 001DE   ; OUT ($BF),A
site 001F4   ; OUT ($BF),A
site 001F8   ; OUT ($BF),A
site 0021F   ; OUT ($BF),A
site 00223   ; OUT ($BF),A
site 0023F   ; OUT ($BF),A
site 00243   ; OUT ($BF),A
site 0024D   ; OUT ($BF),A
site 00251   ; OUT ($BF),A
site 00277   ; OUT ($BF),A
site 0027B   ; OUT ($BF),A
site 00280   ; OUT ($BF),A
site 00284   ; OUT ($BF),A
site 0028B   ; OUT ($BF),A
site 0028F   ; OUT ($BF),A
site 002B0   ; IN A,($BF)
site 002BB   ; OUT ($BF),A
site 002BE   ; OUT ($BF),A
site 002CE   ; OUT ($BE),A
site 002EE   ; OUT ($BF),A
site 002F1   ; OUT ($BF),A
site 00314   ; OUT ($BF),A
site 00317   ; OUT ($BF),A
site 00325   ; OUT ($BF),A
site 00328   ; OUT ($BF),A
site 00340   ; IN A,($BF)
site 00351   ; OUT ($BF),A
site 00355   ; OUT ($BF),A
site 0037D   ; OUT ($BF),A
site 00381   ; OUT ($BF),A
site 0038B   ; OUT ($BF),A
site 0038F   ; OUT ($BF),A
site 00395   ; OUT ($BE),A
site 00399   ; OUT ($BE),A
site 003AE   ; OUT ($BF),A
site 003B2   ; OUT ($BF),A
site 003B7   ; OUT ($BE),A
site 003BC   ; OUT ($BE),A
site 003D1   ; OUT ($BF),A
site 003D4   ; OUT ($BF),A
site 003DA   ; OUT ($BE),A
site 003E1   ; OUT ($BE),A
site 003FA   ; OUT ($BF),A
site 003FD   ; OUT ($BF),A
site 00404   ; OUT ($BE),A
site 00409   ; OUT ($BE),A
site 0041D   ; OUT ($BF),A
site 00420   ; OUT ($BF),A
site 0044E   ; OUT ($BF),A
site 00454   ; OUT ($BF),A
site 00473   ; OUT ($BF),A
site 00479   ; OUT ($BF),A
site 004C2   ; IN A,($DC)
site 004DF   ; IN A,($DD)
site 005B9   ; OUT ($BE),A
site 005BF   ; OUT ($BE),A
site 005DB   ; IN A,($BE)
site 005E1   ; IN A,($BE)
site 00774   ; OUTI
site 00776   ; OUTI
site 00778   ; OUTI
site 0077A   ; OUT ($BE),A
site 009FA   ; OUT ($BF),A
site 009FE   ; OUT ($BF),A
site 00A03   ; OUT ($BF),A
site 00A07   ; OUT ($BF),A
site 00A77   ; OUT ($BF),A
site 00A7B   ; OUT ($BF),A
site 00A7E   ; OUT ($BF),A
site 00A82   ; OUT ($BF),A
site 00AA2   ; OUT ($BF),A
site 00AA6   ; OUT ($BF),A
site 00AA9   ; OUT ($BF),A
site 00AAD   ; OUT ($BF),A
site 00D94   ; OUT ($BF),A
site 00D98   ; OUT ($BF),A
site 00DA2   ; OUT ($BF),A
site 00DA6   ; OUT ($BF),A
site 0115C   ; OUT ($BF),A
site 01160   ; OUT ($BF),A
site 01163   ; OUT ($BF),A
site 01167   ; OUT ($BF),A
site 011A5   ; OUT ($BF),A
site 011A9   ; OUT ($BF),A
site 011AE   ; OUT ($BF),A
site 011B2   ; OUT ($BF),A
site 0129E   ; OUT ($BE),A
site 012A1   ; OUTI
site 012A3   ; OUTI
site 012A5   ; OUTI
site 01313   ; OUT ($BF),A
site 01317   ; OUT ($BF),A
site 0131C   ; OUT ($BF),A
site 01320   ; OUT ($BF),A
site 0153F   ; OUT ($BF),A
site 01543   ; OUT ($BF),A
site 0154D   ; OUT ($BF),A
site 01551   ; OUT ($BF),A
site 02F05   ; OUT ($BF),A
site 02F09   ; OUT ($BF),A
site 02F0C   ; OUT ($BE),A
site 03CDF   ; OUTI
site 03CF0   ; OUTI
site 03CF6   ; OUTI
site 03CFC   ; OUTI
site 03D02   ; OUTI
site 03D08   ; OUTI
site 03D0E   ; OUTI
site 03D14   ; OUTI
site 03D1A   ; OUTI
site 03D20   ; OUTI
site 03D26   ; OUTI
site 03D2C   ; OUTI
site 03D32   ; OUTI
site 03D38   ; OUTI
site 03D3E   ; OUTI
site 03D44   ; OUTI
site 03D4A   ; OUTI
site 03D50   ; OUTI
site 03D56   ; OUTI
site 03D5C   ; OUTI
site 03D62   ; OUTI
site 03D68   ; OUTI
site 03D6E   ; OUTI
site 03D74   ; OUTI
site 03D7A   ; OUTI
site 03D80   ; OUTI
site 03D86   ; OUTI
site 03D8C   ; OUTI
site 03D92   ; OUTI
site 03D98   ; OUTI
site 03D9E   ; OUTI
site 03DA4   ; OUTI
site 03DAA   ; OUTI
site 03E7D   ; OUTI
site 03E7F   ; OUTI
site 03E81   ; OUTI
site 03E83   ; OUTI
site 03EB9   ; OUT ($BE),A
site 03EC1   ; OUT ($BE),A
site 03F1B   ; OUT ($BE),A
site 03F23   ; OUT ($BE),A
site 03F53   ; OUT ($BF),A
site 03F56   ; OUT ($BF),A
site 03F5A   ; OUT ($BE),A
site 03F5F   ; IN A,($BE)
site 04055   ; OUT ($BF),A
site 04059   ; OUT ($BF),A
site 0413C   ; OUT ($BF),A
site 04140   ; OUT ($BF),A
site 04D3D   ; OUT ($BE),A
site 04D41   ; OUT ($BE),A
site 04D46   ; OUT ($BE),A
site 04D4A   ; OUT ($BE),A
site 04D4C   ; IN A,($BE)
site 04D4E   ; IN A,($BE)
site 04D53   ; OUT ($BE),A
site 04D57   ; OUT ($BE),A
site 04D5C   ; OUT ($BE),A
site 04D60   ; OUT ($BE),A
site 04D76   ; OUT ($BE),A
site 04D7A   ; OUT ($BE),A
site 051C5   ; OUT ($BF),A
site 051C8   ; OUT ($BF),A
site 051D2   ; OUT ($BE),A
site 051D7   ; IN A,($BE)
site 051DC   ; IN A,($BE)
site 051E1   ; IN A,($BE)
site 051F0   ; OUT ($BE),A
site 051F5   ; OUT (C),B
site 051FB   ; OUT (C),A
site 05200   ; OUT (C),B
site 05205   ; IN A,($BE)
site 0520A   ; IN A,($BE)
site 05237   ; OUTI
site 0523C   ; OUT (C),D
site 05241   ; OUTI
site 05246   ; OUT (C),D
site 0524B   ; OUTI
site 05250   ; OUT (C),D
site 05255   ; OUTI
site 0525A   ; OUT (C),D
site 0525F   ; OUTI
site 05264   ; OUT (C),D
site 05269   ; OUTI
site 0526E   ; OUT (C),D
site 05273   ; IN A,($BE)
site 05278   ; IN A,($BE)
site 0527D   ; IN A,($BE)
site 05282   ; IN A,($BE)
site 05287   ; IN A,($BE)
site 0528C   ; IN A,($BE)
site 05295   ; OUT ($BE),A
site 0529A   ; OUT (C),B
site 0529F   ; IN A,(C)
site 052A4   ; IN A,(C)
site 052A9   ; IN A,(C)
site 052AE   ; IN A,(C)
site 052B3   ; IN A,(C)
site 052B8   ; IN A,(C)
site 052BD   ; IN A,(C)
site 052C2   ; IN A,(C)
site 052C8   ; OUT ($BE),A
site 052CD   ; OUT (C),B
site 052D2   ; IN A,(C)
site 052D7   ; IN A,(C)
site 052DC   ; IN A,(C)
site 052E1   ; IN A,(C)
site 052E6   ; IN A,(C)
site 052EB   ; IN A,(C)
site 052F0   ; IN A,(C)
site 052F5   ; IN A,(C)
site 052FB   ; OUT ($BE),A
site 05300   ; OUT (C),B
site 0532A   ; OUT ($BE),A
site 05332   ; OUT ($BE),A
site 05339   ; OUT ($BE),A
site 05341   ; OUT ($BE),A
site 053B1   ; OUT ($BF),A
site 053B5   ; OUT ($BF),A
site 056BD   ; OUT ($BF),A
site 056C1   ; OUT ($BF),A
site 05B71   ; OUT ($BF),A
site 05B75   ; OUT ($BF),A
site 05B78   ; OUT ($BF),A
site 05B7C   ; OUT ($BF),A
site 062C4   ; OUT ($BF),A
site 062C8   ; OUT ($BF),A
site 063AD   ; OUT ($BE),A
site 063B0   ; OUT ($BE),A
site 063C7   ; OUT ($BE),A
site 063CA   ; OUT ($BE),A
site 063E1   ; OUT ($BE),A
site 063E4   ; OUT ($BE),A
site 063FB   ; OUT ($BE),A
site 063FE   ; OUT ($BE),A
site 06429   ; OUT ($BE),A
site 0642C   ; OUT ($BE),A
site 064B7   ; OUT ($BF),A
site 064BB   ; OUT ($BF),A
site 064BF   ; OUT ($BF),A
site 064C3   ; OUT ($BF),A
site 06880   ; OUT ($BF),A
site 06884   ; OUT ($BF),A
site 06E4B   ; OUT ($BE),A
site 06E4D   ; IN A,($BE)
site 06E52   ; OUT ($BE),A
site 06E54   ; IN A,($BE)
site 06E56   ; IN A,($BE)
site 06E58   ; IN A,($BE)
site 06E5C   ; OUT ($BE),A
site 06E74   ; OUT ($BE),A
site 06E76   ; IN A,($BE)
site 06E7B   ; OUT ($BE),A
site 06EBF   ; OUT ($BE),A
site 06EC1   ; IN A,($BE)
site 06EC6   ; OUT ($BE),A
site 06EC8   ; IN A,($BE)
site 06ECA   ; IN A,($BE)
site 06ECC   ; IN A,($BE)
site 06ED0   ; OUT ($BE),A
site 06EEE   ; OUT ($BE),A
site 06EF0   ; IN A,($BE)
site 06EF5   ; OUT ($BE),A
site 07029   ; OUT ($BE),A
site 0702B   ; IN A,($BE)
site 0714B   ; OUT ($BF),A
site 0714F   ; OUT ($BF),A
site 07539   ; OUT ($BE),A
site 0753E   ; OUT ($BE),A
site 07545   ; OUT ($BE),A
site 0754A   ; OUT ($BE),A
site 07560   ; OUT ($BE),A
site 07566   ; OUT ($BE),A
site 0756F   ; OUT ($BE),A
site 07585   ; OUT ($BE),A
site 0758B   ; OUT ($BE),A
site 07595   ; OUT ($BE),A
site 0768F   ; OUT ($BF),A
site 07693   ; OUT ($BF),A
site 1C210   ; OUT ($7F),A
site 1C486   ; OTIR
site 1C59E   ; OUT ($7F),A
site 1C5A8   ; OUT ($7F),A
site 1C5C5   ; OUT ($7F),A
site 1C6ED   ; OUT ($7F),A
site 1C7CB   ; OUT ($7F),A
site 1C7DB   ; OUT ($7F),A
site 1C880   ; OUT ($7F),A
site 1C889   ; OUT ($7F),A
site 1C899   ; OUT ($7F),A
site 1C915   ; OUT ($7F),A
site 2A2AF   ; OUT ($BF),A
site 2A2B3   ; OUT ($BF),A
site 36FD2   ; OUT (C),A
site 36FD4   ; OUT (C),D
site 36FD7   ; OUTI
site 36FD9   ; OUTI
site 36FDE   ; OUT (C),A
site 36FE0   ; OUT (C),D
site 36FE3   ; OUTI
site 36FE5   ; OUTI
site 36FEB   ; OUT (C),A
site 36FED   ; OUT (C),D
site 36FF0   ; OUTI
site 36FF2   ; OUTI
site 36FF7   ; OUT (C),A
site 36FF9   ; OUT (C),D
site 36FFC   ; OUTI
site 36FFE   ; OUTI
site 37003   ; OUT (C),A
site 37005   ; OUT (C),D
site 37008   ; OUTI
site 3700A   ; OUTI
site 3700F   ; OUT (C),A
site 37011   ; OUT (C),D
site 37014   ; OUTI
site 37016   ; OUTI
site 3701C   ; OUT (C),A
site 3701E   ; OUT (C),D
site 37021   ; OUTI
site 37023   ; OUTI
site 37028   ; OUT (C),A
site 3702A   ; OUT (C),D
site 3702D   ; OUTI
site 3702F   ; OUTI
site 37034   ; OUT (C),A
site 37036   ; OUT (C),D
site 37039   ; OUTI
site 3703B   ; OUTI
site 37040   ; OUT (C),A
site 37042   ; OUT (C),D
site 37045   ; OUTI
site 37047   ; OUTI
site 3704D   ; OUT (C),A
site 3704F   ; OUT (C),D
site 37052   ; OUTI
site 37054   ; OUTI
site 37059   ; OUT (C),A
site 3705B   ; OUT (C),D
site 3705E   ; OUTI
site 37060   ; OUTI
site 37065   ; OUT (C),A
site 37067   ; OUT (C),D
site 3706A   ; OUTI
site 3706C   ; OUTI
site 37071   ; OUT (C),A
site 37073   ; OUT (C),D
site 37076   ; OUTI
site 37078   ; OUTI
site 3707E   ; OUT (C),A
site 37080   ; OUT (C),D
site 37083   ; OUTI
site 37085   ; OUTI
site 3708A   ; OUT (C),A
site 3708C   ; OUT (C),D
site 3708F   ; OUTI
site 37091   ; OUTI
site 37096   ; OUT (C),A
site 37098   ; OUT (C),D
site 3709B   ; OUTI
site 3709D   ; OUTI
site 370A2   ; OUT (C),A
site 370A4   ; OUT (C),D
site 370A7   ; OUTI
site 370A9   ; OUTI
site 370AF   ; OUT (C),A
site 370B1   ; OUT (C),D
site 370B4   ; OUTI
site 370B6   ; OUTI
site 370BB   ; OUT (C),A
site 370BD   ; OUT (C),D
site 370C0   ; OUTI
site 370C2   ; OUTI
site 370C7   ; OUT (C),A
site 370C9   ; OUT (C),D
site 370CC   ; OUTI
site 370CE   ; OUTI
site 370D3   ; OUT (C),A
site 370D5   ; OUT (C),D
site 370D8   ; OUTI
site 370DA   ; OUTI
site 370E0   ; OUT (C),A
site 370E2   ; OUT (C),D
site 370E5   ; OUTI
site 370E7   ; OUTI
site 370EC   ; OUT (C),A
site 370EE   ; OUT (C),D
site 370F1   ; OUTI
site 370F3   ; OUTI
site 370F8   ; OUT (C),A
site 370FA   ; OUT (C),D
site 370FD   ; OUTI
site 370FF   ; OUTI
site 37104   ; OUT (C),A
site 37106   ; OUT (C),D
site 37109   ; OUTI
site 3710B   ; OUTI
mapldk 0007A   # LD HL,$FFFC; LD (HL),$00
maphl 00080   # LD (HL),$00, HL = $FFFD
maphl 00083   # LD (HL),$01, HL = $FFFE
maphl 00086   # LD (HL),$02, HL = $FFFF
mapst 000DD   ; LD ($FFFF),A
mapst 0014A   ; LD ($FFFF),A
mapst 001A4   ; LD ($FFFF),A
mapst 00262   ; LD ($FFFF),A
mapst 00447   ; LD ($FFFF),A
mapst 0046C   ; LD ($FFFF),A
mapst 004B3   ; LD ($FFFF),A
mapst 004BC   ; LD ($FFFF),A
mapst 006B2   ; LD ($FFFF),A
mapst 006CB   ; LD ($FFFF),A
mapst 0073F   ; LD ($FFFF),A
mapst 0074E   ; LD ($FFFF),A
mapst 00816   ; LD ($FFFF),A
mapst 0082B   ; LD ($FFFF),A
mapst 008DC   ; LD ($FFFF),A
mapst 008EA   ; LD ($FFFF),A
mapst 00989   ; LD ($FFFF),A
mapst 0099A   ; LD ($FFFF),A
mapst 009AC   ; LD ($FFFF),A
mapst 00A11   ; LD ($FFFF),A
mapst 00A22   ; LD ($FFFF),A
mapst 00A8D   ; LD ($FFFF),A
mapst 00A95   ; LD ($FFFF),A
mapst 00B7F   ; LD ($FFFF),A
mapst 00B9B   ; LD ($FFFF),A
mapst 00BA6   ; LD ($FFFF),A
mapst 00BB1   ; LD ($FFFF),A
mapst 00D4B   ; LD ($FFFF),A
mapst 00D7D   ; LD ($FFFF),A
mapst 00D8E   ; LD ($FFFF),A
mapst 01002   ; LD ($FFFF),A
mapst 01020   ; LD ($FFFF),A
mapst 0118F   ; LD ($FFFF),A
mapst 0119A   ; LD ($FFFF),A
mapst 011BC   ; LD ($FFFF),A
mapst 011D0   ; LD ($FFFF),A
mapst 01288   ; LD ($FFFF),A
mapst 012AF   ; LD ($FFFF),A
mapst 013A6   ; LD ($FFFF),A
mapst 013D6   ; LD ($FFFF),A
mapst 013FF   ; LD ($FFFF),A
mapst 01407   ; LD ($FFFF),A
mapst 0141E   ; LD ($FFFF),A
mapst 01426   ; LD ($FFFF),A
mapst 01469   ; LD ($FFFF),A
mapst 01477   ; LD ($FFFF),A
mapst 014E4   ; LD ($FFFF),A
mapst 01506   ; LD ($FFFF),A
mapst 0152B   ; LD ($FFFF),A
mapst 01539   ; LD ($FFFF),A
mapst 01724   ; LD ($FFFF),A
mapst 01750   ; LD ($FFFF),A
mapst 01803   ; LD ($FFFF),A
mapst 0187F   ; LD ($FFFF),A
mapst 02EFE   ; LD ($FFFF),A
mapst 02F15   ; LD ($FFFF),A
mapst 032F8   ; LD ($FFFF),A
mapst 03323   ; LD ($FFFF),A
mapst 0334C   ; LD ($FFFF),A
mapst 03372   ; LD ($FFFF),A
mapst 035BA   ; LD ($FFFF),A
mapst 035C2   ; LD ($FFFF),A
mapst 039B8   ; LD ($FFFF),A
mapst 039C0   ; LD ($FFFF),A
mapst 0410C   ; LD ($FFFF),A
mapst 04250   ; LD ($FFFF),A
mapst 04260   ; LD ($FFFF),A
mapst 04295   ; LD ($FFFF),A
mapst 04468   ; LD ($FFFF),A
mapst 044B3   ; LD ($FFFF),A
mapst 044CE   ; LD ($FFFF),A
mapst 044DE   ; LD ($FFFF),A
mapst 044EE   ; LD ($FFFF),A
mapst 04AD9   ; LD ($FFFF),A
mapst 04B10   ; LD ($FFFF),A
mapst 04C84   ; LD ($FFFF),A
mapst 04CCB   ; LD ($FFFF),A
mapst 051A2   ; LD ($FFFF),A
mapst 055DD   ; LD ($FFFF),A
mapst 055ED   ; LD ($FFFF),A
mapst 05982   ; LD ($FFFF),A
mapst 0598F   ; LD ($FFFF),A
mapst 0599F   ; LD ($FFFF),A
mapst 05C00   ; LD ($FFFF),A
mapst 05C65   ; LD ($FFFF),A
mapst 05C75   ; LD ($FFFF),A
mapst 05DCE   ; LD ($FFFF),A
mapst 05DDE   ; LD ($FFFF),A
mapst 05DFB   ; LD ($FFFF),A
mapst 05E29   ; LD ($FFFF),A
mapst 05E47   ; LD ($FFFF),A
mapst 062F3   ; LD ($FFFF),A
mapst 06303   ; LD ($FFFF),A
mapst 064EE   ; LD ($FFFF),A
mapst 064FE   ; LD ($FFFF),A
mapst 068AF   ; LD ($FFFF),A
mapst 068CC   ; LD ($FFFF),A
mapst 068F5   ; LD ($FFFF),A
mapst 0693F   ; LD ($FFFF),A
mapst 06C72   ; LD ($FFFF),A
mapst 06C82   ; LD ($FFFF),A
mapst 06CBF   ; LD ($FFFF),A
mapst 06CED   ; LD ($FFFF),A
mapst 06D22   ; LD ($FFFF),A
mapst 06D4A   ; LD ($FFFF),A
mapst 070FF   ; LD ($FFFF),A
mapst 072BE   ; LD ($FFFF),A
mapst 073ED   ; LD ($FFFF),A
mapst 0759A   ; LD ($FFFF),A
mapst 075A7   ; LD ($FFFF),A
mapst 07A17   ; LD ($FFFF),A
mapst 36F92   ; LD ($FFFF),A

# The frame handler states $01B0, $01FB and $0231 turn the display off (register 1 from
# ($C291) with bit 6 clear), write VRAM, and turn it on again at their end ($01F4, $021F,
# $028B). On the Master System both writes fall in the vertical blank. On the Next the
# display-on write came inside the picture, which showed the top of the picture black,
# and each display-on rebuilt the picture (about 50,000 cycles a frame in play). The
# display-off writes are skipped; the display-on writes stay.
asm 001B0 11         ; LD A,($C291); AND $BF; OUT ($BF),A; LD A,$81; OUT ($BF),A
    jr $+11
endasm
asm 001FB 11         ; LD A,($C291); AND $BF; OUT ($BF),A; LD A,$81; OUT ($BF),A
    jr $+11
endasm

# State $0231 writes the H and V scroll ($0272-$0284) after the sprite table copy, $043E and
# the map column at $AFCB. On the Next that write came 130 to 370 lines after the frame
# event in play, so while the camera panned the top 16 to 24 lines kept the previous
# frame's scroll. The bytes of its display-off write call a cave that writes registers 8
# and 9 from the same RAM before the VRAM work; $043E and $AFCB do not change ($C438) or
# ($C43A), and the writes at $0272 stay.
label scroll 07F25
label col 07F3A
asm 00231 11         ; LD A,($C291); AND $BF; OUT ($BF),A; LD A,$81; OUT ($BF),A
    call scroll
    jr $+8
endasm

# The VRAM copy chains in RAM. The builder at $0751 writes RST $00 and the OUTI code
# instead of OUTI (ED A3), so a jump into the chain that no cave below covers still writes
# through the runtime.
poke 00757 ED C7
plain 00774
plain 00776
plain 00778
plain 0077A
label v32 07F00
label v64 07F08
label v128 07F10
label v256 07F18
label t3 07F20
asm 07F00 7          ; B bytes from HL to the VDP data port, as the chain at $DB7E does
    ld b,32
    rst $00
    db far_io, pg_chain, ent_chain
    ret
endasm
asm 07F08 7          ; as the chain at $DB3E
    ld b,64
    rst $00
    db far_io, pg_chain, ent_chain
    ret
endasm
asm 07F10 7          ; as the chain at $DABE
    ld b,128
    rst $00
    db far_io, pg_chain, ent_chain
    ret
endasm
asm 07F18 7          ; as the chain at $D9BE
    ld b,0
    rst $00
    db far_io, pg_chain, ent_chain
    ret
endasm
asm 07F20 5          ; as the chain at $DBBF
    rst $00
    db far_io, pg_tile3, ent_tile3
    ret
endasm
asm 07F25 21         ; registers 8 and 9 as $0272-$0284 write them
    ld a,($C438)
    neg
    rst $00
    db $05               ; OUT ($BF),A
    ld a,$88
    rst $00
    db $05
    ld a,($C43A)
    rst $00
    db $05
    ld a,$89
    rst $00
    db $05
    ret
endasm

# The map column writer $AFCB in bank 13 writes 26 name table cells, rows 2-27 of the
# column A (an even value below $40), 2 bytes each from HL on, with a control write of each
# cell's address: 104 trapped I/O instructions. In play it runs in state $0231 each time the
# camera crosses a column, and the frame handler then ended inside the next picture; the
# runtime's once-a-frame work, which waits for the handler, set the new H scroll for the
# copper list only there, so the top lines of that picture kept the old scroll. Both calls
# ($026B, and $AFBC in the whole-screen draw $AF90) go to page code that writes the column
# with one jt_vwrite call.
asm 07F3A 5          ; as $AFCB
    rst $00
    db far_io, pg_column, ent_column
    ret
endasm
asm 0026B 3          ; CALL $AFCB
    call col
endasm
asm 36FBC 3          ; CALL $AFCB (bank 13)
    call col
endasm
asm 00248 3          ; CALL $DB3E
    call v64
endasm
asm 00253 3          ; CALL $DABE
    call v128
endasm
asm 002FF 3          ; CALL $DB3E
    call v64
endasm
asm 0030D 3          ; JP $DABE
    jp v128
endasm
asm 0031E 3          ; JP $DB7E
    jp v32
endasm
asm 0032E 3          ; CALL $DB7E
    call v32
endasm
asm 0045E 3          ; CALL $D9BE
    call v256
endasm
asm 00464 3          ; CALL $DBBF
    call t3
endasm
asm 00480 3          ; JP NZ,$D9BE
    jp nz,v256
endasm
asm 00483 3          ; JP $DBBF
    jp t3
endasm
asm 00D9D 3          ; CALL $DB3E
    call v64
endasm
asm 00DA8 3          ; CALL $DABE
    call v128
endasm
asm 01548 3          ; CALL $DB3E
    call v64
endasm
asm 01553 3          ; CALL $DABE
    call v128
endasm
asm 03E61 3          ; CALL $DB3E
    call v64
endasm
asm 2A2B7 3          ; CALL $DB7E (bank 10)
    call v32
endasm
page 0 chain tile3 column
; chain: B bytes (0 means 256) from HL to the VDP data port at the address the game set,
; as the OUTI chains in RAM do. VRAM with one jt_vwrite call; the palette (VDP code 3) with
; an OTIR through the runtime. Returns HL after the last byte, B = 0, C = $BE, and A and
; the flags as they were.
chain:	push af
	ld a,(vdp_code)
	cp 3
	jr z,.cram
	push ix
	push iy
	push de
	ld de,(vdp_addr)
	ld c,1
	ld ix,0
	ld iy,0
	xor a
	call jt_vwrite
	ld a,b			; HL += B, 0 means 256
	or a
	jr nz,.add
	inc h
	jr .done
.add:	add a,l
	ld l,a
	jr nc,.done
	inc h
.done:	pop de
	pop iy
	pop ix
	pop af
	ld bc,$00BE
	ret
.cram:	ld c,$BE
	rst $00
	db $B3			; OTIR
	pop af
	ret
; tile3: 64 rows of a tile from HL to the VRAM address the game set, as the chain at $DBBF
; does: from each 4 source bytes the first three, then A as the fourth plane. Returns HL
; + 256, C = $BE.
tile3:	push ix
	push iy
	push de
	ld (.p3),a
	ld de,(vdp_addr)
	push de
	push hl
	ld bc,$0340		; 64 runs of 3 bytes, 4 apart in the source and in VRAM
	ld ix,4
	ld iy,4
	xor a
	call jt_vwrite
	pop hl
	pop de
	inc de
	inc de
	inc de
	push hl
	ld hl,.p3		; 64 runs of the one byte, 4 apart in VRAM
	ld bc,$0140
	ld ix,0
	ld a,1
	call jt_vwrite
	pop hl
	inc h
	pop de
	pop iy
	pop ix
	ld c,$BE
	ret
.p3:	db 0
; column: as $AFCB in bank 13: 26 name table cells at VRAM $3880 + A + 64 * row (A even,
; below $40), 2 bytes each from HL on. Returns HL + 52; A and the flags change; BC, DE, IX
; and IY are kept.
column:	push ix
	push iy
	push de
	push bc
	add a,$80
	ld e,a
	ld d,$38
	ld bc,$021A		; 26 runs of 2 bytes
	ld ix,2
	ld iy,64
	xor a
	call jt_vwrite
	ld de,52
	add hl,de
	pop bc
	pop de
	pop iy
	pop ix
	ret
endpage

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Tecmo World Cup '93 (Europe).cht, "P1 Country Modifier": RAM $C123 is player 1's country,
# the cursor position on the country select grid read row by row: 00 ALG, 01 ARG, 02 BEL,
# ... 0B ITA, ... 16 USA, 17 YUG. Values above 17 print garbled names
poke "Player 1 country"
ar 00C1-23??
endpoke

# Tecmo World Cup '93 (Europe).cht, "P2 Country Modifier": RAM $C124 is the country of
# the other side. In World Cup mode the game sets it to the next opponent when the league
# table appears, and the code holds the opponent at the chosen country. Same values as $C123
poke "Opponent country"
ar 00C1-24??
endpoke
