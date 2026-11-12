# Incredible Hulk, The (Europe, Brazil) (En), CRC32 BE9A7071, 512K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from sitescan output with a 600 s reference I/O log, then decided
# by hand.
#
# Decisions:
# - No free RST vector: the game uses RST $18, $20 (often), $30 and $38, and $08 and $10 are
#   inside the reset code. $0000-$0002 (DI; LD SP part) is the io vector; the game starts at
#   $0004 with SP $DFEE. The game has no RST $00; $0034 (after RST $30) is a JP $0000, which
#   the runtime turns into a jump to the start. The game has no IM instruction.
# - The sprite and tile drawing code is unrolled OUTI, OUTD, OUT (C),r and OUT ($BE),A blocks
#   in bank 0 ($0C00-$0CFF, $0E00-$0EFF, $1580-$1D0B, $3920-$39AF) and bank 1, entered at a
#   computed place by JP (IY) and JP (IX). Every I/O instruction of each block is a site,
#   also those the log did not run, because any of them can be an entry.
# - The interrupt handler at $0038 maps bank 30 into slot 1 when bit 2 of $C4DD is set and
#   runs $4024 there: the intro, title and high score sequence, whose code is in bank 30
#   at $4000-$53xx. That code counts frames with HALT (see the page) and writes CRAM 64 bytes
#   at a time at $4072.
# - $31C0/$31C3 is a delay loop of 26 T-states a pass (65536 passes from $31C0): through the
#   Next's faster CPU the copyright, title picture and high score screens showed for a fifth
#   of their time. A far call pads each pass to the same time at 28 MHz (page 0, delay).
# - $54CB writes bank $17 to $FFFF through LD (HL),n; the maphl form takes only banks below
#   16, so a far call does it (page 0, map17). Unpatched, the next call ran in the wrong bank
#   and the game reset to the Sega licence screen as play started.
# - $1EBE-$1FDD writes 16 tile rows, each three bytes looked up through the table at D and a
#   zero. Through the runtime one pass cost about 148,000 cycles and two or three passes in a
#   frame made most play frame overruns. A far call at each row start writes the rows left
#   with one OTIR (page 0, blk).
# - $21DF-$232E is a second block of 16 tile rows, each three bytes looked up through the
#   table at D and their OR, entered at a row start by JP (IY). It runs while the picture
#   scrolls; through the runtime one pass cost about 178,000 cycles. A far call at each row
#   start writes the rows left with one OTIR (page 0, blk2).
# - Bank 17 at $B000-$B210 and bank 31 at $8000-$8230 and $9800-$9F10 are a development kit's
#   link code (ports $3E and $C0, code run from RAM at $DC00-$DFFF); nothing in the cart runs
#   it. Its I/O and mapper rows are left unpatched (unused in data/scan-verdicts.tsv).
# - $A4BD in bank 23 (the sound bank) is a routine that reads ports $BF and $C1 and calls
#   $A4D5; no path reaches it. Its two reads are patched as code.
name Incredible Hulk, The
cart BE9A7071
hz 50		; No-Intro regions Europe, Brazil
vector 00 io
start 0004 DFEE
site 00032   ; OUT ($C0),A
site 00CD2   ; OUTD
site 00CD4   ; OUTD
site 00CD6   ; OUTD
site 00CD8   ; OUTD
site 00CDA   ; OUTD
site 00CDC   ; OUTD
site 00CDE   ; OUTD
site 00CE0   ; OUTD
site 00CE2   ; OUTD
site 00CE4   ; OUTD
site 00CE6   ; OUTD
site 00CE8   ; OUTD
site 00CEA   ; OUTD
site 00CEC   ; OUTD
site 00CEE   ; OUTD
site 00CF0   ; OUTD
site 00CF2   ; OUTD
site 00CF4   ; OUTD
site 00CF6   ; OUTD
site 00CF8   ; OUTD
site 00CFA   ; OUTD
site 00CFC   ; OUTD
site 00CFE   ; OUTD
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
site 00EB4   ; OUTI
site 00EB6   ; OUTI
site 00EB8   ; OUTI
site 00EBA   ; OUTI
site 00EBC   ; OUTI
site 00EBE   ; OUTI
site 00EC0   ; OUTI
site 00EC2   ; OUTI
site 00EC4   ; OUTI
site 00EC6   ; OUTI
site 00EC8   ; OUTI
site 00ECA   ; OUTI
site 00ECC   ; OUTI
site 00ECE   ; OUTI
site 00ED0   ; OUTI
site 00ED2   ; OUTI
site 00ED4   ; OUTI
site 00ED6   ; OUTI
site 00ED8   ; OUTI
site 00EDA   ; OUTI
site 00EDC   ; OUTI
site 00EDE   ; OUTI
site 00EE0   ; OUTI
site 00EE2   ; OUTI
site 00EE4   ; OUTI
site 00EE6   ; OUTI
site 00EE8   ; OUTI
site 00EEA   ; OUTI
site 00EEC   ; OUTI
site 00EEE   ; OUTI
site 00EF0   ; OUTI
site 00EF2   ; OUTI
site 00EF4   ; OUTI
site 00EF6   ; OUTI
site 00EF8   ; OUTI
site 00EFA   ; OUTI
site 00EFC   ; OUTI
site 00EFE   ; OUTI
site 01676   ; OUTD
site 01678   ; OUT ($BE),A
site 0167C   ; OUTD
site 0167E   ; OUT ($BE),A
site 01682   ; OUTD
site 01684   ; OUT ($BE),A
site 01688   ; OUTD
site 0168A   ; OUT ($BE),A
site 0168E   ; OUTD
site 01690   ; OUT ($BE),A
site 01694   ; OUTD
site 01696   ; OUT ($BE),A
site 0169A   ; OUTD
site 0169C   ; OUT ($BE),A
site 016A0   ; OUTD
site 016A2   ; OUT ($BE),A
site 016A6   ; OUTD
site 016A8   ; OUT ($BE),A
site 016AC   ; OUTD
site 016AE   ; OUT ($BE),A
site 016B2   ; OUTD
site 016B4   ; OUT ($BE),A
site 016B8   ; OUTD
site 016BA   ; OUT ($BE),A
site 016BE   ; OUTD
site 016C0   ; OUT ($BE),A
site 016C4   ; OUTD
site 016C6   ; OUT ($BE),A
site 016CA   ; OUTD
site 016CC   ; OUT ($BE),A
site 016D0   ; OUTD
site 016D2   ; OUT ($BE),A
site 016D6   ; OUTD
site 016D8   ; OUT ($BE),A
site 016DC   ; OUTD
site 016DE   ; OUT ($BE),A
site 016E2   ; OUTD
site 016E4   ; OUT ($BE),A
site 016E8   ; OUTD
site 016EA   ; OUT ($BE),A
site 016EE   ; OUTD
site 016F0   ; OUT ($BE),A
site 016F4   ; OUTD
site 016F6   ; OUT ($BE),A
site 016FA   ; OUTD
site 016FC   ; OUT ($BE),A
site 01900   ; OUTI
site 01902   ; OUTI
site 01904   ; OUTI
site 01906   ; OUT (C),A
site 01908   ; OUTI
site 0190A   ; OUTI
site 0190C   ; OUTI
site 0190E   ; OUT (C),A
site 01910   ; OUTI
site 01912   ; OUTI
site 01914   ; OUTI
site 01916   ; OUT (C),A
site 01918   ; OUTI
site 0191A   ; OUTI
site 0191C   ; OUTI
site 0191E   ; OUT (C),A
site 01920   ; OUTI
site 01922   ; OUTI
site 01924   ; OUTI
site 01926   ; OUT (C),A
site 01928   ; OUTI
site 0192A   ; OUTI
site 0192C   ; OUTI
site 0192E   ; OUT (C),A
site 01930   ; OUTI
site 01932   ; OUTI
site 01934   ; OUTI
site 01936   ; OUT (C),A
site 01938   ; OUTI
site 0193A   ; OUTI
site 0193C   ; OUTI
site 0193E   ; OUT (C),A
site 01940   ; OUTI
site 01942   ; OUTI
site 01944   ; OUTI
site 01946   ; OUT (C),A
site 01948   ; OUTI
site 0194A   ; OUTI
site 0194C   ; OUTI
site 0194E   ; OUT (C),A
site 01950   ; OUTI
site 01952   ; OUTI
site 01954   ; OUTI
site 01956   ; OUT (C),A
site 01958   ; OUTI
site 0195A   ; OUTI
site 0195C   ; OUTI
site 0195E   ; OUT (C),A
site 01960   ; OUTI
site 01962   ; OUTI
site 01964   ; OUTI
site 01966   ; OUT (C),A
site 01968   ; OUTI
site 0196A   ; OUTI
site 0196C   ; OUTI
site 0196E   ; OUT (C),A
site 01970   ; OUTI
site 01972   ; OUTI
site 01974   ; OUTI
site 01976   ; OUT (C),A
site 01978   ; OUTI
site 0197A   ; OUTI
site 0197C   ; OUTI
site 0197E   ; OUT (C),A
site 019CF   ; OUT (C),B
site 019D1   ; OUT (C),L
site 019D3   ; OUT (C),H
site 019D5   ; OUT (C),A
site 019D7   ; OUT (C),B
site 019D9   ; OUT (C),L
site 019DB   ; OUT (C),H
site 019DD   ; OUT (C),A
site 019DF   ; OUT (C),B
site 019E1   ; OUT (C),L
site 019E3   ; OUT (C),H
site 019E5   ; OUT (C),A
site 019E7   ; OUT (C),B
site 019E9   ; OUT (C),L
site 019EB   ; OUT (C),H
site 019ED   ; OUT (C),A
site 019EF   ; OUT (C),B
site 019F1   ; OUT (C),L
site 019F3   ; OUT (C),H
site 019F5   ; OUT (C),A
site 019F7   ; OUT (C),B
site 019F9   ; OUT (C),L
site 019FB   ; OUT (C),H
site 019FD   ; OUT (C),A
site 019FF   ; OUT (C),B
site 01A01   ; OUT (C),L
site 01A03   ; OUT (C),H
site 01A05   ; OUT (C),A
site 01A07   ; OUT (C),B
site 01A09   ; OUT (C),L
site 01A0B   ; OUT (C),H
site 01A0D   ; OUT (C),A
site 01A33   ; OUT (C),B
site 01A35   ; OUT (C),B
site 01A37   ; OUT (C),B
site 01A39   ; OUT (C),B
site 01A3B   ; OUT (C),B
site 01A3D   ; OUT (C),B
site 01A3F   ; OUT (C),B
site 01A41   ; OUT (C),B
site 01A43   ; OUT (C),B
site 01A45   ; OUT (C),B
site 01A47   ; OUT (C),B
site 01A49   ; OUT (C),B
site 01A4B   ; OUT (C),B
site 01A4D   ; OUT (C),B
site 01A4F   ; OUT (C),B
site 01A51   ; OUT (C),B
site 01A53   ; OUT (C),B
site 01A55   ; OUT (C),B
site 01A57   ; OUT (C),B
site 01A59   ; OUT (C),B
site 01A5B   ; OUT (C),B
site 01A5D   ; OUT (C),B
site 01A5F   ; OUT (C),B
site 01A61   ; OUT (C),B
site 01A63   ; OUT (C),B
site 01A65   ; OUT (C),B
site 01A67   ; OUT (C),B
site 01A69   ; OUT (C),B
site 01A6B   ; OUT (C),B
site 01A6D   ; OUT (C),B
site 01A6F   ; OUT (C),B
site 01A71   ; OUT (C),B
site 01A73   ; OUT (C),B
site 01A75   ; OUT (C),B
site 01A77   ; OUT (C),B
site 01A79   ; OUT (C),B
site 01A7B   ; OUT (C),B
site 01A7D   ; OUT (C),B
site 01A7F   ; OUT (C),B
site 01A81   ; OUT (C),B
site 01A83   ; OUT (C),B
site 01A85   ; OUT (C),B
site 01A87   ; OUT (C),B
site 01A89   ; OUT (C),B
site 01A8B   ; OUT (C),B
site 01A8D   ; OUT (C),B
site 01A8F   ; OUT (C),B
site 01A91   ; OUT (C),B
site 01A93   ; OUT (C),B
site 01A95   ; OUT (C),B
site 01A97   ; OUT (C),B
site 01A99   ; OUT (C),B
site 01A9B   ; OUT (C),B
site 01A9D   ; OUT (C),B
site 01A9F   ; OUT (C),B
site 01AA1   ; OUT (C),B
site 01AA3   ; OUT (C),B
site 01AA5   ; OUT (C),B
site 01AA7   ; OUT (C),B
site 01AA9   ; OUT (C),B
site 01AAB   ; OUT (C),B
site 01AAD   ; OUT (C),B
site 01B01   ; OUT ($BE),A
site 01B05   ; OUTI
site 01B08   ; OUTI
site 01B0A   ; OUT ($BE),A
site 01B0D   ; OUT ($BE),A
site 01B11   ; OUTI
site 01B14   ; OUTI
site 01B16   ; OUT ($BE),A
site 01B19   ; OUT ($BE),A
site 01B1D   ; OUTI
site 01B20   ; OUTI
site 01B22   ; OUT ($BE),A
site 01B25   ; OUT ($BE),A
site 01B29   ; OUTI
site 01B2C   ; OUTI
site 01B2E   ; OUT ($BE),A
site 01B31   ; OUT ($BE),A
site 01B35   ; OUTI
site 01B38   ; OUTI
site 01B3A   ; OUT ($BE),A
site 01B3D   ; OUT ($BE),A
site 01B41   ; OUTI
site 01B44   ; OUTI
site 01B46   ; OUT ($BE),A
site 01B49   ; OUT ($BE),A
site 01B4D   ; OUTI
site 01B50   ; OUTI
site 01B52   ; OUT ($BE),A
site 01B55   ; OUT ($BE),A
site 01B59   ; OUTI
site 01B5C   ; OUTI
site 01B5E   ; OUT ($BE),A
site 01B61   ; OUT ($BE),A
site 01B65   ; OUTI
site 01B68   ; OUTI
site 01B6A   ; OUT ($BE),A
site 01B6D   ; OUT ($BE),A
site 01B71   ; OUTI
site 01B74   ; OUTI
site 01B76   ; OUT ($BE),A
site 01B79   ; OUT ($BE),A
site 01B7D   ; OUTI
site 01B80   ; OUTI
site 01B82   ; OUT ($BE),A
site 01B85   ; OUT ($BE),A
site 01B89   ; OUTI
site 01B8C   ; OUTI
site 01B8E   ; OUT ($BE),A
site 01B91   ; OUT ($BE),A
site 01B95   ; OUTI
site 01B98   ; OUTI
site 01B9A   ; OUT ($BE),A
site 01B9D   ; OUT ($BE),A
site 01BA1   ; OUTI
site 01BA4   ; OUTI
site 01BA6   ; OUT ($BE),A
site 01BA9   ; OUT ($BE),A
site 01BAD   ; OUTI
site 01BB0   ; OUTI
site 01BB2   ; OUT ($BE),A
site 01BB5   ; OUT ($BE),A
site 01BB9   ; OUTI
site 01BBC   ; OUTI
site 01BBE   ; OUT ($BE),A
site 01C49   ; OUT (C),A
site 01C4C   ; OUT (C),L
site 01C4F   ; OUT (C),H
site 01C52   ; OUT (C),A
site 01C55   ; OUT (C),A
site 01C58   ; OUT (C),L
site 01C5B   ; OUT (C),H
site 01C5E   ; OUT (C),A
site 01C61   ; OUT (C),A
site 01C64   ; OUT (C),L
site 01C67   ; OUT (C),H
site 01C6A   ; OUT (C),A
site 01C6D   ; OUT (C),A
site 01C70   ; OUT (C),L
site 01C73   ; OUT (C),H
site 01C76   ; OUT (C),A
site 01C95   ; OUT (C),B
site 01C97   ; OUT (C),B
site 01C99   ; OUT (C),B
site 01C9B   ; OUT (C),B
site 01C9D   ; OUT (C),B
site 01C9F   ; OUT (C),B
site 01CA1   ; OUT (C),B
site 01CA3   ; OUT (C),B
site 01CA5   ; OUT (C),B
site 01CA7   ; OUT (C),B
site 01CA9   ; OUT (C),B
site 01CAB   ; OUT (C),B
site 01CAD   ; OUT (C),B
site 01CAF   ; OUT (C),B
site 01CB1   ; OUT (C),B
site 01CB3   ; OUT (C),B
site 01CB5   ; OUT (C),B
site 01CB7   ; OUT (C),B
site 01CB9   ; OUT (C),B
site 01CBB   ; OUT (C),B
site 01CBD   ; OUT (C),B
site 01CBF   ; OUT (C),B
site 01CC1   ; OUT (C),B
site 01CC3   ; OUT (C),B
site 01CC5   ; OUT (C),B
site 01CC7   ; OUT (C),B
site 01CC9   ; OUT (C),B
site 01CCB   ; OUT (C),B
site 01CCD   ; OUT (C),B
site 01CCF   ; OUT (C),B
site 01CD1   ; OUT (C),B
site 01CD3   ; OUT (C),B
site 01CD5   ; OUT (C),B
site 01CD7   ; OUT (C),B
site 01CD9   ; OUT (C),B
site 01CDB   ; OUT (C),B
site 01CDD   ; OUT (C),B
site 01CDF   ; OUT (C),B
site 01CE1   ; OUT (C),B
site 01CE3   ; OUT (C),B
site 01CE5   ; OUT (C),B
site 01CE7   ; OUT (C),B
site 01CE9   ; OUT (C),B
site 01CEB   ; OUT (C),B
site 01CED   ; OUT (C),B
site 01CEF   ; OUT (C),B
site 01CF1   ; OUT (C),B
site 01CF3   ; OUT (C),B
site 01CF5   ; OUT (C),B
site 01CF7   ; OUT (C),B
site 01CF9   ; OUT (C),B
site 01CFB   ; OUT (C),B
site 01CFD   ; OUT (C),B
site 01CFF   ; OUT (C),B
site 01D01   ; OUT (C),B
site 01D03   ; OUT (C),B
site 01D05   ; OUT (C),B
site 01D07   ; OUT (C),B
site 01D09   ; OUT (C),B
site 01D0B   ; OUT (C),B
site 01EC5   ; OUT ($BE),A
site 01ECA   ; OUT ($BE),A
site 01ECE   ; OUT ($BE),A
site 01ED7   ; OUT ($BE),A
site 01EDC   ; OUT ($BE),A
site 01EE0   ; OUT ($BE),A
site 01EE9   ; OUT ($BE),A
site 01EEE   ; OUT ($BE),A
site 01EF2   ; OUT ($BE),A
site 01EFB   ; OUT ($BE),A
site 01F00   ; OUT ($BE),A
site 01F04   ; OUT ($BE),A
site 01F0D   ; OUT ($BE),A
site 01F12   ; OUT ($BE),A
site 01F16   ; OUT ($BE),A
site 01F1F   ; OUT ($BE),A
site 01F24   ; OUT ($BE),A
site 01F28   ; OUT ($BE),A
site 01F31   ; OUT ($BE),A
site 01F36   ; OUT ($BE),A
site 01F3A   ; OUT ($BE),A
site 01F43   ; OUT ($BE),A
site 01F48   ; OUT ($BE),A
site 01F4C   ; OUT ($BE),A
site 01F55   ; OUT ($BE),A
site 01F5A   ; OUT ($BE),A
site 01F5E   ; OUT ($BE),A
site 01F67   ; OUT ($BE),A
site 01F6C   ; OUT ($BE),A
site 01F70   ; OUT ($BE),A
site 01F79   ; OUT ($BE),A
site 01F7E   ; OUT ($BE),A
site 01F82   ; OUT ($BE),A
site 01F8B   ; OUT ($BE),A
site 01F90   ; OUT ($BE),A
site 01F94   ; OUT ($BE),A
site 01F9D   ; OUT ($BE),A
site 01FA2   ; OUT ($BE),A
site 01FA6   ; OUT ($BE),A
site 01FAF   ; OUT ($BE),A
site 01FB4   ; OUT ($BE),A
site 01FB8   ; OUT ($BE),A
site 01FC1   ; OUT ($BE),A
site 01FC6   ; OUT ($BE),A
site 01FCA   ; OUT ($BE),A
site 01FD3   ; OUT ($BE),A
site 01FD8   ; OUT ($BE),A
site 01FDC   ; OUT ($BE),A
site 021E7   ; OUT ($BE),A
site 021EE   ; OUT ($BE),A
site 021F2   ; OUT ($BE),A
site 021FC   ; OUT ($BE),A
site 02203   ; OUT ($BE),A
site 02207   ; OUT ($BE),A
site 02211   ; OUT ($BE),A
site 02218   ; OUT ($BE),A
site 0221C   ; OUT ($BE),A
site 02226   ; OUT ($BE),A
site 0222D   ; OUT ($BE),A
site 02231   ; OUT ($BE),A
site 0223B   ; OUT ($BE),A
site 02242   ; OUT ($BE),A
site 02246   ; OUT ($BE),A
site 02250   ; OUT ($BE),A
site 02257   ; OUT ($BE),A
site 0225B   ; OUT ($BE),A
site 02265   ; OUT ($BE),A
site 0226C   ; OUT ($BE),A
site 02270   ; OUT ($BE),A
site 0227A   ; OUT ($BE),A
site 02281   ; OUT ($BE),A
site 02285   ; OUT ($BE),A
site 0228F   ; OUT ($BE),A
site 02296   ; OUT ($BE),A
site 0229A   ; OUT ($BE),A
site 022A4   ; OUT ($BE),A
site 022AB   ; OUT ($BE),A
site 022AF   ; OUT ($BE),A
site 022B9   ; OUT ($BE),A
site 022C0   ; OUT ($BE),A
site 022C4   ; OUT ($BE),A
site 022CE   ; OUT ($BE),A
site 022D5   ; OUT ($BE),A
site 022D9   ; OUT ($BE),A
site 022E3   ; OUT ($BE),A
site 022EA   ; OUT ($BE),A
site 022EE   ; OUT ($BE),A
site 022F8   ; OUT ($BE),A
site 022FF   ; OUT ($BE),A
site 02303   ; OUT ($BE),A
site 0230D   ; OUT ($BE),A
site 02314   ; OUT ($BE),A
site 02318   ; OUT ($BE),A
site 02322   ; OUT ($BE),A
site 02329   ; OUT ($BE),A
site 0232D   ; OUT ($BE),A
site 02875   ; IN A,($DD)
site 02D24   ; IN A,($7E)
site 03024   ; IN A,($BF)
site 0303F   ; IN A,($DD)
site 030E9   ; OUT ($BF),A
site 030ED   ; OUT ($BF),A
site 030F1   ; OUT ($BF),A
site 030F5   ; OUT ($BF),A
site 030F9   ; OUT ($BF),A
site 030FD   ; OUT ($BF),A
site 03101   ; OUT ($BF),A
site 03105   ; OUT ($BF),A
site 03109   ; OUT ($BF),A
site 0310D   ; OUT ($BF),A
site 03111   ; OUT ($BF),A
site 03115   ; OUT ($BF),A
site 03119   ; OUT ($BF),A
site 0311D   ; OUT ($BF),A
site 03121   ; OUT ($BF),A
site 03125   ; OUT ($BF),A
site 03129   ; OUT ($BF),A
site 0312D   ; OUT ($BF),A
site 03131   ; OUT ($BF),A
site 03135   ; OUT ($BF),A
site 0313E   ; OUT ($BF),A
site 03142   ; OUT ($BF),A
site 0314C   ; OUT ($BE),A
site 0391F   ; OUT ($BF),A
site 03925   ; OUT ($BF),A
site 0392F   ; OUTI
site 03931   ; OUTI
site 03933   ; OUTI
site 03935   ; OUTI
site 03937   ; OUTI
site 03939   ; OUTI
site 0393B   ; OUTI
site 0393D   ; OUTI
site 0393F   ; OUTI
site 03941   ; OUTI
site 03943   ; OUTI
site 03945   ; OUTI
site 03947   ; OUTI
site 03949   ; OUTI
site 0394B   ; OUTI
site 0394D   ; OUTI
site 0394F   ; OUTI
site 03951   ; OUTI
site 03953   ; OUTI
site 03955   ; OUTI
site 03957   ; OUTI
site 03959   ; OUTI
site 0395B   ; OUTI
site 0395D   ; OUTI
site 0395F   ; OUTI
site 03961   ; OUTI
site 03963   ; OUTI
site 03965   ; OUTI
site 03967   ; OUTI
site 03969   ; OUTI
site 0396B   ; OUTI
site 0396D   ; OUTI
site 0396F   ; OUTI
site 03971   ; OUTI
site 03973   ; OUTI
site 03975   ; OUTI
site 03977   ; OUTI
site 03979   ; OUTI
site 0397B   ; OUTI
site 0397D   ; OUTI
site 0397F   ; OUTI
site 03981   ; OUTI
site 03983   ; OUTI
site 03985   ; OUTI
site 03987   ; OUTI
site 03989   ; OUTI
site 0398B   ; OUTI
site 0398D   ; OUTI
site 0398F   ; OUTI
site 03991   ; OUTI
site 03993   ; OUTI
site 03995   ; OUTI
site 03997   ; OUTI
site 03999   ; OUTI
site 0399B   ; OUTI
site 0399D   ; OUTI
site 0399F   ; OUTI
site 039A1   ; OUTI
site 039A3   ; OUTI
site 039A5   ; OUTI
site 039A7   ; OUTI
site 039A9   ; OUTI
site 039AB   ; OUTI
site 039AD   ; OUTI
site 039B0   ; IN A,($7E)
site 03B32   ; OUT ($BE),A
site 03B3D   ; OUT ($BF),A
site 03B43   ; OUT ($BF),A
site 03B4E   ; OUT ($BE),A
site 03B54   ; OUT ($BE),A
site 03B65   ; OUT ($BE),A
site 03B82   ; OUT ($BF),A
site 03B88   ; OUT ($BF),A
site 03BA3   ; IN A,($7E)
site 03BAA   ; IN A,($7E)
site 03BB1   ; IN A,($7E)
site 03BB8   ; IN A,($7E)
site 03BD7   ; OUT ($BF),A
site 03BDD   ; OUT ($BF),A
site 03BF3   ; IN A,($7E)
site 03BFA   ; IN A,($7E)
site 03C01   ; IN A,($7E)
site 03C08   ; IN A,($7E)
site 03C40   ; OUT ($BF),A
site 03C46   ; OUT ($BF),A
site 03C5E   ; IN A,($7E)
site 03C65   ; IN A,($7E)
site 03C6C   ; IN A,($7E)
site 03C73   ; IN A,($7E)
site 03C92   ; OUT ($BF),A
site 03C98   ; OUT ($BF),A
site 03CAE   ; IN A,($7E)
site 03CB5   ; IN A,($7E)
site 03CBC   ; IN A,($7E)
site 03DF3   ; OUT ($BF),A
site 03DF7   ; OUT ($BF),A
site 03DFB   ; OUT ($BF),A
site 03DFF   ; OUT ($BF),A
site 03E03   ; OUT ($BF),A
site 03E07   ; OUT ($BF),A
site 03E0B   ; OUT ($BF),A
site 03E0F   ; OUT ($BF),A
site 03E13   ; OUT ($BF),A
site 03E17   ; OUT ($BF),A
site 03E36   ; OUTI
site 03E4C   ; OUT ($BE),A
site 03E54   ; OUT ($BE),A
site 03E5E   ; OUT ($BE),A
site 03E68   ; OUT ($BE),A
site 03E7F   ; OUT ($BE),A
site 03E8A   ; OUT ($BE),A
site 03E8F   ; OUT ($BE),A
site 03E99   ; OUT ($BE),A
site 04586   ; OUT ($BF),A
site 0458A   ; OUT ($BF),A
site 0458E   ; OUT ($BF),A
site 04592   ; OUT ($BF),A
site 04596   ; OUT ($BF),A
site 0459A   ; OUT ($BF),A
site 046B7   ; OUT ($BF),A
site 046BB   ; OUT ($BF),A
site 046EC   ; IN A,($BF)
site 046F5   ; IN A,($BF)
site 046F7   ; IN A,($7E)
site 046F9   ; IN A,($7E)
site 0470E   ; OUT ($BF),A
site 04712   ; OUT ($BF),A
site 04717   ; IN A,($7E)
site 04728   ; IN A,($7E)
site 04740   ; OUT ($BF),A
site 04744   ; OUT ($BF),A
site 04749   ; IN A,($7E)
site 0476E   ; IN A,($7E)
site 047C2   ; IN A,($7E)
site 05354   ; OUT ($BF),A
site 0535C   ; OUT ($BF),A
otir 0537B   ; OUTI
site 053E7   ; OUT ($BF),A
site 053EC   ; OUT ($BF),A
site 05408   ; OUTI
site 0544B   ; OUT ($BF),A
site 05451   ; OUT ($BF),A
site 05463   ; OUTI
site 05498   ; OUT ($BF),A
site 054A3   ; OUT ($BF),A
site 054E6   ; OUTI
site 05658   ; OUTI
site 0565E   ; OUTI
site 05664   ; OUTI
site 0566A   ; OUTI
site 0567D   ; OUTI
site 05683   ; OUTI
site 05689   ; OUTI
site 0568F   ; OUTI
site 05718   ; OUT ($BF),A
site 0571D   ; OUT ($BF),A
site 05743   ; OUT ($BE),A
site 0579F   ; OUT ($BF),A
site 057A3   ; OUT ($BF),A
site 057B1   ; OUT ($BE),A
site 057DF   ; OUT ($BF),A
site 057E3   ; OUT ($BF),A
site 05823   ; OUT ($BF),A
site 05827   ; OUT ($BF),A
site 0582B   ; OUT ($BE),A
site 05831   ; OUT ($BF),A
site 05835   ; OUT ($BF),A
site 05939   ; IN A,($DC)
site 059A0   ; OUTI
site 059D0   ; OUT ($BE),A
site 059D8   ; OUT ($BE),A
site 05DBD   ; OUTI
site 05E39   ; OUT ($BF),A
site 05E3D   ; OUT ($BF),A
site 05E42   ; OUT ($BF),A
site 05E46   ; OUT ($BF),A
site 05FB9   ; OUT ($7F),A
site 05FBD   ; OUT ($7F),A
site 05FC1   ; OUT ($7F),A
site 05FC5   ; OUT ($7F),A
site 065E0   ; OUT ($BF),A
site 065E5   ; OUT ($BF),A
site 0687B   ; OUT ($BE),A
site 06882   ; OUT ($BE),A
site 06927   ; OUT ($BF),A
site 0692C   ; OUT ($BF),A
site 0696A   ; OUTI
site 06970   ; OUTI
site 06984   ; OUT ($BF),A
site 06989   ; OUT ($BF),A
site 069AE   ; OUTI
site 069B0   ; OUTI
site 069B2   ; OUTI
site 069B4   ; OUTI
site 069C2   ; OUTI
site 069C4   ; OUTI
site 069C6   ; OUTI
site 069C8   ; OUTI
site 069D6   ; OUTI
site 069D8   ; OUTI
site 069DA   ; OUTI
site 069DC   ; OUTI
site 069EA   ; OUTI
site 069EC   ; OUTI
site 069EE   ; OUTI
site 069F0   ; OUTI
site 069FE   ; OUTI
site 06A00   ; OUTI
site 06A02   ; OUTI
site 06A04   ; OUTI
site 06A12   ; OUTI
site 06A14   ; OUTI
site 06A16   ; OUTI
site 06A18   ; OUTI
site 06A26   ; OUTI
site 06A28   ; OUTI
site 06A2A   ; OUTI
site 06A2C   ; OUTI
site 06A3A   ; OUTI
site 06A3C   ; OUTI
site 06A3E   ; OUTI
site 06A40   ; OUTI
site 06A4E   ; OUTI
site 06A50   ; OUTI
site 06A52   ; OUTI
site 06A54   ; OUTI
site 06A62   ; OUTI
site 06A64   ; OUTI
site 06A66   ; OUTI
site 06A68   ; OUTI
site 06A76   ; OUTI
site 06A78   ; OUTI
site 06A7A   ; OUTI
site 06A7C   ; OUTI
site 06A8A   ; OUTI
site 06A8C   ; OUTI
site 06A8E   ; OUTI
site 06A90   ; OUTI
site 06A9E   ; OUTI
site 06AA0   ; OUTI
site 06AA2   ; OUTI
site 06AA4   ; OUTI
site 06AB2   ; OUTI
site 06AB4   ; OUTI
site 06AB6   ; OUTI
site 06AB8   ; OUTI
site 06AC6   ; OUTI
site 06AC8   ; OUTI
site 06ACA   ; OUTI
site 06ACC   ; OUTI
site 06ADA   ; OUTI
site 06ADC   ; OUTI
site 06ADE   ; OUTI
site 06AE0   ; OUTI
site 06AF1   ; OUTI
site 06AF8   ; OUTI
site 06B0F   ; OUTI
site 06B16   ; OUTI
site 06B1D   ; OUTI
site 06B24   ; OUTI
site 06B32   ; OUTI
site 06B39   ; OUTI
site 06B40   ; OUTI
site 06B47   ; OUTI
site 06B55   ; OUTI
site 06B5C   ; OUTI
site 06B63   ; OUTI
site 06B6A   ; OUTI
site 06B78   ; OUTI
site 06B7F   ; OUTI
site 06B86   ; OUTI
site 06B8D   ; OUTI
site 06B9B   ; OUTI
site 06BA2   ; OUTI
site 06BA9   ; OUTI
site 06BB0   ; OUTI
site 06BBE   ; OUTI
site 06BC5   ; OUTI
site 06BCC   ; OUTI
site 06BD3   ; OUTI
site 06BE1   ; OUTI
site 06BE8   ; OUTI
site 06BEF   ; OUTI
site 06BF6   ; OUTI
site 06C04   ; OUTI
site 06C0B   ; OUTI
site 06C12   ; OUTI
site 06C19   ; OUTI
site 06C27   ; OUTI
site 06C2E   ; OUTI
site 06C35   ; OUTI
site 06C3C   ; OUTI
site 06C4A   ; OUTI
site 06C51   ; OUTI
site 06C58   ; OUTI
site 06C5F   ; OUTI
site 06C6D   ; OUTI
site 06C74   ; OUTI
site 06C7B   ; OUTI
site 06C82   ; OUTI
site 06C90   ; OUTI
site 06C97   ; OUTI
site 06C9E   ; OUTI
site 06CA5   ; OUTI
site 06CB3   ; OUTI
site 06CBA   ; OUTI
site 06CC1   ; OUTI
site 06CC8   ; OUTI
site 06CD6   ; OUTI
site 06CDD   ; OUTI
site 06CE4   ; OUTI
site 06CEB   ; OUTI
site 06CF9   ; OUTI
site 06D00   ; OUTI
site 06D07   ; OUTI
site 06D0E   ; OUTI
site 06D1C   ; OUTI
site 06D23   ; OUTI
site 06D2A   ; OUTI
site 06D31   ; OUTI
site 06D86   ; OUT ($BF),A
site 06D8B   ; OUT ($BF),A
site 06D9F   ; OUT ($BE),A
site 06DA6   ; OUT ($BE),A
site 06DAE   ; OUT ($BF),A
site 06DB3   ; OUT ($BF),A
site 06DBC   ; OUT ($BE),A
site 06DC3   ; OUT ($BE),A
site 072E7   ; OUT ($BF),A
site 072EA   ; OUT ($BF),A
site 07312   ; OUT ($BE),A
site 07319   ; OUT ($BF),A
site 0731C   ; OUT ($BF),A
site 0732B   ; OUT ($BE),A
site 07369   ; OUT ($BE),A
site 07370   ; OUT ($BF),A
site 07373   ; OUT ($BF),A
site 073BA   ; OUT ($BF),A
site 073BD   ; OUT ($BF),A
otir 073D5   ; OUTI
site 073DB   ; OUT ($BE),A
site 073E2   ; OUT ($BF),A
site 073E5   ; OUT ($BF),A
site 073EE   ; OUTI
site 073F6   ; OUT ($BE),A
site 0740E   ; OUTI
site 0741A   ; OUTD
site 07421   ; OUT ($BE),A
site 07428   ; OUT ($BF),A
site 0742B   ; OUT ($BF),A
site 0743D   ; OUTI
site 0744A   ; OUTI
site 07450   ; OUTD
site 0758E   ; OUT ($BF),A
site 07592   ; OUT ($BF),A
site 07596   ; OUT ($BF),A
site 0759A   ; OUT ($BF),A
site 075A1   ; IN A,($BF)
site 075B0   ; IN A,($7E)
site 0F851   ; OUTI
site 0F859   ; OUT ($BE),A
site 0F865   ; OUTI
site 0F988   ; IN A,($BF)
site 0F98A   ; IN A,($BF)
site 0F996   ; IN A,($BF)
site 0FB1B   ; OUT ($BF),A
site 0FB1F   ; OUT ($BF),A
site 0FB23   ; OUT ($BF),A
site 0FB27   ; OUT ($BF),A
site 0FBED   ; OUT ($BF),A
site 0FBF1   ; OUT ($BF),A
site 0FBF5   ; OUT ($BF),A
site 0FBF9   ; OUT ($BF),A
site 0FD50   ; OUTI
site 0FD60   ; OUT ($BF),A
site 0FD68   ; OUT ($BF),A
otir 0FD71   ; OUTI
site 381DE   ; OUT ($BE),A
site 38283   ; OUT ($BE),A
site 38298   ; OUT ($BE),A
site 382A7   ; OUTI
site 382B3   ; OUT ($BE),A
site 4EBE2   ; OUTI
site 4EC05   ; OUTI
site 5A8FD   ; OUTI
site 5E182   ; OUT ($7F),A
site 5E186   ; OUT ($7F),A
site 5E193   ; OUT ($7F),A
site 5E197   ; OUT ($7F),A
site 5E1C8   ; OUT ($7F),A
site 5E1DF   ; OUT ($7F),A
site 5E1F3   ; OUT ($7F),A
site 5E202   ; OUT ($7F),A
site 5E219   ; OUT ($7F),A
site 5E22D   ; OUT ($7F),A
site 5E25A   ; OUT ($7F),A
site 5E26D   ; OUT ($7F),A
site 5E284   ; OUT ($7F),A
site 5E28A   ; OUT ($7F),A
site 5E2AE   ; OUT ($7F),A
site 5E2C5   ; OUT ($7F),A
site 5E2D9   ; OUT ($7F),A
site 5E336   ; OUT ($7F),A
site 5E537   ; OUT ($7F),A
site 5E53C   ; OUT ($7F),A
site 5E550   ; OUT ($7F),A
site 5E563   ; OUT ($7F),A
site 5E56F   ; OUT ($7F),A
site 5E582   ; OUT ($7F),A
site 5FE3B   ; OUT ($BE),A
site 5FE43   ; OUT ($BE),A
site 5FE47   ; OUT ($BE),A
site 5FE4B   ; OUT ($BE),A
site 5FE51   ; OUT ($BE),A
site 5FE59   ; OUT ($BE),A
site 5FE5D   ; OUT ($BE),A
site 5FE61   ; OUT ($BE),A
site 5FE67   ; OUT ($BE),A
site 5FE6F   ; OUT ($BE),A
site 5FE73   ; OUT ($BE),A
site 5FE77   ; OUT ($BE),A
site 5FE7D   ; OUT ($BE),A
site 5FE85   ; OUT ($BE),A
site 5FE89   ; OUT ($BE),A
site 5FE8D   ; OUT ($BE),A
site 5FE93   ; OUT ($BE),A
site 5FE9B   ; OUT ($BE),A
site 5FE9F   ; OUT ($BE),A
site 5FEA3   ; OUT ($BE),A
site 5FEA9   ; OUT ($BE),A
site 5FEB1   ; OUT ($BE),A
site 5FEB5   ; OUT ($BE),A
site 5FEB9   ; OUT ($BE),A
site 5FEBF   ; OUT ($BE),A
site 5FEC7   ; OUT ($BE),A
site 5FECB   ; OUT ($BE),A
site 5FECF   ; OUT ($BE),A
site 5FED5   ; OUT ($BE),A
site 5FEDD   ; OUT ($BE),A
site 5FEE1   ; OUT ($BE),A
site 5FEE5   ; OUT ($BE),A
site 78024   ; IN A,($BF)
site 78073   ; OUT ($BF),A
site 78079   ; OUT ($BF),A
site 78080   ; OUTI
site 780C3   ; IN A,($DC)
site 780D3   ; OUT ($BF),A
site 780D7   ; OUT ($BF),A
site 780DD   ; OUT ($BE),A
site 782E2   ; OUT ($BF),A
site 782E7   ; OUT ($BF),A
site 782ED   ; OUT ($BF),A
site 782F4   ; OUT ($BF),A
site 782FA   ; OUT ($BF),A
site 78301   ; OUT ($BF),A
site 78312   ; OUTI
site 78323   ; OUT (C),B
site 78509   ; OUT ($BF),A
site 78510   ; OUT ($BF),A
site 785BC   ; OUT (C),D
site 785C2   ; OUT (C),E
site 785C8   ; OUT (C),H
site 785CE   ; OUT (C),L
site 78656   ; OUT ($BE),A
site 7865D   ; OUT ($BE),A
site 78904   ; OUT ($BF),A
site 7890A   ; OUT ($BF),A
site 78910   ; OUT (C),A
site 78917   ; OUT (C),A
site 78D82   ; OUT ($BF),A
site 78D88   ; OUT ($BF),A
site 78D90   ; OUT ($BE),A
site 78D96   ; OUT ($BE),A
mapst 00006   ; LD ($FFFC),A
mapst 0000B   ; LD ($FFFD),A
mapst 00010   ; LD ($FFFE),A
mapst 00015   ; LD ($FFFF),A
mapst 00043   ; LD ($FFFE),A
mapst 02705   ; LD ($FFFF),A
maphl 0281E   # LD (HL),$04, HL = $FFFF
mapst 02870   ; LD ($FFFF),A
mapst 028A5   ; LD ($FFFF),A
mapst 02CCE   ; LD ($FFFF),A
mapst 02D0D   ; LD ($FFFF),A
mapst 02F0C   ; LD ($FFFF),A
mapst 02F38   ; LD ($FFFF),A
mapst 02FB7   ; LD ($FFFF),A
mapst 02FFA   ; LD ($FFFE),A
mapst 0300D   ; LD ($FFFE),A
mapst 0305F   ; LD ($FFFC),A
mapst 03064   ; LD ($FFFD),A
mapst 03069   ; LD ($FFFE),A
mapst 0306E   ; LD ($FFFF),A
mapst 0308E   ; LD ($FFFC),A
mapst 03091   ; LD ($FFFD),A
mapst 03096   ; LD ($FFFE),A
mapst 0309B   ; LD ($FFFF),A
mapst 030D1   ; LD ($FFFF),A
mapst 0316E   ; LD ($FFFF),A
mapst 031E7   ; LD ($FFFF),A
mapst 0320C   ; LD ($FFFF),A
mapst 03224   ; LD ($FFFF),A
mapst 03242   ; LD ($FFFF),A
mapst 036EA   ; LD ($FFFF),A
mapst 03705   ; LD ($FFFF),A
mapst 037D6   ; LD ($FFFF),A
mapst 0383D   ; LD ($FFFF),A
mapst 038E8   ; LD ($FFFE),A
mapst 03A4E   ; LD ($FFFE),A
mapst 03A6A   ; LD ($FFFF),A
mapst 03AC8   ; LD ($FFFF),A
mapst 03AEA   ; LD ($FFFF),A
mapst 03B18   ; LD ($FFFF),A
mapst 03DEE   ; LD ($FFFE),A
mapst 03E1C   ; LD ($FFFF),A
mapst 03E6B   ; LD ($FFFE),A
mapst 042FF   ; LD ($FFFF),A
mapst 04319   ; LD ($FFFF),A
mapst 04492   ; LD ($FFFF),A
mapst 044C6   ; LD ($FFFF),A
mapst 0451F   ; LD ($FFFF),A
mapst 04532   ; LD ($FFFF),A
mapst 04549   ; LD ($FFFF),A
mapst 04551   ; LD ($FFFF),A
mapst 0459E   ; LD ($FFFF),A
mapst 045DE   ; LD ($FFFF),A
mapst 045F3   ; LD ($FFFF),A
mapst 04658   ; LD ($FFFF),A
mapst 046A2   ; LD ($FFFF),A
mapst 04780   ; LD ($FFFF),A
mapst 047AA   ; LD ($FFFF),A
mapst 04B05   ; LD ($FFFF),A
mapst 04B10   ; LD ($FFFF),A
mapst 04B1B   ; LD ($FFFF),A
mapst 04B26   ; LD ($FFFF),A
maphl 04E2D   # LD (HL),$0E, HL = $FFFF
mapst 04E4D   ; LD ($FFFF),A
mapst 04E52   ; LD ($FFFF),A
maphl 04E5F   # LD (HL),$0E, HL = $FFFF
maphl 04E71   # LD (HL),$0E, HL = $FFFF
maphl 04E88   # LD (HL),$0E, HL = $FFFF
mapst 04FEF   ; LD ($FFFF),A
mapst 05019   ; LD ($FFFF),A
mapst 05088   ; LD ($FFFF),A
mapst 050B5   ; LD ($FFFF),A
mapst 050F4   ; LD ($FFFF),A
mapst 051A0   ; LD ($FFFF),A
mapst 051B0   ; LD ($FFFF),A
mapst 0523F   ; LD ($FFFF),A
mapst 05401   ; LD ($FFFF),A
mapst 054D6   ; LD ($FFFF),A
mapst 054DB   ; LD ($FFFF),A
mapst 05517   ; LD ($FFFF),A
mapst 0598E   ; LD ($FFFF),A
mapst 059AA   ; LD ($FFFF),A
mapst 05D92   ; LD ($FFFF),A
mapst 05DDD   ; LD ($FFFF),A
mapst 061FD   ; LD ($FFFF),A
mapst 06263   ; LD ($FFFF),A
mapst 0688D   ; LD ($FFFF),A
mapst 068B4   ; LD ($FFFF),A
mapst 0715D   ; LD ($FFFF),A
mapst 0716A   ; LD ($FFFF),A
maphl 075C2   # LD (HL),$0D, HL = $FFFF
mapst 07603   ; LD ($FFFF),A
mapst 076B5   ; LD ($FFFF),A
mapst 78056   ; LD ($FFFF),A
mapst 780E4   ; LD ($FFFF),A
mapst 786DF   ; LD ($FFFF),A
mapst 786ED   ; LD ($FFFF),A
mapst 786FB   ; LD ($FFFF),A
mapst 7872B   ; LD ($FFFF),A
mapst 787C1   ; LD ($FFFF),A
mapst 787CF   ; LD ($FFFF),A
mapst 78864   ; LD ($FFFF),A
mapst 78872   ; LD ($FFFF),A
mapst 78880   ; LD ($FFFF),A
mapst 78D58   ; LD ($FFFF),A
mapst 01AFA   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 020E2   # LD ($FFFF),A; after LD A,($C40C); 32 bytes of valid code before it
mapst 05D77   # LD ($FFFF),A; after LD A,($C470); 32 bytes of valid code before it
mapst 05D87   # LD ($FFFF),A; after POP AF; 32 bytes of valid code before it
mapst 06151   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 06F30   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 785EA   # LD ($FFFF),A; after LD A,$18; 32 bytes of valid code before it
mapst 78626   # LD ($FFFF),A; after LD A,$18; 32 bytes of valid code before it
mapst 78814   # LD ($FFFF),A; after LD A,$1D; 32 bytes of valid code before it
mapst 78822   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78931   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 7893F   # LD ($FFFF),A; after LD A,$1B; 32 bytes of valid code before it
mapst 7899F   # LD ($FFFF),A; after LD A,$1C; JP/CALL target from $7B24F; 32 bytes of valid code before it
mapst 789AD   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78A0D   # LD ($FFFF),A; after LD A,$1D; 32 bytes of valid code before it
mapst 78A1B   # LD ($FFFF),A; after LD A,$1B; 32 bytes of valid code before it
mapst 78A7B   # LD ($FFFF),A; after LD A,$1A; 32 bytes of valid code before it
mapst 78A89   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 78A97   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78B45   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 78B53   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 78B61   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78B7B   # LD ($FFFF),A; after LD A,$1B; 32 bytes of valid code before it
mapst 78BEF   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78C1F   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 78C2D   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78C3B   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78C49   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78C9B   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78ED9   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 78EE7   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 78EF5   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 78F06   # LD ($FFFF),A; after LD A,$18; 32 bytes of valid code before it
mapst 78FBD   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 78FCB   # LD ($FFFF),A; after LD A,$18; 32 bytes of valid code before it
mapst 7901F   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 7902D   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 7903B   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 79049   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 79057   # LD ($FFFF),A; after LD A,$18; 32 bytes of valid code before it
mapst 79065   # LD ($FFFF),A; after LD A,$19; 32 bytes of valid code before it
mapst 79138   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 79146   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 79154   # LD ($FFFF),A; after LD A,$18; 32 bytes of valid code before it
mapst 79190   # LD ($FFFF),A; after LD A,$1B; 32 bytes of valid code before it
mapst 7924F   # LD ($FFFF),A; after LD A,(IX+$00); 32 bytes of valid code before it
site 00C00   ; OUTD
site 00C02   ; OUTD
site 00C04   ; OUTD
site 00C06   ; OUTD
site 00C08   ; OUTD
site 00C0A   ; OUTD
site 00C0C   ; OUTD
site 00C0E   ; OUTD
site 00C10   ; OUTD
site 00C12   ; OUTD
site 00C14   ; OUTD
site 00C16   ; OUTD
site 00C18   ; OUTD
site 00C1A   ; OUTD
site 00C1C   ; OUTD
site 00C1E   ; OUTD
site 00C20   ; OUTD
site 00C22   ; OUTD
site 00C24   ; OUTD
site 00C26   ; OUTD
site 00C28   ; OUTD
site 00C2A   ; OUTD
site 00C2C   ; OUTD
site 00C2E   ; OUTD
site 00C30   ; OUTD
site 00C32   ; OUTD
site 00C34   ; OUTD
site 00C36   ; OUTD
site 00C38   ; OUTD
site 00C3A   ; OUTD
site 00C3C   ; OUTD
site 00C3E   ; OUTD
site 00C40   ; OUTD
site 00C42   ; OUTD
site 00C44   ; OUTD
site 00C46   ; OUTD
site 00C48   ; OUTD
site 00C4A   ; OUTD
site 00C4C   ; OUTD
site 00C4E   ; OUTD
site 00C50   ; OUTD
site 00C52   ; OUTD
site 00C54   ; OUTD
site 00C56   ; OUTD
site 00C58   ; OUTD
site 00C5A   ; OUTD
site 00C5C   ; OUTD
site 00C5E   ; OUTD
site 00C60   ; OUTD
site 00C62   ; OUTD
site 00C64   ; OUTD
site 00C66   ; OUTD
site 00C68   ; OUTD
site 00C6A   ; OUTD
site 00C6C   ; OUTD
site 00C6E   ; OUTD
site 00C70   ; OUTD
site 00C72   ; OUTD
site 00C74   ; OUTD
site 00C76   ; OUTD
site 00C78   ; OUTD
site 00C7A   ; OUTD
site 00C7C   ; OUTD
site 00C7E   ; OUTD
site 00C80   ; OUTD
site 00C82   ; OUTD
site 00C84   ; OUTD
site 00C86   ; OUTD
site 00C88   ; OUTD
site 00C8A   ; OUTD
site 00C8C   ; OUTD
site 00C8E   ; OUTD
site 00C90   ; OUTD
site 00C92   ; OUTD
site 00C94   ; OUTD
site 00C96   ; OUTD
site 00C98   ; OUTD
site 00C9A   ; OUTD
site 00C9C   ; OUTD
site 00C9E   ; OUTD
site 00CA0   ; OUTD
site 00CA2   ; OUTD
site 00CA4   ; OUTD
site 00CA6   ; OUTD
site 00CA8   ; OUTD
site 00CAA   ; OUTD
site 00CAC   ; OUTD
site 00CAE   ; OUTD
site 00CB0   ; OUTD
site 00CB2   ; OUTD
site 00CB4   ; OUTD
site 00CB6   ; OUTD
site 00CB8   ; OUTD
site 00CBA   ; OUTD
site 00CBC   ; OUTD
site 00CBE   ; OUTD
site 00CC0   ; OUTD
site 00CC2   ; OUTD
site 00CC4   ; OUTD
site 00CC6   ; OUTD
site 00CC8   ; OUTD
site 00CCA   ; OUTD
site 00CCC   ; OUTD
site 00CCE   ; OUTD
site 00CD0   ; OUTD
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
site 01580   ; OUTD
site 01582   ; OUT
site 01586   ; OUTD
site 01588   ; OUT
site 0158C   ; OUTD
site 0158E   ; OUT
site 01592   ; OUTD
site 01594   ; OUT
site 01598   ; OUTD
site 0159A   ; OUT
site 0159E   ; OUTD
site 015A0   ; OUT
site 015A4   ; OUTD
site 015A6   ; OUT
site 015AA   ; OUTD
site 015AC   ; OUT
site 015B0   ; OUTD
site 015B2   ; OUT
site 015B6   ; OUTD
site 015B8   ; OUT
site 015BC   ; OUTD
site 015BE   ; OUT
site 015C2   ; OUTD
site 015C4   ; OUT
site 015C8   ; OUTD
site 015CA   ; OUT
site 015CE   ; OUTD
site 015D0   ; OUT
site 015D4   ; OUTD
site 015D6   ; OUT
site 015DA   ; OUTD
site 015DC   ; OUT
site 015E0   ; OUTD
site 015E2   ; OUT
site 015E6   ; OUTD
site 015E8   ; OUT
site 015EC   ; OUTD
site 015EE   ; OUT
site 015F2   ; OUTD
site 015F4   ; OUT
site 015F8   ; OUTD
site 015FA   ; OUT
site 015FE   ; OUTD
site 01600   ; OUT
site 01604   ; OUTD
site 01606   ; OUT
site 0160A   ; OUTD
site 0160C   ; OUT
site 01610   ; OUTD
site 01612   ; OUT
site 01616   ; OUTD
site 01618   ; OUT
site 0161C   ; OUTD
site 0161E   ; OUT
site 01622   ; OUTD
site 01624   ; OUT
site 01628   ; OUTD
site 0162A   ; OUT
site 0162E   ; OUTD
site 01630   ; OUT
site 01634   ; OUTD
site 01636   ; OUT
site 0163A   ; OUTD
site 0163C   ; OUT
site 01640   ; OUTD
site 01642   ; OUT
site 01646   ; OUTD
site 01648   ; OUT
site 0164C   ; OUTD
site 0164E   ; OUT
site 01652   ; OUTD
site 01654   ; OUT
site 01658   ; OUTD
site 0165A   ; OUT
site 0165E   ; OUTD
site 01660   ; OUT
site 01664   ; OUTD
site 01666   ; OUT
site 0166A   ; OUTD
site 0166C   ; OUT
site 01670   ; OUTD
site 01672   ; OUT
site 019BF   ; OUT
site 019C1   ; OUT
site 019C3   ; OUT
site 019C5   ; OUT
site 019C7   ; OUT
site 019C9   ; OUT
site 019CB   ; OUT
site 019CD   ; OUT
site 01A2F   ; OUT
site 01A31   ; OUT
site 01C01   ; OUT
site 01C04   ; OUT
site 01C07   ; OUT
site 01C0A   ; OUT
site 01C0D   ; OUT
site 01C10   ; OUT
site 01C13   ; OUT
site 01C16   ; OUT
site 01C19   ; OUT
site 01C1C   ; OUT
site 01C1F   ; OUT
site 01C22   ; OUT
site 01C25   ; OUT
site 01C28   ; OUT
site 01C2B   ; OUT
site 01C2E   ; OUT
site 01C31   ; OUT
site 01C34   ; OUT
site 01C37   ; OUT
site 01C3A   ; OUT
site 01C3D   ; OUT
site 01C40   ; OUT
site 01C43   ; OUT
site 01C46   ; OUT
site 01C8D   ; OUT
site 01C8F   ; OUT
site 01C91   ; OUT
site 01C93   ; OUT
site 023AD   ; OUT
site 023B4   ; OUT
site 023BB   ; OUT
site 023C2   ; OUT
site 024FB   ; OUTI
site 02548   ; OUT
site 02553   ; OUT
site 0255E   ; OUT
site 02569   ; OUT
site 02578   ; OUT
site 02583   ; OUT
site 0258E   ; OUT
site 02599   ; OUT
site 025A8   ; OUT
site 025B3   ; OUT
site 025BE   ; OUT
site 025C9   ; OUT
site 025D8   ; OUT
site 025E3   ; OUT
site 025EE   ; OUT
site 025F9   ; OUT
site 02939   ; OUTI
site 0293F   ; OUT
site 054F2   ; OUT
site 054FA   ; OUTI
site 05500   ; OUTI
site 05506   ; OUTI
otir 05E4D   ; OUTI
site 060E4   ; OUT
site 060E8   ; OUT
site 060F6   ; OUT
site 06106   ; OUT
site 0610A   ; OUT
site 0610E   ; OUT
site 06112   ; OUT
site 06116   ; OUT
site 0612B   ; OUT
site 0612F   ; OUT
site 06136   ; OUT
site 0613B   ; OUT
site 06140   ; OUT
site 06145   ; OUT
site 0619F   ; OUT
site 061A4   ; OUT
site 061AF   ; OUTI
site 061B5   ; OUT
site 061BA   ; OUT
site 061C5   ; OUTI
site 06660   ; OUT
site 06667   ; OUT
site 0666E   ; OUT
site 06672   ; OUT
site 06676   ; OUT
site 06685   ; OUT
site 0668C   ; OUT
site 06698   ; OUT
site 066AB   ; OUT
site 066AF   ; OUT
site 066EB   ; OUT
site 066EF   ; OUT
site 066F3   ; OUT
site 066F7   ; OUT
site 0670C   ; OUT
site 071D9   ; OUT
site 071E0   ; OUT
site 071FD   ; OUTI
site 07201   ; OUTI
site 07205   ; OUTI
site 07209   ; OUTI
site 07210   ; OUTI
site 07214   ; OUTI
site 07218   ; OUTI
site 0721C   ; OUTI
site 07220   ; OUTI
site 07224   ; OUTI
site 07228   ; OUTI
site 0722C   ; OUTI
site 07230   ; OUTI
site 07234   ; OUTI
site 07238   ; OUTI
site 0723C   ; OUTI
site 07240   ; OUTI
site 07244   ; OUTI
site 07248   ; OUTI
site 0724C   ; OUTI
site 07250   ; OUTI
site 07254   ; OUTI
site 07258   ; OUTI
site 0725C   ; OUTI
site 07260   ; OUTI
site 07264   ; OUTI
site 07268   ; OUTI
site 0726C   ; OUTI
site 07270   ; OUTI
site 07274   ; OUTI
site 07278   ; OUTI
site 0727C   ; OUTI
site 07280   ; OUTI
site 07284   ; OUTI
site 07288   ; OUTI
site 0728C   ; OUTI
site 0729E   ; OUTI
site 072A2   ; OUTI
site 072A6   ; OUTI
site 072AA   ; OUTI
otir 0FD7E   ; OUTI
site 0FD89   ; OUT
site 0FD91   ; OUT
otir 0FD9A   ; OUTI
site 381C7   ; OUTI
site 38217   ; OUTI
site 382BA   ; OUTD
site 382C0   ; OUT
site 382C4   ; OUT
site 382C8   ; OUT
site 382CC   ; OUT
site 382DF   ; OUT
site 382E4   ; OUT
site 382EA   ; OUT
site 382EF   ; OUT
site 38305   ; OUT
site 3830C   ; OUT
site 3836B   ; OUT
site 38372   ; OUT
site 38378   ; OUT
site 3837F   ; OUT
site 38392   ; OUT
site 38396   ; OUT
site 3839A   ; OUT
site 3839E   ; OUT
site 383A2   ; OUT
site 383A6   ; OUT
site 383AA   ; OUT
site 383AE   ; OUT
site 383B2   ; OUT
site 383C4   ; OUT
site 383C8   ; OUT
site 383CC   ; OUT
site 383D0   ; OUT
site 383D4   ; OUT
site 383D8   ; OUT
site 383DC   ; OUT
site 383E0   ; OUT
site 383E4   ; OUT
site 383E8   ; OUT
site 383FD   ; OUT
site 38401   ; OUT
site 38409   ; OUT
site 384C8   ; OUT
site 384CC   ; OUT
site 384D0   ; OUT
site 384D4   ; OUT
site 384D8   ; OUT
site 384DC   ; OUT
site 384E0   ; OUT
site 384E4   ; OUT
site 384E8   ; OUT
site 384EC   ; OUT
site 5E4BE   ; IN A,($BF)
site 5E4C0   ; IN A,($C1)
site 78601   ; OUT
site 78606   ; OUT
site 78613   ; OUT
site 7861A   ; OUT
site 78B23   ; OUT
site 78B29   ; OUT
site 78B2E   ; OUT
site 78B35   ; OUT
site 78CC9   ; OUT
site 78CCD   ; OUT
site 78CD4   ; OUT
site 78F56   ; OUT
site 78F5A   ; OUT
site 78F6A   ; OUT
site 78F71   ; OUT
site 78F75   ; OUT
site 78F97   ; OUT
site 78FA5   ; OUT
site 78FAC   ; OUT
site 791D9   ; OUT
site 791DD   ; OUT
site 791ED   ; OUT
site 791F2   ; OUT
site 791F6   ; OUT
site 7923D   ; OUT
site 79249   ; OUT
site 79265   ; OUTI
site 79274   ; OUT
site 79278   ; OUT
site 79283   ; OUT
site 7928E   ; OUT
site 79293   ; OUT
site 79297   ; OUT
site 792AA   ; OUT
site 792B1   ; OUT
mapst 02932   ; LD ($FFFF),A
mapst 058B4   ; LD ($FFFF),A
mapst 06F12   ; LD ($FFFF),A
maphl 06F08   ; LD (HL),$04, HL = $FFFF
# $1EBE-$1FDD: 16 rows of a tile, each three bytes looked up through the table at D and a zero,
# entered at a row start by JP (IY). Each row start becomes a far call that writes the rows
# left with one OTIR, then a jump to the block's end ($1FDE).
asm 01EBE 7        ; row 0: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01ED0 7        ; row 1: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01EE2 7        ; row 2: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01EF4 7        ; row 3: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01F06 7        ; row 4: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01F18 7        ; row 5: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01F2A 7        ; row 6: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01F3C 7        ; row 7: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01F4E 7        ; row 8: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01F60 7        ; row 9: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01F72 7        ; row 10: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01F84 7        ; row 11: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01F96 7        ; row 12: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01FA8 7        ; row 13: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01FBA 7        ; row 14: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
asm 01FCC 7        ; row 15: LD E,(HL) : LD A,(DE) : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk, ent_blk
    jp $1fde
endasm
# $21DF-$232E: 16 rows of a tile, each three bytes looked up through the table at D and their
# OR, entered at a row start by JP (IY). Each row start becomes a far call that writes the rows
# left with one OTIR, then a jump to the block's end ($232F).
asm 021DF 7        ; row 0: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 021F4 7        ; row 1: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 02209 7        ; row 2: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 0221E 7        ; row 3: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 02233 7        ; row 4: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 02248 7        ; row 5: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 0225D 7        ; row 6: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 02272 7        ; row 7: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 02287 7        ; row 8: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 0229C 7        ; row 9: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 022B1 7        ; row 10: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 022C6 7        ; row 11: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 022DB 7        ; row 12: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 022F0 7        ; row 13: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 02305 7        ; row 14: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
asm 0231A 7        ; row 15: LD E,(HL) : LD A,(DE) : LD C,A : OUT ($BE),A : INC HL : LD E,(HL)
    rst $00
    db far_io, pg_blk2, ent_blk2
    jp $232f
endasm
# The intro, title and high score sequence (bank 30 in slot 1, entered through $4000) counts
# frames with HALT. Each HALT becomes the runtime's halt (inline code halt_io), which ends only
# on the game's own interrupt: a far call into page 0 where the HALT and the instructions after
# it do not leave room for the 2-byte form.
eihalt 783C3       ; EI : HALT, the key wait with a time-out at $43C3
asm 7926D 4        ; JP NZ,$5262 : HALT. $5271 is called, so the far call cannot cover it
    db $20, -13 & $ff          ; JR NZ,$5262
    rst $00
    db halt_io
endasm
asm 054CB 7        ; LD HL,$FFFF : LD A,(HL) : PUSH AF : LD (HL),$17. The bank number is over 15,
    rst $00            ; so the maphl form cannot take it: the entry reads the bank and maps bank $17
    db far_io, pg_map17, ent_map17
    push af
endasm
asm 031C3 6        ; DEC HL : LD A,L : OR H : JR NZ,$31C3 : RET, a delay of HL x 26 T-states
    rst $00
    db far_io, pg_delay, ent_delay
    ret
endasm
asm 78194 4        ; HALT x4, then CALL $41DF (fade step)
    rst $00
    db far_io, pg_h4, ent_h4
endasm
asm 781AA 4        ; HALT x4, then CALL $41DF
    rst $00
    db far_io, pg_h4, ent_h4
endasm
asm 78181 4        ; HALT : CALL $4274
    rst $00
    db far_io, pg_hc4274, ent_hc4274
endasm
asm 781C0 4        ; HALT : CALL $4212
    rst $00
    db far_io, pg_hc4212, ent_hc4212
endasm
asm 781D3 4        ; HALT : CALL $4203
    rst $00
    db far_io, pg_hc4203, ent_hc4203
endasm
asm 78774 4        ; HALT : CALL $4780
    rst $00
    db far_io, pg_hc4780, ent_hc4780
endasm
asm 78796 4        ; HALT : CALL $47A2
    rst $00
    db far_io, pg_hc47a2, ent_hc47a2
endasm
asm 787B4 5        ; LD B,$00 : HALT : DJNZ $47B6
    rst $00
    db far_io, pg_hb00, ent_hb00
endasm
asm 78AFF 5        ; LD B,$04 : HALT : DJNZ $4B01
    rst $00
    db far_io, pg_hb04, ent_hb04
endasm
asm 78CD6 5        ; LD B,$0F : HALT : DJNZ $4CD8
    rst $00
    db far_io, pg_hb0f, ent_hb0f
endasm
asm 790E0 5        ; LD B,$32 : HALT : DJNZ $50E2
    rst $00
    db far_io, pg_hb32, ent_hb32
endasm
asm 79119 5        ; LD B,$05 : HALT : DJNZ $511B
    rst $00
    db far_io, pg_hb05, ent_hb05
endasm
asm 788C5 4        ; HALT : DEC BC : LD A,B : OR C ($48D5 jumps back here)
    rst $00
    db far_io, pg_hdecbc, ent_hdecbc
endasm
asm 78BCE 5        ; HALT : RES 0,(IY+$00)
    rst $00
    db far_io, pg_hres, ent_hres
endasm
asm 78C07 4        ; HALT : PUSH BC : LD A,$9C ($4C12 DJNZ comes back here)
    rst $00
    db far_io, pg_hpush9c, ent_hpush9c
endasm
asm 78C71 4        ; HALT : LD DE,$6838
    rst $00
    db far_io, pg_hde, ent_hde
endasm
asm 78D7C 4        ; HALT : LD (IY+$02),B
    rst $00
    db far_io, pg_hiy2, ent_hiy2
endasm
asm 78F52 4        ; HALT : DI : LD A,$00
    rst $00
    db far_io, pg_hdi, ent_hdi
endasm
asm 791D5 4        ; HALT : DI : LD A,$00 ($5205 jumps back here)
    rst $00
    db far_io, pg_hdi, ent_hdi
endasm
asm 78F87 4        ; CALL $4FA1 : HALT
    rst $00
    db far_io, pg_hc4fa1, ent_hc4fa1
endasm
asm 79221 4        ; HALT : CALL $40CA ($5226 DJNZ comes back here)
    rst $00
    db far_io, pg_hc40ca, ent_hc40ca
endasm
page 0 blk blk2 map17 delay h4 hc4274 hc4212 hc4203 hc4780 hc47a2 hb00 hb04 hb0f hb32 hb05 hdecbc hres hpush9c hde hiy2 hdi hc4fa1 hc40ca
; The HALTs of the bank 30 sequence, each with the instructions its far call covers. The
; entries run on the game's stack with the game's interrupt state (interrupts on at every
; site); the calls go to bank 30 routines in slot 1 that touch only RAM and the VDP ports.
; $1EBE-$1FDD, the game's tile rows: from the row the far call came from (its return address,
; row start + 4) to row 15, each row three bytes A = (D * 256 + (HL)), HL + 1, and a zero.
; The bytes go to the VDP data port with one OTIR. Leaves HL, E, A = 0 and the flags of XOR A
; as the game's rows do; B, C and D as they were.
blk:
    ld (bhl),hl
    ld (bbc),bc
    ld hl,4
    add hl,sp
    ld a,(hl)
    inc hl
    ld h,(hl)
    ld l,a              ; the row start + 4
    ld bc,-($1ebe+4)
    add hl,bc           ; 18 x the first row
    ld b,16
.k: ld a,l
    or h
    jr z,.kd
    ld a,l
    sub 18
    ld l,a
    jr nc,.k1
    dec h
.k1:dec b
    jr .k
.kd:ld a,b
    ld (brows),a
    add a,a
    add a,a
    ld (bcnt),a
    ld hl,(bhl)
    ld bc,bbuf
.r: call .b3
    call .b3
    call .b3
    xor a
    ld (bc),a
    inc bc
    ld a,(brows)
    dec a
    ld (brows),a
    jr nz,.r
    ld (bhl),hl
    ld a,(bcnt)
    ld b,a
    ld c,$be
    ld hl,bbuf
    rst $00
    db $b3              ; OTIR
    ld hl,(bhl)
    ld bc,(bbc)
    xor a
    ret
.b3:call .rd            ; E = (HL)
    ld e,a
    ex de,hl
    call .rd            ; A = (DE)
    ex de,hl
    ld (bc),a
    inc bc
    inc hl
    ret
.rd:ld a,h              ; A = the byte the game sees at HL
    and $e0
    cp $20
    jp z,jt_peek
    ld a,(hl)
    ret
bhl: dw 0
bbc: dw 0
brows: db 0
bcnt: db 0
bbuf: ds 64
; $21DF-$232E, the game's second tile rows: from the row the far call came from (its return
; address, row start + 4) to row 15, each row three bytes A = (D * 256 + (HL)), HL + 1, and
; their OR. The bytes go to the VDP data port with one OTIR. Leaves HL and E as the game's rows
; do, C = the OR of the last row's first two bytes, A = the OR of all three with the flags of
; OR; B and D as they were.
blk2:
    ld (b2hl),hl
    ld (b2bc),bc
    ld hl,4
    add hl,sp
    ld a,(hl)
    inc hl
    ld h,(hl)
    ld l,a              ; the row start + 4
    ld bc,-($21df+4)
    add hl,bc           ; 21 x the first row
    ld b,16
.k: ld a,l
    or h
    jr z,.kd
    ld a,l
    sub 21
    ld l,a
    jr nc,.k1
    dec h
.k1:dec b
    jr .k
.kd:ld a,b
    ld (b2rows),a
    add a,a
    add a,a
    ld (b2cnt),a
    ld hl,(b2hl)
    ld bc,b2buf
.r: call .b3
    ld (b2t),a
    call .b3
    push hl
    ld hl,b2t
    or (hl)
    ld (hl),a           ; the OR of the first two bytes
    pop hl
    call .b3
    push hl
    ld hl,b2t
    or (hl)             ; the OR of the three
    pop hl
    ld (bc),a
    inc bc
    ld (b2a),a
    ld a,(b2rows)
    dec a
    ld (b2rows),a
    jr nz,.r
    ld (b2hl),hl
    ld a,(b2cnt)
    ld b,a
    ld c,$be
    ld hl,b2buf
    rst $00
    db $b3              ; OTIR
    ld hl,(b2hl)
    ld bc,(b2bc)
    ld a,(b2t)
    ld c,a
    ld a,(b2a)
    or a
    ret
.b3:call .rd            ; E = (HL)
    ld e,a
    ex de,hl
    call .rd            ; A = (DE)
    ex de,hl
    ld (bc),a
    inc bc
    inc hl
    ret
.rd:ld a,h              ; A = the byte the game sees at HL
    and $e0
    cp $20
    jp z,jt_peek
    ld a,(hl)
    ret
b2hl: dw 0
b2bc: dw 0
b2rows: db 0
b2cnt: db 0
b2t: db 0
b2a: db 0
b2buf: ds 64
; $54CB: HL = $FFFF, A = the bank in slot 2, then bank $17 into slot 2, as the game's code
; leaves them; the patch pushes AF after the far call.
map17:
    ld hl,$ffff
    ld a,(hl)
    ld (m17a),a
    rst $00
    db $14, $17, 0, 0     ; LD HL,$FFFF : LD (HL),$17
    ld hl,$ffff
    ld a,(m17a)
    ret
m17a: db 0
; The game's delay loop at $31C3 (HL passes of 26 T-states at 3.58 MHz; HL = 0 is 65536
; passes) with each pass padded to about 207 T-states, the same time at 28 MHz. It returns as
; the loop does: HL = 0, A = 0, Z set.
delay:
    dec hl          ; 6
    ld a,l          ; 4
    or h            ; 4
    ret z           ; 5
    push bc         ; 11
    ld b,11         ; 7
.w: djnz .w         ; 138
    pop bc          ; 10
    nop             ; 4
    nop             ; 4
    jr delay        ; 12
h4: rst $00
    db halt_io
    rst $00
    db halt_io
    rst $00
    db halt_io
    rst $00
    db halt_io
    ret
hc4274: rst $00
    db halt_io
    jp $4274
hc4212: rst $00
    db halt_io
    jp $4212
hc4203: rst $00
    db halt_io
    jp $4203
hc4780: rst $00
    db halt_io
    jp $4780
hc47a2: rst $00
    db halt_io
    jp $47a2
hc40ca: rst $00
    db halt_io
    jp $40ca
hc4fa1: call $4fa1
    rst $00
    db halt_io
    ret
hb00: ld b,$00
    jr hb
hb04: ld b,$04
    jr hb
hb0f: ld b,$0f
    jr hb
hb32: ld b,$32
    jr hb
hb05: ld b,$05
hb: rst $00
    db halt_io
    djnz hb
    ret
hdecbc: rst $00
    db halt_io
    dec bc
    ld a,b
    or c
    ret
hres: rst $00
    db halt_io
    res 0,(iy+$00)
    ret
hde: rst $00
    db halt_io
    ld de,$6838
    ret
hiy2: rst $00
    db halt_io
    ld (iy+$02),b
    ret
hdi: rst $00
    db halt_io
    di
    ld a,$00
    ret
; HALT, then PUSH BC under the far call's three stack words, then LD A,$9C.
hpush9c: rst $00
    db halt_io
    ld (sv),hl
    pop hl
    ld (w1),hl
    pop hl
    ld (w2),hl
    pop hl
    ld (w3),hl
    push bc
    ld hl,(w3)
    push hl
    ld hl,(w2)
    push hl
    ld hl,(w1)
    push hl
    ld hl,(sv)
    ld a,$9c
    ret
sv: dw 0
w1: dw 0
w2: dw 0
w3: dw 0
endpage

# Incredible Hulk, The (Europe, Brazil).cht, "Infinite Lives" (also in the Action Replay
# file): RAM $C40F is the lives count; held at 4 the count never falls
poke "Infinite lives"
ar 00C4-0F04
endpoke

# Incredible Hulk, The (Europe, Brazil).cht, "Infinite Health" (also in the Action Replay
# file): RAM $C418 is the energy, $33 at the start of a life; held at $60 a hit costs nothing
poke "Infinite energy"
ar 00C4-1860
endpoke
