# Smurfs, The (Europe, Brazil) (En,Fr,De,Es), CRC32 3E63768A, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the io vector, and the game starts at
#   $0003 (JP $0150). The game has no RST $00. Its two jumps to $0000 ($3578 and $35AB, the
#   reset after the game ends) jump to $0150, which starts with DI.
# - $0FDB is a line event routine (register 8 = -($D8F2)) that the level record at $0695
#   names for the line event pointer $DF00; its sites $0FE0 and $0FE4 are patched.
# - $8000 in bank 2 (the row fill that $3235 calls with bank 2 in slot 2) has the sites $8008
#   and $800C.
# - $B630 in bank 2 writes CRAM entry 11 (jumped to from $B619, called from $B625); its sites
#   $B63C, $B640 and $B643 are patched.
# - The RST $28 routine at $0028 (OUT ($BE),A; LD A,$08; OUT ($BE),A; RET) has its two sites
#   patched: no scanned code uses RST $28, but most of the cart is not scanned.
# - The frame interrupt routine calls two bank 3 routines every frame from power on: $B4EF
#   writes 6 tiles (192 unrolled OUTI, or a byte at a time through the colour table at $40xx)
#   and $B5FA writes the sprite table from 3-byte records at $C000 (192 OUTI with INC L
#   between them). Through the runtime's trace forms these took more than a frame, the frame
#   interrupt routine ran back to back and the game stopped at the intro picture. Caves at
#   $B4EF and $B5FA far-call page 0 tiles and spr, which gather the bytes and write them with
#   jt_vwrite. The sites inside both routines stay patched, but nothing reaches them.
# - Act 2 splits the screen at line 88: the line event routine $0FDB writes register 8 for
#   the river below the bank. hsplit gives the river its own map columns; without it the
#   right of the river showed the map columns of the bank's H.
# - The line event routine $1008 runs in the levels with $D90F = $48 or $80 (act 9 among them)
#   while the act starts and at screen changes: with $DF8E = 0 the frame's one line event comes
#   at the line in $DF78, which the game moves up one line every 2 frames. $1008 turns the display
#   off, writes CRAM entries 0-15 with one colour ($0E47) and turns the display on: the SMS
#   shows lines $DF78 + 2 and + 3 in the backdrop colour and that colour from $DF78 + 4 to the
#   end of the picture. Through the runtime the 16 CRAM writes took about 9 lines, the display
#   came on below the picture and the lines from the event down were black. A cave at $1010
#   far-calls page 0 blank, which does the picture's part with NextRegs at those lines; the
#   cave then runs the game's CRAM writes and display-on write through the runtime ($1043
#   on). The Next's event reached $1010 about 2 lines after the line where the display must go
#   off, so the frame interrupt routine's register 10 write at $4211 is page 0 r10, which
#   writes $DF78 - 2 in this case.
name The Smurfs
cart 3E63768A
hz 50		; No-Intro regions Europe, Brazil
vector 00 io
start 0003
hsplit
asm 03578 3          ; JP $0000: the reset after the game ends
    jp $0150
endasm
asm 035AB 3          ; JP $0000
    jp $0150
endasm
asm 0F4EF 5          ; CALL $4742 and part of LD A,($DF4D): the routine is page 0 tiles
    rst $00
    db far_io, pg_tiles, ent_tiles
    ret
endasm
asm 0F5FA 5          ; XOR A : OUT ($BF),A : part of LD A,$7F: the routine is page 0 spr
    rst $00
    db far_io, pg_spr, ent_spr
    ret
endasm
site 00028   ; OUT ($BE),A
site 0002C   ; OUT ($BE),A
site 00FE0   ; OUT ($BF),A
site 00FE4   ; OUT ($BF),A
site 08008   ; OUT ($BF),A
site 0800C   ; OUT ($BF),A
site 0B63C   ; OUT ($BF),A
site 0B640   ; OUT ($BF),A
site 0B643   ; OUT ($BE),A
site 00010   ; IN A,($7E)
site 00018   ; OUT ($BE),A
site 0001B   ; OUT ($BE),A
site 0003A   ; IN A,($BF)
site 00163   ; IN A,($BF)
site 00177   ; OUT ($BF),A
site 0017B   ; OUT ($BF),A
site 001EF   ; OUT ($BF),A
site 001F3   ; OUT ($BF),A
site 00C97   ; OUT ($BF),A
site 00C9A   ; OUT ($BF),A
site 00CF6   ; OUT ($BE),A
site 00D43   ; OUT ($BE),A
site 00D67   ; OUT ($BE),A
site 00D86   ; OUT ($BE),A
site 00E10   ; OUT ($BF),A
site 00E14   ; OUT ($BF),A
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
site 00E39   ; OUT ($BF),A
site 00E3D   ; OUT ($BF),A
site 00E42   ; OUT ($BE),A
site 00E48   ; OUT ($BF),A
site 00E4C   ; OUT ($BF),A
site 00E4F   ; OUT ($BE),A
site 00E52   ; OUT ($BE),A
site 00E55   ; OUT ($BE),A
site 00E58   ; OUT ($BE),A
site 00E5B   ; OUT ($BE),A
site 00E5E   ; OUT ($BE),A
site 00E61   ; OUT ($BE),A
site 00E64   ; OUT ($BE),A
site 00E67   ; OUT ($BE),A
site 00E6A   ; OUT ($BE),A
site 00E6D   ; OUT ($BE),A
site 00E70   ; OUT ($BE),A
site 00E73   ; OUT ($BE),A
site 00E76   ; OUT ($BE),A
site 00E79   ; OUT ($BE),A
site 00E7C   ; OUT ($BE),A
site 00E90   ; OUT ($BF),A
site 00E94   ; OUT ($BF),A
site 00E9A   ; OUT ($BE),A
site 00EAC   ; OUT ($BF),A
site 00EB0   ; OUT ($BF),A
site 00EBD   ; OUT ($BF),A
site 00EC1   ; OUT ($BF),A
site 00EC5   ; OUT ($BF),A
site 00EC9   ; OUT ($BF),A
site 00ECD   ; OUT ($BF),A
site 00ED1   ; OUT ($BF),A
site 00ED4   ; OUT ($BE),A
site 00F48   ; OUT ($BF),A
site 00F4C   ; OUT ($BF),A
site 00F6D   ; OUT ($BF),A
site 00F71   ; OUT ($BF),A
site 00F7C   ; IN A,($7E)
site 00FA1   ; OUT ($BF),A
site 00FA5   ; OUT ($BF),A
site 00FA8   ; OUT ($BE),A
site 00FAC   ; OUT ($BF),A
site 00FB0   ; OUT ($BF),A
site 00FB3   ; OUT ($BE),A
asm 01010 10         ; AND $BF : OUT ($BF),A : LD A,$81 : OUT ($BF),A : PUSH HL : PUSH DE
    push hl
    push de
    rst $00
    db far_io, pg_blank, ent_blank
    jp $1043             ; the CRAM writes ($0E47) and the display-on write, through the runtime
endasm
site 0104E   ; OUT ($BF),A
site 01052   ; OUT ($BF),A
site 010AE   ; IN A,($DC)
site 010B3   ; IN A,($00)
site 015A6   ; OUT ($BF),A
site 015AA   ; OUT ($BF),A
site 015AF   ; OUT ($BE),A
site 015B3   ; OUT ($BE),A
site 015B7   ; OUT ($BE),A
site 015BD   ; OUT ($BE),A
site 0189A   ; OUT ($BF),A
site 0189E   ; OUT ($BF),A
site 019E5   ; OUT ($BF),A
site 019E9   ; OUT ($BF),A
site 01E76   ; OUT ($BF),A
site 01E7A   ; OUT ($BF),A
site 01E7D   ; OUT ($BE),A
site 01E83   ; OUT ($BF),A
site 01E87   ; OUT ($BF),A
site 01E8B   ; OUT ($BE),A
site 01F4E   ; OUT ($BE),A
site 02120   ; OUT ($BF),A
site 02125   ; OUT ($BF),A
site 02135   ; OUT ($BE),A
site 02139   ; OUT ($BE),A
site 0213E   ; OUT ($BE),A
site 02141   ; OUT ($BE),A
site 02154   ; OUT ($BF),A
site 02159   ; OUT ($BF),A
site 02171   ; OUT ($BE),A
site 02176   ; OUT ($BE),A
site 0217B   ; OUT ($BE),A
site 0217E   ; OUT ($BE),A
site 021A9   ; OUT ($BE),A
site 021AD   ; OUT ($BE),A
site 02262   ; OUT ($BF),A
site 02266   ; OUT ($BF),A
site 0226C   ; OUT ($BE),A
site 0260F   ; OUT ($BF),A
site 02614   ; OUT ($BF),A
site 02619   ; OUT ($BE),A
site 02621   ; OUT ($BE),A
site 0381B   ; OUT ($BF),A
site 0381E   ; OUT ($BF),A
site 03834   ; OUT ($BE),A
site 03837   ; OUT ($BE),A
site 0383D   ; OUT ($BE),A
site 03840   ; OUT ($BE),A
site 0384B   ; OUT ($BF),A
site 0384E   ; OUT ($BF),A
site 03854   ; OUT ($BE),A
site 03857   ; OUT ($BE),A
site 0385C   ; OUT ($BE),A
site 0385F   ; OUT ($BE),A
site 038A6   ; OUT ($BF),A
site 038A9   ; OUT ($BF),A
site 038B1   ; OUT ($BE),A
site 038BC   ; OUT ($BF),A
site 038BF   ; OUT ($BF),A
site 038C3   ; OUT ($BE),A
site 03C1B   ; OUT ($BF),A
site 03C1F   ; OUT ($BF),A
site 03C22   ; OUT ($BE),A
site 03CA0   ; OUT ($BF),A
site 03CA4   ; OUT ($BF),A
site 03CB1   ; OUT ($BE),A
site 03CB9   ; OUT ($BF),A
site 03CBD   ; OUT ($BF),A
site 03DA3   ; OUT ($BF),A
site 03DA7   ; OUT ($BF),A
site 03DAC   ; OUT ($BE),A
site 03DD4   ; OUT ($BF),A
site 03DD8   ; OUT ($BF),A
site 03DE2   ; OUT ($BF),A
site 03DE6   ; OUT ($BF),A
site 03DFD   ; OUT ($BF),A
site 03E01   ; OUT ($BF),A
site 03E08   ; OUT ($BF),A
site 03E0C   ; OUT ($BF),A
site 03E13   ; OUT ($BF),A
site 03E17   ; OUT ($BF),A
site 03E1E   ; OUT ($BF),A
site 03E22   ; OUT ($BF),A
site 03E29   ; OUT ($BF),A
site 03E2D   ; OUT ($BF),A
site 03E2F   ; OUTI
site 03E32   ; OUT ($BE),A
site 03E34   ; OUTI
site 03E37   ; OUT ($BE),A
site 03E39   ; OUTI
site 03E3C   ; OUT ($BE),A
site 03E3E   ; OUTI
site 03E41   ; OUT ($BE),A
site 03E43   ; OUTI
site 03E46   ; OUT ($BE),A
site 03E50   ; OUT ($BF),A
site 03E54   ; OUT ($BF),A
site 03E5B   ; OUT ($BF),A
site 03E5F   ; OUT ($BF),A
site 03E66   ; OUT ($BF),A
site 03E6A   ; OUT ($BF),A
site 03E72   ; OUTI
site 03E74   ; OUTI
site 03E76   ; OUTI
site 03E78   ; OUTI
site 03E7A   ; OUTI
site 03E7C   ; OUTI
site 03E7E   ; OUTI
site 03E80   ; OUTI
site 03E82   ; OUTI
site 03E84   ; OUTI
site 03E86   ; OUTI
site 03E88   ; OUTI
site 03E8A   ; OUTI
site 03E8C   ; OUTI
site 03E8E   ; OUTI
site 03E90   ; OUTI
site 03E92   ; OUTI
site 03E94   ; OUTI
site 03E96   ; OUTI
site 03E98   ; OUTI
site 03E9A   ; OUTI
site 03E9C   ; OUTI
site 03E9E   ; OUTI
site 03EA0   ; OUTI
site 03EA2   ; OUTI
site 03EA4   ; OUTI
site 03EA6   ; OUTI
site 03EA8   ; OUTI
site 03EAA   ; OUTI
site 03EAC   ; OUTI
site 03EAE   ; OUTI
site 03EB0   ; OUTI
site 041C6   ; OUT ($BF),A
site 041CB   ; OUT ($BF),A
site 041D4   ; OUT ($BE),A
site 041D8   ; OUT ($BE),A
site 041EE   ; OUT ($BF),A
site 041F3   ; OUT ($BF),A
site 041F7   ; OUT ($BE),A
site 041FB   ; OUT ($BE),A
asm 04211 5          ; LD A,($DF78) : OUT ($BF),A: register 10 is page 0 r10
    rst $00
    db far_io, pg_r10, ent_r10
    nop
endasm
site 04218   ; OUT ($BF),A
site 04248   ; OUT ($BF),A
site 0424D   ; OUT ($BF),A
site 04255   ; OUTI
site 04257   ; OUTI
site 04259   ; OUTI
site 0425B   ; OUTI
site 0425D   ; OUTI
site 0425F   ; OUTI
site 04261   ; OUTI
site 04263   ; OUTI
site 04265   ; OUTI
site 04267   ; OUTI
site 04269   ; OUTI
site 0426B   ; OUTI
site 0426D   ; OUTI
site 0426F   ; OUTI
site 04271   ; OUTI
site 04273   ; OUTI
site 04275   ; OUTI
site 04277   ; OUTI
site 04279   ; OUTI
site 0427B   ; OUTI
site 0427D   ; OUTI
site 0427F   ; OUTI
site 04281   ; OUTI
site 04283   ; OUTI
site 04285   ; OUTI
site 04287   ; OUTI
site 04289   ; OUTI
site 0428B   ; OUTI
site 0428D   ; OUTI
site 0428F   ; OUTI
site 04291   ; OUTI
site 04293   ; OUTI
site 04295   ; OUTI
site 04297   ; OUTI
site 04299   ; OUTI
site 0429B   ; OUTI
site 0429D   ; OUTI
site 0429F   ; OUTI
site 042A1   ; OUTI
site 042A3   ; OUTI
site 042A5   ; OUTI
site 042A7   ; OUTI
site 042A9   ; OUTI
site 042AB   ; OUTI
site 042AD   ; OUTI
site 042AF   ; OUTI
site 042B1   ; OUTI
site 042B3   ; OUTI
site 042B5   ; OUTI
site 042B7   ; OUTI
site 042B9   ; OUTI
site 042BB   ; OUTI
site 042BD   ; OUTI
site 042BF   ; OUTI
site 042C1   ; OUTI
site 042C3   ; OUTI
site 042C5   ; OUTI
site 042C7   ; OUTI
site 042C9   ; OUTI
site 042CB   ; OUTI
site 042CD   ; OUTI
site 042CF   ; OUTI
site 042D1   ; OUTI
site 042D3   ; OUTI
site 042D5   ; OUTI
site 042D7   ; OUTI
site 042D9   ; OUTI
site 042DB   ; OUTI
site 042DD   ; OUTI
site 042DF   ; OUTI
site 042E1   ; OUTI
site 042E3   ; OUTI
site 042E5   ; OUTI
site 042E7   ; OUTI
site 042E9   ; OUTI
site 042EB   ; OUTI
site 042ED   ; OUTI
site 042EF   ; OUTI
site 042F1   ; OUTI
site 042F3   ; OUTI
site 042F5   ; OUTI
site 042F7   ; OUTI
site 042F9   ; OUTI
site 042FB   ; OUTI
site 042FD   ; OUTI
site 042FF   ; OUTI
site 04301   ; OUTI
site 04303   ; OUTI
site 04305   ; OUTI
site 04307   ; OUTI
site 04309   ; OUTI
site 0430B   ; OUTI
site 0430D   ; OUTI
site 0430F   ; OUTI
site 04311   ; OUTI
site 04313   ; OUTI
site 04315   ; OUTI
site 04317   ; OUTI
site 04319   ; OUTI
site 0431B   ; OUTI
site 0431D   ; OUTI
site 0431F   ; OUTI
site 04321   ; OUTI
site 04323   ; OUTI
site 04325   ; OUTI
site 04327   ; OUTI
site 04329   ; OUTI
site 0432B   ; OUTI
site 0432D   ; OUTI
site 0432F   ; OUTI
site 04331   ; OUTI
site 04333   ; OUTI
site 04335   ; OUTI
site 04337   ; OUTI
site 04339   ; OUTI
site 0433B   ; OUTI
site 0433D   ; OUTI
site 0433F   ; OUTI
site 04341   ; OUTI
site 04343   ; OUTI
site 04345   ; OUTI
site 04347   ; OUTI
site 04349   ; OUTI
site 0434B   ; OUTI
site 0434D   ; OUTI
site 0434F   ; OUTI
site 04351   ; OUTI
site 04353   ; OUTI
site 04386   ; OUT ($BF),A
site 04389   ; OUT ($BF),A
site 0438B   ; OUTI
site 0438D   ; OUTI
site 04396   ; OUT ($BF),A
site 04399   ; OUT ($BF),A
site 0439B   ; OUTI
site 0439D   ; OUTI
site 043A6   ; OUT ($BF),A
site 043A9   ; OUT ($BF),A
site 043AB   ; OUTI
site 043AD   ; OUTI
site 043B6   ; OUT ($BF),A
site 043B9   ; OUT ($BF),A
site 043BB   ; OUTI
site 043BD   ; OUTI
site 043C7   ; OUT ($BF),A
site 043CA   ; OUT ($BF),A
site 043CC   ; OUTI
site 043CE   ; OUTI
site 043D7   ; OUT ($BF),A
site 043DA   ; OUT ($BF),A
site 043DC   ; OUTI
site 043DE   ; OUTI
site 043E7   ; OUT ($BF),A
site 043EA   ; OUT ($BF),A
site 043EC   ; OUTI
site 043EE   ; OUTI
site 043F7   ; OUT ($BF),A
site 043FA   ; OUT ($BF),A
site 043FC   ; OUTI
site 043FE   ; OUTI
site 04408   ; OUT ($BF),A
site 0440B   ; OUT ($BF),A
site 0440D   ; OUTI
site 0440F   ; OUTI
site 04418   ; OUT ($BF),A
site 0441B   ; OUT ($BF),A
site 0441D   ; OUTI
site 0441F   ; OUTI
site 04428   ; OUT ($BF),A
site 0442B   ; OUT ($BF),A
site 0442D   ; OUTI
site 0442F   ; OUTI
site 04438   ; OUT ($BF),A
site 0443B   ; OUT ($BF),A
site 0443D   ; OUTI
site 0443F   ; OUTI
site 04449   ; OUT ($BF),A
site 0444C   ; OUT ($BF),A
site 0444E   ; OUTI
site 04450   ; OUTI
site 04459   ; OUT ($BF),A
site 0445C   ; OUT ($BF),A
site 0445E   ; OUTI
site 04460   ; OUTI
site 04469   ; OUT ($BF),A
site 0446C   ; OUT ($BF),A
site 0446E   ; OUTI
site 04470   ; OUTI
site 04479   ; OUT ($BF),A
site 0447C   ; OUT ($BF),A
site 0447E   ; OUTI
site 04480   ; OUTI
site 0448A   ; OUT ($BF),A
site 0448D   ; OUT ($BF),A
site 0448F   ; OUTI
site 04491   ; OUTI
site 0449A   ; OUT ($BF),A
site 0449D   ; OUT ($BF),A
site 0449F   ; OUTI
site 044A1   ; OUTI
site 044B4   ; OUT ($BF),A
site 044B7   ; OUT ($BF),A
site 044C5   ; OUT ($BE),A
site 044C8   ; OUT ($BE),A
site 044CE   ; OUT ($BE),A
site 044D1   ; OUT ($BE),A
site 044D8   ; OUT ($BF),A
site 044DB   ; OUT ($BF),A
site 044E1   ; OUT ($BE),A
site 044E4   ; OUT ($BE),A
site 044E9   ; OUT ($BE),A
site 044EC   ; OUT ($BE),A
site 045EB   ; OUT ($BE),A
site 045EE   ; OUT ($BE),A
site 045F5   ; OUT ($BE),A
site 045F8   ; OUT ($BE),A
site 0462E   ; OUTI
site 04630   ; OUTI
site 04632   ; OUTI
site 04634   ; OUTI
site 04636   ; OUTI
site 04638   ; OUTI
site 0463A   ; OUTI
site 0463C   ; OUTI
site 0463E   ; OUTI
site 04640   ; OUTI
site 04642   ; OUTI
site 04644   ; OUTI
site 04646   ; OUTI
site 04648   ; OUTI
site 0464A   ; OUTI
site 0464C   ; OUTI
site 0464E   ; OUTI
site 04650   ; OUTI
site 04652   ; OUTI
site 04654   ; OUTI
site 04656   ; OUTI
site 04658   ; OUTI
site 0465A   ; OUTI
site 0465C   ; OUTI
site 0465E   ; OUTI
site 04660   ; OUTI
site 04662   ; OUTI
site 04664   ; OUTI
site 04666   ; OUTI
site 04668   ; OUTI
site 0466A   ; OUTI
site 0466C   ; OUTI
site 04679   ; OUT ($BF),A
site 0467D   ; OUT ($BF),A
site 0469B   ; OUT ($BF),A
site 0469F   ; OUT ($BF),A
site 046B9   ; OUTI
site 046BC   ; OUT ($BE),A
site 046BE   ; OUTI
site 046C1   ; OUT ($BE),A
site 046C3   ; OUTI
site 046C6   ; OUT ($BE),A
site 046C8   ; OUTI
site 046CB   ; OUT ($BE),A
site 046CD   ; OUTI
site 046D0   ; OUT ($BE),A
site 046D2   ; OUTI
site 046D5   ; OUT ($BE),A
site 046D8   ; OUTI
site 046DB   ; OUT ($BE),A
site 046DD   ; OUTI
site 046E0   ; OUT ($BE),A
site 046ED   ; OUT ($BF),A
site 046F1   ; OUT ($BF),A
site 04707   ; OUT ($BE),A
site 0470A   ; OUT ($BE),A
site 0470E   ; OUT ($BE),A
site 04711   ; OUT ($BE),A
site 04715   ; OUT ($BE),A
site 04718   ; OUT ($BE),A
site 0471C   ; OUT ($BE),A
site 0471F   ; OUT ($BE),A
site 04723   ; OUT ($BE),A
site 04726   ; OUT ($BE),A
site 0472A   ; OUT ($BE),A
site 0472D   ; OUT ($BE),A
site 04731   ; OUT ($BF),A
site 04736   ; OUT ($BF),A
site 0473A   ; OUT ($BF),A
site 0473F   ; OUT ($BF),A
site 04743   ; OUT ($BF),A
site 04748   ; OUT ($BF),A
site 04897   ; OUT ($BF),A
site 0489B   ; OUT ($BF),A
site 048A1   ; OUT ($BE),A
site 048F6   ; OUT ($BF),A
site 048FA   ; OUT ($BF),A
site 04905   ; OUT ($BF),A
site 04909   ; OUT ($BF),A
site 04916   ; OUT ($BF),A
site 0491A   ; OUT ($BF),A
site 04929   ; OUT ($BF),A
site 0492D   ; OUT ($BF),A
site 04943   ; OUT ($BF),A
site 04947   ; OUT ($BF),A
site 0498A   ; OUT ($BE),A
site 06F1F   ; OUT ($BF),A
site 06F24   ; OUT ($BF),A
site 06F43   ; OUT ($BE),A
site 06F48   ; OUT ($BE),A
site 06F52   ; OUT ($BF),A
site 06F57   ; OUT ($BF),A
site 06F5C   ; OUT ($BE),A
site 06F61   ; OUT ($BE),A
site 06F85   ; OUT ($BF),A
site 06F8A   ; OUT ($BF),A
site 06F99   ; OUT ($BE),A
site 06F9E   ; OUT ($BE),A
site 06FBD   ; OUT ($BF),A
site 06FC2   ; OUT ($BF),A
site 06FD1   ; OUT ($BE),A
site 06FD6   ; OUT ($BE),A
site 071FD   ; OUT ($BF),A
site 07201   ; OUT ($BF),A
site 07208   ; OUT ($BE),A
site 0720D   ; OUT ($BE),A
site 0BE3C   ; OUT ($BF),A
site 0BE40   ; OUT ($BF),A
site 0BEBB   ; OUT ($BE),A
site 0BEBF   ; OUT ($BE),A
site 0BEC9   ; OUT ($BE),A
site 0BECD   ; OUT ($BE),A
site 0F503   ; OUTI
site 0F505   ; OUTI
site 0F507   ; OUTI
site 0F509   ; OUTI
site 0F50B   ; OUTI
site 0F50D   ; OUTI
site 0F50F   ; OUTI
site 0F511   ; OUTI
site 0F513   ; OUTI
site 0F515   ; OUTI
site 0F517   ; OUTI
site 0F519   ; OUTI
site 0F51B   ; OUTI
site 0F51D   ; OUTI
site 0F51F   ; OUTI
site 0F521   ; OUTI
site 0F523   ; OUTI
site 0F525   ; OUTI
site 0F527   ; OUTI
site 0F529   ; OUTI
site 0F52B   ; OUTI
site 0F52D   ; OUTI
site 0F52F   ; OUTI
site 0F531   ; OUTI
site 0F533   ; OUTI
site 0F535   ; OUTI
site 0F537   ; OUTI
site 0F539   ; OUTI
site 0F53B   ; OUTI
site 0F53D   ; OUTI
site 0F53F   ; OUTI
site 0F541   ; OUTI
site 0F555   ; OUT ($BE),A
site 0F55A   ; OUT ($BE),A
site 0F55F   ; OUT ($BE),A
site 0F564   ; OUT ($BE),A
site 0F569   ; OUT ($BE),A
site 0F56E   ; OUT ($BE),A
site 0F573   ; OUT ($BE),A
site 0F578   ; OUT ($BE),A
site 0F57D   ; OUT ($BE),A
site 0F582   ; OUT ($BE),A
site 0F587   ; OUT ($BE),A
site 0F58C   ; OUT ($BE),A
site 0F591   ; OUT ($BE),A
site 0F596   ; OUT ($BE),A
site 0F59B   ; OUT ($BE),A
site 0F5A0   ; OUT ($BE),A
site 0F5A5   ; OUT ($BE),A
site 0F5AA   ; OUT ($BE),A
site 0F5AF   ; OUT ($BE),A
site 0F5B4   ; OUT ($BE),A
site 0F5B9   ; OUT ($BE),A
site 0F5BE   ; OUT ($BE),A
site 0F5C3   ; OUT ($BE),A
site 0F5C8   ; OUT ($BE),A
site 0F5CD   ; OUT ($BE),A
site 0F5D2   ; OUT ($BE),A
site 0F5D7   ; OUT ($BE),A
site 0F5DC   ; OUT ($BE),A
site 0F5E1   ; OUT ($BE),A
site 0F5E6   ; OUT ($BE),A
site 0F5EB   ; OUT ($BE),A
site 0F5F0   ; OUT ($BE),A
site 0F5FF   ; OUT ($BF),A
site 0F607   ; OUTI
site 0F60B   ; OUTI
site 0F60F   ; OUTI
site 0F613   ; OUTI
site 0F617   ; OUTI
site 0F61B   ; OUTI
site 0F61F   ; OUTI
site 0F623   ; OUTI
site 0F627   ; OUTI
site 0F62B   ; OUTI
site 0F62F   ; OUTI
site 0F633   ; OUTI
site 0F637   ; OUTI
site 0F63B   ; OUTI
site 0F63F   ; OUTI
site 0F643   ; OUTI
site 0F647   ; OUTI
site 0F64B   ; OUTI
site 0F64F   ; OUTI
site 0F653   ; OUTI
site 0F657   ; OUTI
site 0F65B   ; OUTI
site 0F65F   ; OUTI
site 0F663   ; OUTI
site 0F667   ; OUTI
site 0F66B   ; OUTI
site 0F66F   ; OUTI
site 0F673   ; OUTI
site 0F677   ; OUTI
site 0F67B   ; OUTI
site 0F67F   ; OUTI
site 0F683   ; OUTI
site 0F687   ; OUTI
site 0F68B   ; OUTI
site 0F68F   ; OUTI
site 0F693   ; OUTI
site 0F697   ; OUTI
site 0F69B   ; OUTI
site 0F69F   ; OUTI
site 0F6A3   ; OUTI
site 0F6A7   ; OUTI
site 0F6AB   ; OUTI
site 0F6AF   ; OUTI
site 0F6B3   ; OUTI
site 0F6B7   ; OUTI
site 0F6BB   ; OUTI
site 0F6BF   ; OUTI
site 0F6C3   ; OUTI
site 0F6C7   ; OUTI
site 0F6CB   ; OUTI
site 0F6CF   ; OUTI
site 0F6D3   ; OUTI
site 0F6D7   ; OUTI
site 0F6DB   ; OUTI
site 0F6DF   ; OUTI
site 0F6E3   ; OUTI
site 0F6E7   ; OUTI
site 0F6EB   ; OUTI
site 0F6EF   ; OUTI
site 0F6F3   ; OUTI
site 0F6F7   ; OUTI
site 0F6FB   ; OUTI
site 0F6FF   ; OUTI
site 0F703   ; OUTI
site 0F70C   ; OUT ($BF),A
site 0F710   ; OUT ($BF),A
site 0F712   ; OUTI
site 0F714   ; OUTI
site 0F717   ; OUTI
site 0F719   ; OUTI
site 0F71C   ; OUTI
site 0F71E   ; OUTI
site 0F721   ; OUTI
site 0F723   ; OUTI
site 0F726   ; OUTI
site 0F728   ; OUTI
site 0F72B   ; OUTI
site 0F72D   ; OUTI
site 0F730   ; OUTI
site 0F732   ; OUTI
site 0F735   ; OUTI
site 0F737   ; OUTI
site 0F73A   ; OUTI
site 0F73C   ; OUTI
site 0F73F   ; OUTI
site 0F741   ; OUTI
site 0F744   ; OUTI
site 0F746   ; OUTI
site 0F749   ; OUTI
site 0F74B   ; OUTI
site 0F74E   ; OUTI
site 0F750   ; OUTI
site 0F753   ; OUTI
site 0F755   ; OUTI
site 0F758   ; OUTI
site 0F75A   ; OUTI
site 0F75D   ; OUTI
site 0F75F   ; OUTI
site 0F762   ; OUTI
site 0F764   ; OUTI
site 0F767   ; OUTI
site 0F769   ; OUTI
site 0F76C   ; OUTI
site 0F76E   ; OUTI
site 0F771   ; OUTI
site 0F773   ; OUTI
site 0F776   ; OUTI
site 0F778   ; OUTI
site 0F77B   ; OUTI
site 0F77D   ; OUTI
site 0F780   ; OUTI
site 0F782   ; OUTI
site 0F785   ; OUTI
site 0F787   ; OUTI
site 0F78A   ; OUTI
site 0F78C   ; OUTI
site 0F78F   ; OUTI
site 0F791   ; OUTI
site 0F794   ; OUTI
site 0F796   ; OUTI
site 0F799   ; OUTI
site 0F79B   ; OUTI
site 0F79E   ; OUTI
site 0F7A0   ; OUTI
site 0F7A3   ; OUTI
site 0F7A5   ; OUTI
site 0F7A8   ; OUTI
site 0F7AA   ; OUTI
site 0F7AD   ; OUTI
site 0F7AF   ; OUTI
site 0F7B2   ; OUTI
site 0F7B4   ; OUTI
site 0F7B7   ; OUTI
site 0F7B9   ; OUTI
site 0F7BC   ; OUTI
site 0F7BE   ; OUTI
site 0F7C1   ; OUTI
site 0F7C3   ; OUTI
site 0F7C6   ; OUTI
site 0F7C8   ; OUTI
site 0F7CB   ; OUTI
site 0F7CD   ; OUTI
site 0F7D0   ; OUTI
site 0F7D2   ; OUTI
site 0F7D5   ; OUTI
site 0F7D7   ; OUTI
site 0F7DA   ; OUTI
site 0F7DC   ; OUTI
site 0F7DF   ; OUTI
site 0F7E1   ; OUTI
site 0F7E4   ; OUTI
site 0F7E6   ; OUTI
site 0F7E9   ; OUTI
site 0F7EB   ; OUTI
site 0F7EE   ; OUTI
site 0F7F0   ; OUTI
site 0F7F3   ; OUTI
site 0F7F5   ; OUTI
site 0F7F8   ; OUTI
site 0F7FA   ; OUTI
site 0F7FD   ; OUTI
site 0F7FF   ; OUTI
site 0F802   ; OUTI
site 0F804   ; OUTI
site 0F807   ; OUTI
site 0F809   ; OUTI
site 0F80C   ; OUTI
site 0F80E   ; OUTI
site 0F811   ; OUTI
site 0F813   ; OUTI
site 0F816   ; OUTI
site 0F818   ; OUTI
site 0F81B   ; OUTI
site 0F81D   ; OUTI
site 0F820   ; OUTI
site 0F822   ; OUTI
site 0F825   ; OUTI
site 0F827   ; OUTI
site 0F82A   ; OUTI
site 0F82C   ; OUTI
site 0F82F   ; OUTI
site 0F831   ; OUTI
site 0F834   ; OUTI
site 0F836   ; OUTI
site 0F839   ; OUTI
site 0F83B   ; OUTI
site 0F83E   ; OUTI
site 0F840   ; OUTI
site 0F843   ; OUTI
site 0F845   ; OUTI
site 0F848   ; OUTI
site 0F84A   ; OUTI
site 0F84D   ; OUTI
site 0F84F   ; OUTI
site 1805F   ; OUT ($7F),A
site 18068   ; OUT ($7F),A
site 18071   ; OUT ($7F),A
site 18077   ; OUT ($7F),A
site 18406   ; OUT ($7F),A
site 18418   ; OUT ($7F),A
site 18424   ; OUT ($7F),A
site 1843D   ; OUT ($7F),A
site 1844F   ; OUT ($7F),A
site 1845B   ; OUT ($7F),A
site 1846D   ; OUT ($7F),A
site 1847F   ; OUT ($7F),A
site 1848B   ; OUT ($7F),A
site 184D3   ; OUT ($7F),A
site 184DC   ; OUT ($7F),A
site 184E5   ; OUT ($7F),A
site 184EB   ; OUT ($7F),A
site 1872B   ; OUT ($7F),A
site 18751   ; OUT ($7F),A
mapst 00155   ; LD ($FFFC),A
mapst 00158   ; LD ($FFFD),A
mapst 0015C   ; LD ($FFFE),A
mapst 00160   ; LD ($FFFF),A
mapst 004CB   ; LD ($FFFF),A
mapst 00561   ; LD ($FFFF),A
mapst 00D98   ; LD ($FFFF),A
mapst 00DA3   ; LD ($FFFF),A
mapst 00DD4   ; LD ($FFFF),A
mapst 00DE1   ; LD ($FFFF),A
mapst 00E06   ; LD ($FFFF),A
mapst 01104   ; LD ($FFFF),A
mapst 01117   ; LD ($FFFF),A
mapst 0114B   ; LD ($FFFF),A
mapst 01157   ; LD ($FFFF),A
mapst 011D0   ; LD ($FFFF),A
mapst 01269   ; LD ($FFFF),A
mapst 0132F   ; LD ($FFFF),A
mapst 0145B   ; LD ($FFFF),A
mapst 01466   ; LD ($FFFF),A
mapst 014D0   ; LD ($FFFF),A
mapst 01857   ; LD ($FFFF),A
mapst 01870   ; LD ($FFFF),A
mapst 0187E   ; LD ($FFFF),A
mapst 018D6   ; LD ($FFFF),A
mapst 01954   ; LD ($FFFF),A
mapst 01981   ; LD ($FFFF),A
mapst 019AA   ; LD ($FFFF),A
mapst 019E0   ; LD ($FFFF),A
mapst 01ACE   ; LD ($FFFF),A
mapst 01AEE   ; LD ($FFFF),A
mapst 01B0E   ; LD ($FFFF),A
mapst 01B3B   ; LD ($FFFF),A
mapst 01CC9   ; LD ($FFFF),A
mapst 01E36   ; LD ($FFFF),A
mapst 01EBB   ; LD ($FFFF),A
mapst 01EE1   ; LD ($FFFF),A
mapst 01EFA   ; LD ($FFFF),A
mapst 01F12   ; LD ($FFFF),A
mapst 01F7F   ; LD ($FFFF),A
mapst 01F9B   ; LD ($FFFF),A
mapst 01FC5   ; LD ($FFFF),A
mapst 01FFA   ; LD ($FFFF),A
mapst 02013   ; LD ($FFFF),A
mapst 0202C   ; LD ($FFFF),A
mapst 02198   ; LD ($FFFF),A
mapst 021BD   ; LD ($FFFF),A
mapst 021EB   ; LD ($FFFF),A
mapst 021FF   ; LD ($FFFF),A
mapst 0222D   ; LD ($FFFF),A
mapst 02246   ; LD ($FFFF),A
mapst 02254   ; LD ($FFFF),A
mapst 022AD   ; LD ($FFFF),A
mapst 02408   ; LD ($FFFF),A
mapst 02413   ; LD ($FFFF),A
mapst 0245F   ; LD ($FFFF),A
mapst 024F1   ; LD ($FFFF),A
mapst 025D1   ; LD ($FFFF),A
mapst 025DA   ; LD ($FFFF),A
mapst 02660   ; LD ($FFFF),A
mapst 02697   ; LD ($FFFF),A
mapst 026C1   ; LD ($FFFF),A
mapst 02799   ; LD ($FFFF),A
mapst 02814   ; LD ($FFFF),A
mapst 02864   ; LD ($FFFF),A
mapst 02883   ; LD ($FFFF),A
mapst 028BA   ; LD ($FFFF),A
mapst 02938   ; LD ($FFFF),A
mapst 02952   ; LD ($FFFF),A
mapst 02999   ; LD ($FFFF),A
mapst 02A22   ; LD ($FFFF),A
mapst 02A2B   ; LD ($FFFF),A
mapst 02A63   ; LD ($FFFF),A
mapst 02C29   ; LD ($FFFF),A
mapst 02C52   ; LD ($FFFF),A
mapst 02D06   ; LD ($FFFF),A
mapst 02D20   ; LD ($FFFF),A
mapst 02E61   ; LD ($FFFF),A
mapst 02E77   ; LD ($FFFF),A
mapst 02E8B   ; LD ($FFFF),A
mapst 02EA4   ; LD ($FFFF),A
mapst 02EB2   ; LD ($FFFF),A
mapst 02ECB   ; LD ($FFFF),A
mapst 02EFB   ; LD ($FFFF),A
mapst 02F25   ; LD ($FFFF),A
mapst 02F9A   ; LD ($FFFF),A
mapst 02FAC   ; LD ($FFFF),A
mapst 031AE   ; LD ($FFFF),A
mapst 0380D   ; LD ($FFFF),A
mapst 0387D   ; LD ($FFFF),A
mapst 03B3E   ; LD ($FFFF),A
mapst 03B5A   ; LD ($FFFF),A
mapst 03BA6   ; LD ($FFFF),A
mapst 03C14   ; LD ($FFFF),A
mapst 03C35   ; LD ($FFFF),A
mapst 03C5F   ; LD ($FFFF),A
mapst 03C7F   ; LD ($FFFF),A
mapst 03C90   ; LD ($FFFF),A
mapst 03CC2   ; LD ($FFFF),A
mapst 03CEB   ; LD ($FFFF),A
mapst 03D11   ; LD ($FFFF),A
mapst 03D24   ; LD ($FFFF),A
mapst 03D30   ; LD ($FFFF),A
mapst 03D46   ; LD ($FFFF),A
mapst 03D4F   ; LD ($FFFF),A
mapst 03D65   ; LD ($FFFF),A
mapst 03D7B   ; LD ($FFFF),A
mapst 03D84   ; LD ($FFFF),A
mapst 03DB5   ; LD ($FFFF),A
mapst 03DBB   ; LD ($FFFF),A
mapst 0413A   ; LD ($FFFF),A
mapst 04145   ; LD ($FFFF),A
mapst 0414E   ; LD ($FFFF),A
mapst 04159   ; LD ($FFFF),A
mapst 044F0   ; LD ($FFFF),A
mapst 04671   ; LD ($FFFF),A
mapst 04693   ; LD ($FFFF),A
mapst 046E5   ; LD ($FFFF),A
mapst 04760   ; LD ($FFFF),A
mapst 0480B   ; LD ($FFFF),A
mapst 04855   ; LD ($FFFF),A
mapst 04884   ; LD ($FFFF),A
mapst 0488F   ; LD ($FFFF),A
mapst 048AE   ; LD ($FFFF),A
mapst 04931   ; LD ($FFFF),A
mapst 0493F   ; LD ($FFFF),A
mapst 070A5   ; LD ($FFFF),A
mapst 070BD   ; LD ($FFFF),A
mapst 070D9   ; LD ($FFFF),A
mapst 070E7   ; LD ($FFFF),A
mapst 0049C   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 004F5   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 00DAC   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 00DB7   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 00DC0   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 00DCB   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 00DEB   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 00E00   # LD ($FFFF),A; after LD ($DF06),A; JP/CALL target from $369A5; 32 bytes of valid code before it
mapst 010F0   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 010FA   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 04FF1   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 04FFA   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 05009   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 05012   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 0502F   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 05038   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 05049   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 05052   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 05077   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 05080   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 050BF   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it
mapst 050C8   # LD ($FFFF),A; after LD ($DF06),A; 32 bytes of valid code before it

# Smurfs, The (Europe, Brazil) (En,Fr,De,Es).cht, "Infinite Lives": RAM $D923 is the lives
# count; held at 9
poke "Infinite lives"
ar 00D9-2309
endpoke

# Smurfs, The (Europe, Brazil) (En,Fr,De,Es).cht, "Infinite Energy": RAM $D924 is the energy
# bars; held at 3, a full meter
poke "Infinite energy"
ar 00D9-2403
endpoke

# Smurfs, The (Europe, Brazil) (En,Fr,De,Es).cht, "Infinite Time": RAM $D92F is a countdown that
# reloads to $B0 and sets the level clock's pace; held at $B0 the clock stays at 99
poke "Infinite time"
ar 00D9-2FB0
endpoke

# Smurfs, The (Europe, Brazil) (En,Fr,De,Es).cht, "Enable Practice Mode (Act Select) after
# Intro": RAM $D89A is the practice mode flag; set, the act list (ACT 01 to ACT 11) shows after
# the intro
poke "Act select"
ar 00D8-9A01
endpoke

page 0 tiles spr blank r10
        OPT --zxnext            ; NEXTREG
; tiles: the routine $B4EF (bank 3), called from the frame interrupt routine ($479D) with BC =
; the VRAM address and DE = a list of 6 tile pointers. It writes the 6 tiles (32 bytes each)
; to VRAM from BC on, as its OUTI loop $B4FD-$B543 does, or, with bit 2 of ($DF4D) set, each
; byte through the colour table at $40xx (bank 1), as $B547-$B5F6 does. The bytes are gathered
; in the page and written with one jt_vwrite call. Source reads go through jt_peek in
; $2000-$3FFF. Interrupts are off on entry (frame interrupt routine) and stay off; the entry
; runs on a stack in the page. Leaves DE + 12 (E only), HL after the last tile, B = 0,
; C = $BE (table form: B = $40, C = the last byte, B' = 0), as the game's loops end.
; spr: the routine $B5FA (bank 3), called from the frame interrupt routine ($48D6, $48DB,
; $48E0). It writes the sprite table from the records (Y, X, N) at $C000-$C0BF: the 64 Y to
; VRAM $3F00 and the 64 (X, N) pairs to $3F80, with two jt_vwrite calls. Leaves HL = $C0C1,
; B = $3F, C = $BE, A = $7F and DE as it was, as the game's code does.
tiles:  ld (t_sp),sp
        ld sp,t_stk
        push ix
        push iy
        push bc                 ; VRAM address
        ld ix,t_buf
        ld a,($DF4D)
        and 4
        ld (t_map),a
        ld c,6
t_tile: ld a,(de)
        inc e
        ld l,a
        ld a,(de)
        inc e
        ld h,a
        ld b,32
t_byte: ld a,h
        and $E0
        cp $20
        jr z,t_pk
        ld a,(hl)
        jr t_got
t_pk:   call jt_peek
t_got:  inc hl
        push af
        ld a,(t_map)
        or a
        jr z,t_plain
        pop af
        push bc
        ld c,a
        ld b,$40
        ld a,(bc)               ; bank 1's colour table: slot 1 holds bank 1
        ld (t_lastc),bc
        pop bc
        jr t_put
t_plain:
        pop af
t_put:  ld (ix+0),a
        inc ix
        djnz t_byte
        dec c
        jr nz,t_tile
        ld (t_hl),hl
        ld (t_de),de
        pop de                  ; DE = VRAM address
        push de
        ld a,d
        and $3F
        ld d,a
        ld hl,t_buf
        ld b,192
        ld c,1
        push ix
        ld ix,192
        ld iy,192
        ld a,1                  ; the source is the page
        call jt_vwrite
        pop ix
        pop bc
        ld de,(t_de)
        ld hl,(t_hl)
        ld a,(t_map)
        or a
        jr z,t_end1
        exx
        ld b,0
        exx
        ld bc,(t_lastc)
        ld a,(bc)
        jr t_end
t_end1: ld bc,$00BE
        ld a,h
t_end:  pop iy
        pop ix
        ld sp,(t_sp)
        ret
spr:    ld (t_sp),sp
        ld sp,t_stk
        push ix
        push iy
        push de
        ld hl,$C000
        ld de,t_buf
        ld b,64
s_y:    ld a,(hl)
        ld (de),a
        inc de
        inc l
        inc l
        inc l
        djnz s_y
        ld hl,$C001
        ld b,64
s_xn:   ld a,(hl)
        ld (de),a
        inc de
        inc l
        ld a,(hl)
        ld (de),a
        inc de
        inc l
        inc l
        djnz s_xn
        ld hl,t_buf
        ld de,$3F00
        ld bc,$4001             ; 64 bytes, one run
        ld ix,64
        ld iy,64
        ld a,1
        call jt_vwrite
        ld hl,t_buf+64
        ld de,$3F80
        ld bc,$8001             ; 128 bytes, one run
        ld ix,128
        ld iy,128
        call jt_vwrite
        ld hl,$C0C1
        ld bc,$3FBE
        ld a,$7F
        pop de
        pop iy
        pop ix
        ld sp,(t_sp)
        ret
; blank: the line event routine $1008 from $1010 on, called from the cave at $1010 with
; interrupts off (line interrupt handler). It works out L, the colour for CRAM entries 0-15,
; as $101A-$1042 does. At Next line T it turns the tilemap and sprites off (NextReg $6B
; bit 7, $15 bit 0, as r1_hw does) with the backdrop (CRAM 16 + register 7) as the fallback
; colour, and writes the first tilemap palette's entries 0-15 in colour L, as cram_set does.
; At line T + 2 it sets colour L as the fallback colour and turns the tilemap and sprites on
; again. With $DF8E = 0 the frame has one line event, at the line in $DF78 when the frame
; interrupt routine wrote it to register 10 (b_r10; the game changes $DF78 before the event
; in some frames), and the SMS shows that line + 2 and + 3 in the backdrop colour and colour
; L from that line + 4: T = b_r10 + 2. r10 has moved the event 2 lines up, so that it comes
; before line T. Else T is the line after the one the event came at. With T below the
; picture it does each step at once. The CRAM writes and the
; display-on write then go through the runtime from $1043, so its CRAM copy and VDP state
; hold what the game wrote; the display-on write finds the display on. Returns L; uses A,
; D, E, H; keeps BC, IX, IY.
; Runtime internals (build/rt/runtime.map): pal43 $E09F, pal_hi_table $E300, pal_lo_table $E340.
B_P43   equ $E09F               ; pal43: the NextReg $43 display bits
B_PHI   equ $E300               ; pal_hi_table: SMS colour -> RRRGGGBB
B_PLO   equ $E340               ; pal_lo_table: SMS colour -> the 9th bit
blank:  ld (t_sp),sp
        ld sp,t_stk
        push bc
        ld e,0
        ld a,($DF90)
        cp $FF
        jr z,b_e
        srl a
        srl a
        ld e,a
b_e:    ld d,0
        ld hl,$106B
        ld a,($DF95)
        cp 3
        jr nz,b_t
        ld hl,$1066
b_t:    add hl,de
        ld a,(hl)
        ld (b_l),a
        ld bc,$243B
        ld a,(b_r10)            ; the event's line, from r10 (one event a frame)
        cp $C1
        jr nc,b_ev
        add a,2
        jr b_set
b_ev:   call b_line             ; a later event of the frame: the line it came at
        cp 192
        jr nc,b_now
        inc a
        jr b_set
b_now:  xor a                   ; below the picture: no wait
b_set:  ld (b_t1),a
        add a,2
        ld (b_t2),a
        ld a,$6B
        call b_rd
        ld (b_6b),a
        and $7E                 ; tilemap off
        ld d,a
        ld a,$15
        call b_rd
        ld (b_15),a
        and $FE                 ; sprites off
        ld e,a
        ld a,(b_t1)
        call b_wait
        ld a,d
        nextreg $6B,a
        ld a,e
        nextreg $15,a
        ld a,(vdp_regs+7)
        and $0F
        add a,16
        ld e,a
        ld d,0
        ld hl,cram
        add hl,de
        ld a,(hl)
        call b_hi
        nextreg $4A,a           ; the backdrop
        ld a,(B_P43)
        or %00110000            ; the first tilemap palette
        nextreg $43,a
        nextreg $40,0
        ld a,(b_l)
        call b_hi
        ld d,a
        ld a,(b_l)
        and $3F
        add a,B_PLO&255
        ld l,a
        ld h,B_PLO>>8
        ld e,(hl)
        ld h,16
b_pal:  ld a,d
        nextreg $44,a
        ld a,e
        nextreg $44,a
        dec h
        jr nz,b_pal
        ld a,(b_6b)
        ld e,a
        ld a,(b_15)
        ld h,a
        ld a,(b_t2)
        call b_wait
        ld a,d
        nextreg $4A,a           ; colour L shows where tiles are transparent
        ld a,e
        nextreg $6B,a
        ld a,h
        nextreg $15,a
        ld a,(b_l)
        ld l,a
        pop bc
        ld sp,(t_sp)
        ret
; Waits until the Next's video line (low byte) is A or more. BC = $243B; keeps D, E, H.
b_wait: ld l,a
        ld a,$1F
        out (c),a
        inc b
b_wl:   in a,(c)
        cp l
        jr c,b_wl
        dec b
        ret
; A = the Next's video line, 255 from line 256 on. BC = $243B.
b_line: ld a,$1E
        call b_rd
        rrca
        ld a,255
        ret c
        ld a,$1F
; A = NextReg A. BC = $243B.
b_rd:   out (c),a
        inc b
        in a,(c)
        dec b
        ret
; A = the RRRGGGBB colour of SMS colour A.
b_hi:   and $3F
        add a,B_PHI&255
        ld l,a
        ld h,B_PHI>>8
        ld a,(hl)
        ret
; r10: the frame interrupt routine's register 10 write at $4211 (LD A,($DF78) : OUT ($BF),A),
; with interrupts off. In the levels that reach $1008 ($D90F = $48 or $80) with $DF8E = 0,
; the line event at $DF78 runs $1008 and is the frame's only one: the runtime gets the event
; about 2 lines later than the SMS's display-off write comes, so r10 writes $DF78 - 2 and
; blank waits for the line, which r10 keeps in b_r10. The next event, at about twice that line,
; is past the picture as on the SMS. Every other case writes $DF78 and sets b_r10 to $FF.
; Leaves A as the game's code does; keeps the other registers.
r10:    ld (t_sp),sp
        ld sp,t_stk
        ld a,($D90F)
        cp $48
        jr z,r_lv
        cp $80
        jr nz,r_no
r_lv:   ld a,($DF8E)
        or a
        jr nz,r_no
        ld a,($DF78)
        cp 2
        jr c,r_no
        cp $C1
        jr nc,r_no
        ld (b_r10),a
        sub 2
        jr r_out
r_no:   ld a,$FF
        ld (b_r10),a
        ld a,($DF78)
r_out:  ld sp,(t_sp)
        rst $00
        db $05                  ; OUT ($BF),A (port class 5) through the runtime
        ret
b_l:    db 0
b_r10:  db $FF
b_6b:   db 0
b_t1:   db 0
b_t2:   db 0
b_15:   db 0
t_sp:   dw 0
t_hl:   dw 0
t_de:   dw 0
t_lastc: dw 0
t_map:  db 0
t_buf:  ds 192
        ds 64
t_stk:
endpage
