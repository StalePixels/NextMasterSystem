# The Incredible Crash Dummies (Europe, Brazil) (En), CRC32 B4584DDE, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from sitescan output with reference I/O logs (60 s and 600 s of
# random input) and these entry points (sitescan --entry), which the scanner does not find:
# - the frame handler's state table at $03E5 (state in $C099) and the line handler's at $0458
#   (state in $C09A), both read through $1E40;
# - the text printer's control code table at $097C;
# - the tables read through $1E40 at $25AD, $25E9, $3627, $3867, $3B12-$3B39 (one entry a day),
#   $3C6C and $6255, and the 4-byte table at $26D9;
# - the day handlers the game stores in $C09B: $13F1, $1B49, $1DB6.
# Decisions:
# - RST $30 is free ($002D-$0037 hold $00, and no code or reference run uses RST $30), so $30
#   is the io vector.
# - The text printer $091D reads a string after each CALL $091D. The scanner decodes those
#   strings as code; the OUT ($A5),A it finds at $1934 is text and is not patched.
# - The game runs its play in the frame handler with interrupts off; on the Next the
#   once-a-frame work still comes before the picture in play, and play frames show no tear.
# - hsplit: the high score entry ($3942) scrolls its letter strip with register 8 writes from
#   line interrupts ($047D, $049B).
# - The split comes 2 lines late on the Next (the line event, then two traps for the register
#   write), so the strip's top 2 lines kept the old scroll. The frame handler's line counter
#   at $0434 is $45, not $46: the line events come at lines 69, 139 and 149, not 70, 141 and
#   151, and the strip's scroll lands on its first line, as on the Master System.
# - The reset button (port $DD bit 4, $0406) restarts the game at $0B70, not through $0000.
name The Incredible Crash Dummies
cart B4584DDE
hz 50		; No-Intro regions Europe, Brazil
vector 30 io
hsplit
asm 00001 2   ; IM 1 -> IM 2
    im 2
endasm
site 0018B   ; IN A,($7E)
site 00195   ; IN A,($BF)
site 001A2   ; OUT ($BF),A
site 001A8   ; OUT ($BF),A
site 001EA   ; IN A,($BF)
site 001F3   ; OUT (C),E
site 001F7   ; OUT (C),D
site 001FD   ; OUTI
site 00212   ; IN A,($BF)
site 00219   ; OUT (C),E
site 0021D   ; OUT (C),D
site 00224   ; INI
site 00242   ; OUT ($BF),A
site 00248   ; OUT ($BF),A
site 0024D   ; OUT ($BF),A
site 00253   ; OUT ($BF),A
site 0026A   ; OUT ($BF),A
site 00270   ; OUT ($BF),A
site 00287   ; OUT ($BF),A
site 0028D   ; OUT ($BF),A
site 00341   ; IN A,($BF)
site 00346   ; OUT (C),E
site 0034A   ; OUT (C),D
site 00365   ; OUT (C),A
site 003AA   ; IN A,($DC)
site 003C9   ; IN A,($BF)
site 00406   ; IN A,($DD)
asm 00434 2   ; LD A,$46: line counter for the high score entry's split
    ld a,$45
endasm
site 00436   ; OUT ($BF),A
site 0043D   ; OUT ($BF),A
site 0046C   ; OUT ($BF),A
site 00473   ; OUT ($BF),A
site 00481   ; OUT ($BF),A
site 00488   ; OUT ($BF),A
site 0048C   ; OUT ($BF),A
site 00493   ; OUT ($BF),A
site 0049D   ; OUT ($BF),A
site 004A4   ; OUT ($BF),A
site 004B5   ; OUT ($BF),A
site 004B9   ; OUT ($BF),A
site 004CB   ; OUTI
site 004CD   ; OUTI
site 004CF   ; OUTI
site 004D1   ; OUTI
site 004D3   ; OUTI
site 004D5   ; OUTI
site 004D7   ; OUTI
site 004D9   ; OUTI
site 004DB   ; OUTI
site 004DD   ; OUTI
site 004DF   ; OUTI
site 004E1   ; OUTI
site 004E3   ; OUTI
site 004E5   ; OUTI
site 004E7   ; OUTI
site 004E9   ; OUTI
site 004EB   ; OUTI
site 004ED   ; OUTI
site 004EF   ; OUTI
site 004F1   ; OUTI
site 004F3   ; OUTI
site 004F5   ; OUTI
site 004F7   ; OUTI
site 004F9   ; OUTI
site 004FB   ; OUTI
site 004FD   ; OUTI
site 004FF   ; OUTI
site 00501   ; OUTI
site 00503   ; OUTI
site 00505   ; OUTI
site 00507   ; OUTI
site 00509   ; OUTI
site 0050B   ; OUTI
site 0050D   ; OUTI
site 0050F   ; OUTI
site 00511   ; OUTI
site 00513   ; OUTI
site 00515   ; OUTI
site 00517   ; OUTI
site 00519   ; OUTI
site 0051B   ; OUTI
site 0051D   ; OUTI
site 0051F   ; OUTI
site 00521   ; OUTI
site 00523   ; OUTI
site 00525   ; OUTI
site 00527   ; OUTI
site 00529   ; OUTI
site 0052B   ; OUTI
site 0052D   ; OUTI
site 0052F   ; OUTI
site 00531   ; OUTI
site 00533   ; OUTI
site 00535   ; OUTI
site 00537   ; OUTI
site 00539   ; OUTI
site 0053B   ; OUTI
site 0053D   ; OUTI
site 0053F   ; OUTI
site 00541   ; OUTI
site 00543   ; OUTI
site 00545   ; OUTI
site 00547   ; OUTI
site 00549   ; OUTI
site 0054D   ; OUT ($BF),A
site 00551   ; OUT ($BF),A
site 00555   ; OUTI
site 00557   ; OUTI
site 00559   ; OUTI
site 0055B   ; OUTI
site 0055D   ; OUTI
site 0055F   ; OUTI
site 00561   ; OUTI
site 00563   ; OUTI
site 00565   ; OUTI
site 00567   ; OUTI
site 00569   ; OUTI
site 0056B   ; OUTI
site 0056D   ; OUTI
site 0056F   ; OUTI
site 00571   ; OUTI
site 00573   ; OUTI
site 00575   ; OUTI
site 00577   ; OUTI
site 00579   ; OUTI
site 0057B   ; OUTI
site 0057D   ; OUTI
site 0057F   ; OUTI
site 00581   ; OUTI
site 00583   ; OUTI
site 00585   ; OUTI
site 00587   ; OUTI
site 00589   ; OUTI
site 0058B   ; OUTI
site 0058D   ; OUTI
site 0058F   ; OUTI
site 00591   ; OUTI
site 00593   ; OUTI
site 00595   ; OUTI
site 00597   ; OUTI
site 00599   ; OUTI
site 0059B   ; OUTI
site 0059D   ; OUTI
site 0059F   ; OUTI
site 005A1   ; OUTI
site 005A3   ; OUTI
site 005A5   ; OUTI
site 005A7   ; OUTI
site 005A9   ; OUTI
site 005AB   ; OUTI
site 005AD   ; OUTI
site 005AF   ; OUTI
site 005B1   ; OUTI
site 005B3   ; OUTI
site 005B5   ; OUTI
site 005B7   ; OUTI
site 005B9   ; OUTI
site 005BB   ; OUTI
site 005BD   ; OUTI
site 005BF   ; OUTI
site 005C1   ; OUTI
site 005C3   ; OUTI
site 005C5   ; OUTI
site 005C7   ; OUTI
site 005C9   ; OUTI
site 005CB   ; OUTI
site 005CD   ; OUTI
site 005CF   ; OUTI
site 005D1   ; OUTI
site 005D3   ; OUTI
site 005D5   ; OUTI
site 005D7   ; OUTI
site 005D9   ; OUTI
site 005DB   ; OUTI
site 005DD   ; OUTI
site 005DF   ; OUTI
site 005E1   ; OUTI
site 005E3   ; OUTI
site 005E5   ; OUTI
site 005E7   ; OUTI
site 005E9   ; OUTI
site 005EB   ; OUTI
site 005ED   ; OUTI
site 005EF   ; OUTI
site 005F1   ; OUTI
site 005F3   ; OUTI
site 005F5   ; OUTI
site 005F7   ; OUTI
site 005F9   ; OUTI
site 005FB   ; OUTI
site 005FD   ; OUTI
site 005FF   ; OUTI
site 00601   ; OUTI
site 00603   ; OUTI
site 00605   ; OUTI
site 00607   ; OUTI
site 00609   ; OUTI
site 0060B   ; OUTI
site 0060D   ; OUTI
site 0060F   ; OUTI
site 00611   ; OUTI
site 00613   ; OUTI
site 00615   ; OUTI
site 00617   ; OUTI
site 00619   ; OUTI
site 0061B   ; OUTI
site 0061D   ; OUTI
site 0061F   ; OUTI
site 00621   ; OUTI
site 00623   ; OUTI
site 00625   ; OUTI
site 00627   ; OUTI
site 00629   ; OUTI
site 0062B   ; OUTI
site 0062D   ; OUTI
site 0062F   ; OUTI
site 00631   ; OUTI
site 00633   ; OUTI
site 00635   ; OUTI
site 00637   ; OUTI
site 00639   ; OUTI
site 0063B   ; OUTI
site 0063D   ; OUTI
site 0063F   ; OUTI
site 00641   ; OUTI
site 00643   ; OUTI
site 00645   ; OUTI
site 00647   ; OUTI
site 00649   ; OUTI
site 0064B   ; OUTI
site 0064D   ; OUTI
site 0064F   ; OUTI
site 00651   ; OUTI
site 00653   ; OUTI
site 0065B   ; OUTD
site 0065D   ; OUTD
site 0065F   ; OUTD
site 00661   ; OUTD
site 00663   ; OUTD
site 00665   ; OUTD
site 00667   ; OUTD
site 00669   ; OUTD
site 0066B   ; OUTD
site 0066D   ; OUTD
site 0066F   ; OUTD
site 00671   ; OUTD
site 00673   ; OUTD
site 00675   ; OUTD
site 00677   ; OUTD
site 00679   ; OUTD
site 0067B   ; OUTD
site 0067D   ; OUTD
site 0067F   ; OUTD
site 00681   ; OUTD
site 00683   ; OUTD
site 00685   ; OUTD
site 00687   ; OUTD
site 00689   ; OUTD
site 0068B   ; OUTD
site 0068D   ; OUTD
site 0068F   ; OUTD
site 00691   ; OUTD
site 00693   ; OUTD
site 00695   ; OUTD
site 00697   ; OUTD
site 00699   ; OUTD
site 0069B   ; OUTD
site 0069D   ; OUTD
site 0069F   ; OUTD
site 006A1   ; OUTD
site 006A3   ; OUTD
site 006A5   ; OUTD
site 006A7   ; OUTD
site 006A9   ; OUTD
site 006AB   ; OUTD
site 006AD   ; OUTD
site 006AF   ; OUTD
site 006B1   ; OUTD
site 006B3   ; OUTD
site 006B5   ; OUTD
site 006B7   ; OUTD
site 006B9   ; OUTD
site 006BB   ; OUTD
site 006BD   ; OUTD
site 006BF   ; OUTD
site 006C1   ; OUTD
site 006C3   ; OUTD
site 006C5   ; OUTD
site 006C7   ; OUTD
site 006C9   ; OUTD
site 006CB   ; OUTD
site 006CD   ; OUTD
site 006CF   ; OUTD
site 006D1   ; OUTD
site 006D3   ; OUTD
site 006D5   ; OUTD
site 006D7   ; OUTD
site 006D9   ; OUTD
site 006DD   ; OUT ($BF),A
site 006E1   ; OUT ($BF),A
site 006E6   ; OUTI
site 006E8   ; OUTD
site 006EC   ; OUTI
site 006EE   ; OUTD
site 006F2   ; OUTI
site 006F4   ; OUTD
site 006F8   ; OUTI
site 006FA   ; OUTD
site 006FE   ; OUTI
site 00700   ; OUTD
site 00704   ; OUTI
site 00706   ; OUTD
site 0070A   ; OUTI
site 0070C   ; OUTD
site 00710   ; OUTI
site 00712   ; OUTD
site 00716   ; OUTI
site 00718   ; OUTD
site 0071C   ; OUTI
site 0071E   ; OUTD
site 00722   ; OUTI
site 00724   ; OUTD
site 00728   ; OUTI
site 0072A   ; OUTD
site 0072E   ; OUTI
site 00730   ; OUTD
site 00734   ; OUTI
site 00736   ; OUTD
site 0073A   ; OUTI
site 0073C   ; OUTD
site 00740   ; OUTI
site 00742   ; OUTD
site 00746   ; OUTI
site 00748   ; OUTD
site 0074C   ; OUTI
site 0074E   ; OUTD
site 00752   ; OUTI
site 00754   ; OUTD
site 00758   ; OUTI
site 0075A   ; OUTD
site 0075E   ; OUTI
site 00760   ; OUTD
site 00764   ; OUTI
site 00766   ; OUTD
site 0076A   ; OUTI
site 0076C   ; OUTD
site 00770   ; OUTI
site 00772   ; OUTD
site 00776   ; OUTI
site 00778   ; OUTD
site 0077C   ; OUTI
site 0077E   ; OUTD
site 00782   ; OUTI
site 00784   ; OUTD
site 00788   ; OUTI
site 0078A   ; OUTD
site 0078E   ; OUTI
site 00790   ; OUTD
site 00794   ; OUTI
site 00796   ; OUTD
site 0079A   ; OUTI
site 0079C   ; OUTD
site 007A0   ; OUTI
site 007A2   ; OUTD
site 007A6   ; OUTI
site 007A8   ; OUTD
site 007AC   ; OUTI
site 007AE   ; OUTD
site 007B2   ; OUTI
site 007B4   ; OUTD
site 007B8   ; OUTI
site 007BA   ; OUTD
site 007BE   ; OUTI
site 007C0   ; OUTD
site 007C4   ; OUTI
site 007C6   ; OUTD
site 007CA   ; OUTI
site 007CC   ; OUTD
site 007D0   ; OUTI
site 007D2   ; OUTD
site 007D6   ; OUTI
site 007D8   ; OUTD
site 007DC   ; OUTI
site 007DE   ; OUTD
site 007E2   ; OUTI
site 007E4   ; OUTD
site 007E8   ; OUTI
site 007EA   ; OUTD
site 007EE   ; OUTI
site 007F0   ; OUTD
site 007F4   ; OUTI
site 007F6   ; OUTD
site 007FA   ; OUTI
site 007FC   ; OUTD
site 00800   ; OUTI
site 00802   ; OUTD
site 00806   ; OUTI
site 00808   ; OUTD
site 0080C   ; OUTI
site 0080E   ; OUTD
site 00812   ; OUTI
site 00814   ; OUTD
site 00818   ; OUTI
site 0081A   ; OUTD
site 0081E   ; OUTI
site 00820   ; OUTD
site 00824   ; OUTI
site 00826   ; OUTD
site 0082A   ; OUTI
site 0082C   ; OUTD
site 00830   ; OUTI
site 00832   ; OUTD
site 00836   ; OUTI
site 00838   ; OUTD
site 0083C   ; OUTI
site 0083E   ; OUTD
site 00842   ; OUTI
site 00844   ; OUTD
site 00848   ; OUTI
site 0084A   ; OUTD
site 0084E   ; OUTI
site 00850   ; OUTD
site 00854   ; OUTI
site 00856   ; OUTD
site 0085A   ; OUTI
site 0085C   ; OUTD
site 00860   ; OUTI
site 00862   ; OUTD
site 008A8   ; OUT ($BF),A
site 008AD   ; OUT ($BF),A
site 008B2   ; OUT ($BE),A
site 008B9   ; OUT ($BE),A
site 008C7   ; OUT ($BF),A
site 008CC   ; OUT ($BF),A
site 008D1   ; OUT ($BE),A
site 008D8   ; OUT ($BE),A
site 008FF   ; OUT ($BF),A
site 00902   ; OUT ($BF),A
site 00905   ; OUT ($BE),A
site 0090E   ; OUT ($BE),A
site 00B69   ; IN A,($DD)
site 00B7A   ; OUT ($BF),A
site 00B7E   ; OUT ($BF),A
site 00B81   ; OUT ($BE),A
site 00B90   ; OUT ($BF),A
site 00B97   ; OUT ($BF),A
site 00B9E   ; OUT ($BF),A
site 00BA5   ; OUT ($BF),A
site 00BE7   ; OUT ($BF),A
site 00BEE   ; OUT ($BF),A
site 00C2E   ; OUT ($BF),A
site 00C35   ; OUT ($BF),A
site 00C3B   ; OUT ($BF),A
site 00C42   ; OUT ($BF),A
site 00D3F   ; OUT ($BF),A
site 00D46   ; OUT ($BF),A
site 00D4C   ; OUT ($BF),A
site 00D53   ; OUT ($BF),A
site 00D76   ; OUT ($BF),A
site 00D7D   ; OUT ($BF),A
site 00DAA   ; OUT ($BF),A
site 00DB1   ; OUT ($BF),A
site 00E4B   ; OUT ($BF),A
site 00E52   ; OUT ($BF),A
site 00F94   ; OUT ($BF),A
site 00F9B   ; OUT ($BF),A
site 01095   ; OUT ($BF),A
site 0109C   ; OUT ($BF),A
site 01DDB   ; OUT ($BF),A
site 01DE5   ; OUT ($BF),A
site 01DE9   ; OUT ($BE),A
site 01E03   ; IN A,($7E)
site 02E61   ; OUT (C),E
site 02E64   ; OUT (C),D
site 02E67   ; OUTI
site 02E69   ; OUTI
site 02E6B   ; OUTI
site 02E6D   ; OUTI
site 02E6F   ; OUTI
site 02E71   ; OUTI
site 02E73   ; OUTI
site 02E75   ; OUTI
site 02E77   ; OUTI
site 02E79   ; OUTI
site 02E7B   ; OUTI
site 02E7D   ; OUTI
site 02E7F   ; OUTI
site 02E81   ; OUTI
site 02E83   ; OUTI
site 02E85   ; OUTI
site 02E87   ; OUTI
site 02E89   ; OUTI
site 02E8B   ; OUTI
site 02E8D   ; OUTI
site 02E8F   ; OUTI
site 02E91   ; OUTI
site 02E93   ; OUTI
site 02E95   ; OUTI
site 02E97   ; OUTI
site 02E99   ; OUTI
site 02E9B   ; OUTI
site 02E9D   ; OUTI
site 02E9F   ; OUTI
site 02EA1   ; OUTI
site 02EA3   ; OUTI
site 02EA5   ; OUTI
site 033E0   ; OUT (C),A
site 033E3   ; OUT (C),A
site 033EE   ; OUTI
site 033F0   ; OUT (C),A
site 033F3   ; OUTI
site 033F5   ; OUT (C),A
site 033F8   ; OUTI
site 033FA   ; OUT (C),A
site 033FD   ; OUTI
site 033FF   ; OUT (C),A
site 03402   ; OUTI
site 03404   ; OUT (C),A
site 03407   ; OUTI
site 03409   ; OUT (C),A
site 0340C   ; OUTI
site 0340E   ; OUT (C),A
site 03411   ; OUTI
site 03413   ; OUT (C),A
site 034C9   ; OUT ($BF),A
site 034CE   ; OUT (C),D
site 034D1   ; OUTI
site 034D4   ; OUT ($BF),A
site 034D8   ; OUT (C),D
site 034DB   ; OUTI
site 034DD   ; OUT ($BF),A
site 034E2   ; OUT (C),D
site 034E5   ; OUTI
site 034E8   ; OUT ($BF),A
site 034EC   ; OUT (C),D
site 034F0   ; OUTI
site 037B6   ; OUT (C),E
site 037BA   ; OUT (C),D
site 037D4   ; OUTI
site 037D8   ; OUTI
site 037DC   ; OUTI
site 037E0   ; OUTI
site 03805   ; OUT ($BF),A
site 0380B   ; OUT ($BF),A
site 03810   ; OUTI
site 03812   ; OUTI
site 03814   ; OUTI
site 03816   ; OUTI
site 03958   ; OUT ($BF),A
site 0395F   ; OUT ($BF),A
site 03AC9   ; OUT ($BF),A
site 03AD0   ; OUT ($BF),A
site 3E22D   ; OUT ($7F),A
site 3E231   ; OUT ($7F),A
site 3E23E   ; OUT ($7F),A
site 3E242   ; OUT ($7F),A
site 3E273   ; OUT ($7F),A
site 3E28A   ; OUT ($7F),A
site 3E29E   ; OUT ($7F),A
site 3E2AD   ; OUT ($7F),A
site 3E2C4   ; OUT ($7F),A
site 3E2D8   ; OUT ($7F),A
site 3E305   ; OUT ($7F),A
site 3E318   ; OUT ($7F),A
site 3E32F   ; OUT ($7F),A
site 3E335   ; OUT ($7F),A
site 3E359   ; OUT ($7F),A
site 3E370   ; OUT ($7F),A
site 3E384   ; OUT ($7F),A
site 3E3E1   ; OUT ($7F),A
site 3E5E2   ; OUT ($7F),A
site 3E5E7   ; OUT ($7F),A
site 3E5FB   ; OUT ($7F),A
site 3E60E   ; OUT ($7F),A
site 3E61A   ; OUT ($7F),A
site 3E62D   ; OUT ($7F),A
site 3E980   ; OUT ($7F),A
site 3E984   ; OUT ($7F),A
site 3E988   ; OUT ($7F),A
site 3E98C   ; OUT ($7F),A
site 3E9E5   ; OUT ($BF),A
site 3E9EC   ; OUT ($BF),A
mapst 001B3   ; LD ($FFFF),A
mapst 001D3   ; LD ($FFFF),A
mapst 00233   ; LD ($FFFF),A
mapst 0023A   ; LD ($FFFF),A
mapst 00413   ; LD ($FFFF),A
mapst 0041E   ; LD ($FFFF),A
mapst 00AD4   ; LD ($FFFF),A
mapst 00AEB   ; LD ($FFFF),A
mapst 00B39   ; LD ($FFFC),A
mapst 00B3C   ; LD ($FFFD),A
mapst 00B40   ; LD ($FFFE),A
mapst 00B44   ; LD ($FFFF),A
mapst 00BF9   ; LD ($FFFF),A
mapst 00D97   ; LD ($FFFF),A
mapst 00DDC   ; LD ($FFFF),A
mapst 00F1A   ; LD ($FFFF),A
mapst 00F41   ; LD ($FFFF),A
mapst 00F69   ; LD ($FFFF),A
mapst 00FE5   ; LD ($FFFF),A
mapst 0108A   ; LD ($FFFF),A
mapst 0109F   ; LD ($FFFF),A
mapst 012BB   ; LD ($FFFF),A
mapst 012CC   ; LD ($FFFF),A
mapst 012DD   ; LD ($FFFF),A
mapst 01311   ; LD ($FFFF),A
mapst 01329   ; LD ($FFFF),A
mapst 01334   ; LD ($FFFF),A
mapst 01534   ; LD ($FFFF),A
mapst 0154F   ; LD ($FFFF),A
mapst 01560   ; LD ($FFFF),A
mapst 01578   ; LD ($FFFF),A
mapst 01588   ; LD ($FFFF),A
mapst 01596   ; LD ($FFFF),A
mapst 015A1   ; LD ($FFFF),A
mapst 017F6   ; LD ($FFFF),A
mapst 0180C   ; LD ($FFFF),A
mapst 0181D   ; LD ($FFFF),A
mapst 01835   ; LD ($FFFF),A
mapst 01A0D   ; LD ($FFFF),A
mapst 01A23   ; LD ($FFFF),A
mapst 01A34   ; LD ($FFFF),A
mapst 01A6D   ; LD ($FFFF),A
mapst 01C97   ; LD ($FFFF),A
mapst 01CAD   ; LD ($FFFF),A
mapst 01CBE   ; LD ($FFFF),A
mapst 01CD6   ; LD ($FFFF),A
mapst 01CE6   ; LD ($FFFF),A
mapst 01D05   ; LD ($FFFF),A
mapst 0237D   ; LD ($FFFF),A
mapst 02391   ; LD ($FFFF),A
mapst 02787   ; LD ($FFFF),A
mapst 027A4   ; LD ($FFFF),A
mapst 02B52   ; LD ($FFFF),A
mapst 02D1E   ; LD ($FFFF),A
mapst 02DA9   ; LD ($FFFF),A
mapst 02E20   ; LD ($FFFF),A
mapst 02E5B   ; LD ($FFFF),A
mapst 02EC0   ; LD ($FFFF),A
mapst 02ECE   ; LD ($FFFF),A
mapst 03633   ; LD ($FFFF),A
mapst 0381B   ; LD ($FFFF),A
mapst 0385A   ; LD ($FFFF),A
mapst 03966   ; LD ($FFFF),A
mapst 03DA3   ; LD ($FFFF),A
mapst 03DB2   ; LD ($FFFF),A
mapst 03DD7   ; LD ($FFFF),A
mapst 03DE6   ; LD ($FFFF),A
mapst 03DF1   ; LD ($FFFF),A
mapst 03DF8   ; LD ($FFFF),A
mapst 01A55   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 02A36   # LD ($FFFF),A; after LD A,$07; 32 bytes of valid code before it
mapst 02A90   # LD ($FFFF),A; after LD A,$00; 32 bytes of valid code before it

# Incredible Crash Dummies, The (Europe, Brazil).cht, "Infinite Lives" (also in the Action
# Replay file): RAM $C08B is the lives count; held at 9 a lost life does not reduce it
poke "Infinite lives"
ar 00C0-8B09
endpoke

# Incredible Crash Dummies, The (Europe, Brazil).cht, "Infinite Time" (also in the Action
# Replay file): RAM $C085 is the stage clock in BCD seconds; held at 99 it never runs down
poke "Infinite time"
ar 00C0-8599
endpoke
