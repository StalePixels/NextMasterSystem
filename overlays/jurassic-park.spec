# Jurassic Park (Europe, Brazil) (En), CRC32 0667ED9F, 512K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from sitescan output with reference logs (the 60-second sweep and a
# 180-second run), then decided by hand.
#
# Decisions:
# - RST $28 is free ($FF bytes): the io vector. The game uses RST $08 and RST $18 only.
# - $0038 is JP $C0F0: the interrupt handler runs from RAM. The game copies it from $0182 with
#   the LDI chain at $1376 (called at $00EA). The site at $0183 (IN A,($BF)) is patched in the
#   cart, and the copy takes the RST and its inline byte to RAM. The handler goes on to $01EE
#   (frame) or to the line handler whose address the game keeps at $C0F9.
# - Line interrupts: the frame path ($01EE) sets register 10 and the address of the first line
#   handler at $C0F9, and each line handler stores the next one there. The scanner reaches them
#   through the reference logs and the handler addresses stored at $C0F9, given as entries
#   (scratchpad entries list in the game file).
# - Sites by hand, judged from the code around them (no path or recording reaches them): the
#   scroll routine $17ED and the name table writer at $1941 in bank 0; the VDP writers in bank 24
#   (slot 1 code, $4000) and bank 26; the mapper stores in bank 26.
# - $0343 and $0362, the sprite table uploads, as far calls into page 0 (sat). $0362 writes the
#   table in a rotated order that cycles the sprites (n = ($C6C1)): the Y bytes of sprites 0 to
#   n-1 forward from $C600, the rest backwards from $C63F, and the X and tile pairs the same way
#   from $C640 and $C6BE. It jumps into the middle of the unrolled OUTI and OUTD chains at
#   $0E48-$1149 by JP (IY). Through the runtime a call took up to 1.3 frames in the frame
#   handler's state 3 ($049C): the handler ran into the next picture, its V counter wait at $04DF
#   ended at once, the line interrupts that set the parallax bands came at the wrong lines (one
#   frame in about seven of the jeep stage tore), and the game stepped every 2.2 to 2.3 frames,
#   not 2. The page builds the 192 bytes in order and writes them with jt_vwrite. No caller uses
#   the registers the chains leave.
# - $1651, the player's tile upload in $1635 (320 bytes to VRAM $0040), as a far call into page 0
#   (tiles_up). With bit 0 of ($C1D0) set it writes each byte through the table at $CD00 by the
#   unrolled chain at $114B, one OUT a byte. In the Triceratops boss stage (stage $0F) that took
#   about 66,000 runtime cycles in the frame handler of state $15, which then ran past SMS line 3:
#   the first line event waited for it, every band split of the frame came 40 to 56 lines late,
#   and the frame showed blue cells in the leaves and a second Triceratops. The page writes the
#   first 192 bytes twice, 512 tile bytes in all, so the runtime converts the ten tiles at the end
#   of the write, in the game's frame handler, and not in the once-a-frame work before line 3.
# - hsplit: the line handlers of the action stages write register 8 for bands with other map
#   columns than the frame's (the T-rex of stage $13 and the Triceratops of stage $0F).
# - $093A, in the line handler routine $0938 of stage $0F: LD HL,$FFFF : LD A,(HL) : LD (HL),$17
#   maps bank $17 for the boss's name table rows. The LD (HL),n mapper code takes n below 16, so
#   a call to a cave in the free bytes at $0051 (after the VDP register table at $003B) does
#   LD A,($FFFF) and the mapper write with inline code $14.
# - $05F8, the jeep stages' last line handler: it wrote register 0 = $26 (line interrupts off)
#   before register 8, and the runtime gives a register 8 write with line interrupts off to the
#   next frame, so the road band scrolled with the band above. The block writes register 8 first.
# - $05C4, the line handler $05BD: its four OUTs as single traps. As one run the register 8 write
#   took effect 4 lines after the line event, against 2 for the other handlers.
name Jurassic Park
cart 0667ED9F
hz 50		; No-Intro regions Europe, Brazil
hsplit
vector 28 io
asm 00004 2   ; IM 1 -> IM 2
    im 2
endasm
site 0000A   ; OUT ($BF),A
site 0000F   ; OUT ($BF),A
site 0001A   ; OUT ($BF),A
site 0001D   ; OUT ($BF),A
site 00093   ; IN A,($7E)
site 0009D   ; IN A,($BF)
site 0009F   ; IN A,($BF)
site 000AB   ; IN A,($BF)
site 000B9   ; OUT ($3F),A
site 000D4   ; OUT ($BF),A
site 000D8   ; OUT ($BF),A
site 000DF   ; OUT ($BE),A
site 000ED   ; IN A,($BF)
site 00183   ; IN A,($BF)
site 002D0   ; OUT ($BF),A
site 002D4   ; OUT ($BF),A
site 002D8   ; OUT ($BF),A
site 002DC   ; OUT ($BF),A
site 002E0   ; OUT ($BF),A
site 002E4   ; OUT ($BF),A
site 00307   ; OUT ($BF),A
site 0030B   ; OUT ($BF),A
site 00310   ; IN A,($DD)
site 0033C   ; OUT ($BF),A
site 00340   ; OUT ($BF),A
site 0034B   ; OUT ($BF),A
site 00355   ; OUT ($BF),A
site 00359   ; OUT ($BF),A
site 0036A   ; OUT ($BF),A
site 003A0   ; OUT ($BF),A
site 003A4   ; OUT ($BF),A
site 00422   ; OUT ($BF),A
site 00426   ; OUT ($BF),A
site 0042A   ; OUT ($BF),A
site 0042E   ; OUT ($BF),A
site 00432   ; OUT ($BF),A
site 00436   ; OUT ($BF),A
site 0047F   ; OUT ($BF),A
site 00483   ; OUT ($BF),A
site 00488   ; OUT ($BE),A
site 0048A   ; IN A,($7E)
site 00493   ; OUT ($BF),A
site 00497   ; OUT ($BF),A
site 0049F   ; OUT ($BF),A
site 004A3   ; OUT ($BF),A
site 004A7   ; OUT ($BF),A
site 004AB   ; OUT ($BF),A
site 004AF   ; OUT ($BF),A
site 004B3   ; OUT ($BF),A
site 004D4   ; OUT ($BF),A
site 004D8   ; OUT ($BF),A
site 004DD   ; OUT ($BE),A
site 004DF   ; IN A,($7E)
site 004E8   ; OUT ($BF),A
site 004EC   ; OUT ($BF),A
site 00506   ; OUT ($BF),A
site 0050A   ; OUT ($BF),A
site 0050E   ; OUT ($BF),A
site 00512   ; OUT ($BF),A
site 00516   ; OUT ($BF),A
site 0051A   ; OUT ($BF),A
site 00531   ; OUT ($BF),A
site 00535   ; OUT ($BF),A
site 0053A   ; OUT ($BE),A
site 0053C   ; IN A,($7E)
site 00545   ; OUT ($BF),A
site 00549   ; OUT ($BF),A
site 0055D   ; OUT ($BF),A
site 00561   ; OUT ($BF),A
site 00566   ; OUT ($BE),A
site 0056B   ; OUT ($BF),A
site 0056F   ; OUT ($BF),A
site 00573   ; OUT ($BF),A
site 00577   ; OUT ($BF),A
site 00587   ; OUT ($BF),A
site 0058B   ; OUT ($BF),A
site 00593   ; OUT ($BF),A
site 00597   ; OUT ($BF),A
site 005A7   ; OUT ($BF),A
site 005AB   ; OUT ($BF),A
site 005B3   ; OUT ($BF),A
site 005B7   ; OUT ($BF),A
site 005EE   ; OUT ($BF),A
site 005F2   ; OUT ($BF),A
site 00623   ; OUT ($BF),A
site 00627   ; OUT ($BF),A
site 0062C   ; OUT ($BE),A
site 00631   ; OUT ($BF),A
site 00635   ; OUT ($BF),A
site 00639   ; OUT ($BF),A
site 0063D   ; OUT ($BF),A
site 0064D   ; OUT ($BF),A
site 00651   ; OUT ($BF),A
site 00659   ; OUT ($BF),A
site 0065D   ; OUT ($BF),A
site 0066D   ; OUT ($BF),A
site 00671   ; OUT ($BF),A
site 00679   ; OUT ($BF),A
site 0067D   ; OUT ($BF),A
site 0068D   ; OUT ($BF),A
site 00691   ; OUT ($BF),A
site 00695   ; OUT ($BF),A
site 00699   ; OUT ($BF),A
site 006A9   ; OUT ($BF),A
site 006AD   ; OUT ($BF),A
site 006B5   ; OUT ($BF),A
site 006B9   ; OUT ($BF),A
site 006BE   ; OUT ($BF),A
site 006C2   ; OUT ($BF),A
site 006E5   ; IN A,($7E)
site 00703   ; IN A,($7E)
site 0071D   ; IN A,($7E)
site 0072B   ; OUT ($BF),A
site 0072F   ; OUT ($BF),A
site 00735   ; OUT ($BF),A
site 00739   ; OUT ($BF),A
site 0073D   ; OUT ($BF),A
site 00741   ; OUT ($BF),A
site 00744   ; OUT ($BF),A
site 00748   ; OUT ($BF),A
site 00768   ; IN A,($7E)
site 00771   ; OUT ($BF),A
site 00775   ; OUT ($BF),A
site 0077E   ; OUT ($BF),A
site 00782   ; OUT ($BF),A
site 00788   ; OUT ($BF),A
site 0078C   ; OUT ($BF),A
site 00790   ; OUT ($BF),A
site 00794   ; OUT ($BF),A
site 00797   ; OUT ($BF),A
site 0079B   ; OUT ($BF),A
site 007CA   ; IN A,($7E)
site 007D3   ; OUT ($BF),A
site 007D7   ; OUT ($BF),A
site 007E0   ; OUT ($BF),A
site 007E4   ; OUT ($BF),A
site 007EA   ; OUT ($BF),A
site 007EE   ; OUT ($BF),A
site 007F2   ; OUT ($BF),A
site 007F6   ; OUT ($BF),A
site 007F9   ; OUT ($BF),A
site 007FD   ; OUT ($BF),A
site 00812   ; IN A,($7E)
site 0081B   ; OUT ($BF),A
site 0081F   ; OUT ($BF),A
site 00828   ; OUT ($BF),A
site 0082C   ; OUT ($BF),A
site 00836   ; OUT ($BF),A
site 0083A   ; OUT ($BF),A
site 00843   ; OUT ($BF),A
site 00847   ; OUT ($BF),A
site 0084A   ; OUT ($BF),A
site 0084E   ; OUT ($BF),A
site 0095C   ; OUT (C),E
site 0095E   ; OUT (C),D
site 00968   ; OUT ($BE),A
site 00973   ; OUTI
site 00A17   ; OUT ($BF),A
site 00A1B   ; OUT ($BF),A
site 00A22   ; OUT ($BF),A
site 00A26   ; OUT ($BF),A
site 00A30   ; OUT ($BF),A
site 00A34   ; OUT ($BF),A
site 00A39   ; OUT ($BF),A
site 00A3D   ; OUT ($BF),A
site 00A9A   ; OUT ($BF),A
site 00A9E   ; OUT ($BF),A
site 00AA1   ; OUT ($BF),A
site 00AA5   ; OUT ($BF),A
site 00AA8   ; OUT ($BF),A
site 00AAC   ; OUT ($BF),A
site 00AAF   ; OUT ($BF),A
site 00AB3   ; OUT ($BF),A
site 00AB6   ; OUT ($BF),A
site 00ABA   ; OUT ($BF),A
site 00AE3   ; IN A,($DC)
site 00C79   ; OUT ($BE),A
site 00C7E   ; OUT ($BE),A
site 00C8B   ; OUTI
site 00C8D   ; OUTI
site 00C9E   ; OUT ($BF),A
site 00CA3   ; OUT ($BF),A
site 00CA9   ; OUTI
site 00CAD   ; OUTI
site 00CDD   ; OUT ($BF),A
site 00CE2   ; OUT ($BF),A
site 00CE9   ; OUTI
site 00CED   ; OUTI
site 00CF8   ; OUT ($BF),A
site 00CFD   ; OUT ($BF),A
site 00D04   ; OUTI
site 00D08   ; OUTI
site 00D5E   ; OUT ($BF),A
site 00D62   ; OUT ($BF),A
site 00D84   ; OUT (C),H
site 00D8A   ; OUT (C),L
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
site 00F00   ; OUTI
site 00F02   ; OUTI
site 00F04   ; OUTI
site 00F06   ; OUTI
site 00F08   ; OUTI
site 00F0A   ; OUTI
site 00F0C   ; OUTI
site 00F0E   ; OUTI
site 00F10   ; OUTI
site 00F12   ; OUTI
site 00F14   ; OUTI
site 00F16   ; OUTI
site 00F18   ; OUTI
site 00F1A   ; OUTI
site 00F1C   ; OUTI
site 00F1E   ; OUTI
site 00F20   ; OUTI
site 00F22   ; OUTI
site 00F24   ; OUTI
site 00F26   ; OUTI
site 00F28   ; OUTI
site 00F2A   ; OUTI
site 00F2C   ; OUTI
site 00F2E   ; OUTI
site 00F30   ; OUTI
site 00F32   ; OUTI
site 00F34   ; OUTI
site 00F36   ; OUTI
site 00F38   ; OUTI
site 00F3A   ; OUTI
site 00F3C   ; OUTI
site 00F3E   ; OUTI
site 00F40   ; OUTI
site 00F42   ; OUTI
site 00F44   ; OUTI
site 00F46   ; OUTI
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
site 00FB5   ; OUTD
site 00FB7   ; OUTD
site 00FB9   ; OUTD
site 00FBB   ; OUTD
site 00FBD   ; OUTD
site 00FBF   ; OUTD
site 00FC1   ; OUTD
site 00FC3   ; OUTD
site 00FC5   ; OUTD
site 00FC7   ; OUTD
site 00FCA   ; OUTI
site 00FCC   ; OUTD
site 00FD0   ; OUTI
site 00FD2   ; OUTD
site 00FD6   ; OUTI
site 00FD8   ; OUTD
site 00FDC   ; OUTI
site 00FDE   ; OUTD
site 00FE2   ; OUTI
site 00FE4   ; OUTD
site 00FE8   ; OUTI
site 00FEA   ; OUTD
site 00FEE   ; OUTI
site 00FF0   ; OUTD
site 00FF4   ; OUTI
site 00FF6   ; OUTD
site 00FFA   ; OUTI
site 00FFC   ; OUTD
site 01000   ; OUTI
site 01002   ; OUTD
site 01006   ; OUTI
site 01008   ; OUTD
site 0100C   ; OUTI
site 0100E   ; OUTD
site 01012   ; OUTI
site 01014   ; OUTD
site 01018   ; OUTI
site 0101A   ; OUTD
site 0101E   ; OUTI
site 01020   ; OUTD
site 01024   ; OUTI
site 01026   ; OUTD
site 0102A   ; OUTI
site 0102C   ; OUTD
site 01030   ; OUTI
site 01032   ; OUTD
site 01036   ; OUTI
site 01038   ; OUTD
site 0103C   ; OUTI
site 0103E   ; OUTD
site 01042   ; OUTI
site 01044   ; OUTD
site 01048   ; OUTI
site 0104A   ; OUTD
site 0104E   ; OUTI
site 01050   ; OUTD
site 01054   ; OUTI
site 01056   ; OUTD
site 0105A   ; OUTI
site 0105C   ; OUTD
site 01060   ; OUTI
site 01062   ; OUTD
site 01066   ; OUTI
site 01068   ; OUTD
site 0106C   ; OUTI
site 0106E   ; OUTD
site 01072   ; OUTI
site 01074   ; OUTD
site 01078   ; OUTI
site 0107A   ; OUTD
site 0107E   ; OUTI
site 01080   ; OUTD
site 01084   ; OUTI
site 01086   ; OUTD
site 0108A   ; OUTI
site 0108C   ; OUTD
site 01090   ; OUTI
site 01092   ; OUTD
site 01096   ; OUTI
site 01098   ; OUTD
site 0109C   ; OUTI
site 0109E   ; OUTD
site 010A2   ; OUTI
site 010A4   ; OUTD
site 010A8   ; OUTI
site 010AA   ; OUTD
site 010AE   ; OUTI
site 010B0   ; OUTD
site 010B4   ; OUTI
site 010B6   ; OUTD
site 010BA   ; OUTI
site 010BC   ; OUTD
site 010C0   ; OUTI
site 010C2   ; OUTD
site 010C6   ; OUTI
site 010C8   ; OUTD
site 010CC   ; OUTI
site 010CE   ; OUTD
site 010D2   ; OUTI
site 010D4   ; OUTD
site 010D8   ; OUTI
site 010DA   ; OUTD
site 010DE   ; OUTI
site 010E0   ; OUTD
site 010E4   ; OUTI
site 010E6   ; OUTD
site 010EA   ; OUTI
site 010EC   ; OUTD
site 010F0   ; OUTI
site 010F2   ; OUTD
site 010F6   ; OUTI
site 010F8   ; OUTD
site 010FC   ; OUTI
site 010FE   ; OUTD
site 01102   ; OUTI
site 01104   ; OUTD
site 01108   ; OUTI
site 0110A   ; OUTD
site 0110E   ; OUTI
site 01110   ; OUTD
site 01114   ; OUTI
site 01116   ; OUTD
site 0111A   ; OUTI
site 0111C   ; OUTD
site 01120   ; OUTI
site 01122   ; OUTD
site 01126   ; OUTI
site 01128   ; OUTD
site 0112C   ; OUTI
site 0112E   ; OUTD
site 01132   ; OUTI
site 01134   ; OUTD
site 01138   ; OUTI
site 0113A   ; OUTD
site 0113E   ; OUTI
site 01140   ; OUTD
site 01144   ; OUTI
site 01146   ; OUTD
site 0114D   ; OUT ($BE),A
site 01152   ; OUT ($BE),A
site 01157   ; OUT ($BE),A
site 0115C   ; OUT ($BE),A
site 01161   ; OUT ($BE),A
site 01166   ; OUT ($BE),A
site 0116B   ; OUT ($BE),A
site 01170   ; OUT ($BE),A
site 01175   ; OUT ($BE),A
site 0117A   ; OUT ($BE),A
site 0117F   ; OUT ($BE),A
site 01184   ; OUT ($BE),A
site 01189   ; OUT ($BE),A
site 0118E   ; OUT ($BE),A
site 01193   ; OUT ($BE),A
site 01198   ; OUT ($BE),A
site 0119D   ; OUT ($BE),A
site 011A2   ; OUT ($BE),A
site 011A7   ; OUT ($BE),A
site 011AC   ; OUT ($BE),A
site 011B1   ; OUT ($BE),A
site 011B6   ; OUT ($BE),A
site 011BB   ; OUT ($BE),A
site 011C0   ; OUT ($BE),A
site 011C5   ; OUT ($BE),A
site 011CA   ; OUT ($BE),A
site 011CF   ; OUT ($BE),A
site 011D4   ; OUT ($BE),A
site 011D9   ; OUT ($BE),A
site 011DE   ; OUT ($BE),A
site 011E3   ; OUT ($BE),A
site 011E8   ; OUT ($BE),A
site 011ED   ; OUT ($BE),A
site 011F2   ; OUT ($BE),A
site 011F7   ; OUT ($BE),A
site 011FC   ; OUT ($BE),A
site 01201   ; OUT ($BE),A
site 01206   ; OUT ($BE),A
site 0120B   ; OUT ($BE),A
site 01210   ; OUT ($BE),A
site 01215   ; OUT ($BE),A
site 0121A   ; OUT ($BE),A
site 0121F   ; OUT ($BE),A
site 01224   ; OUT ($BE),A
site 01229   ; OUT ($BE),A
site 0122E   ; OUT ($BE),A
site 01233   ; OUT ($BE),A
site 01238   ; OUT ($BE),A
site 0123D   ; OUT ($BE),A
site 01242   ; OUT ($BE),A
site 01247   ; OUT ($BE),A
site 0124C   ; OUT ($BE),A
site 01251   ; OUT ($BE),A
site 01256   ; OUT ($BE),A
site 0125B   ; OUT ($BE),A
site 01260   ; OUT ($BE),A
site 01265   ; OUT ($BE),A
site 0126A   ; OUT ($BE),A
site 0126F   ; OUT ($BE),A
site 01274   ; OUT ($BE),A
site 01279   ; OUT ($BE),A
site 0127E   ; OUT ($BE),A
site 01283   ; OUT ($BE),A
site 01288   ; OUT ($BE),A
site 01390   ; INI
site 01392   ; INI
site 01394   ; INI
site 01396   ; INI
site 01398   ; INI
site 0139A   ; INI
site 0139C   ; INI
site 0139E   ; INI
site 013A0   ; INI
site 013A2   ; INI
site 013A4   ; INI
site 013A6   ; INI
site 013A8   ; INI
site 013AA   ; INI
site 013AC   ; INI
site 013AE   ; INI
site 013B0   ; INI
site 013B2   ; INI
site 013B4   ; INI
site 013B6   ; INI
site 013B8   ; INI
site 013BA   ; INI
site 013BC   ; INI
site 013BE   ; INI
site 013C0   ; INI
site 013C2   ; INI
site 013C4   ; INI
site 013C6   ; INI
site 013C8   ; INI
site 013CA   ; INI
site 013CC   ; INI
site 013CE   ; INI
site 013D0   ; INI
site 013D2   ; INI
site 013D4   ; INI
site 013D6   ; INI
site 013D8   ; INI
site 013DA   ; INI
site 013DC   ; INI
site 013DE   ; INI
site 013E0   ; INI
site 013E2   ; INI
site 013E4   ; INI
site 013E6   ; INI
site 013E8   ; INI
site 013EA   ; INI
site 013EC   ; INI
site 013EE   ; INI
site 013F0   ; INI
site 013F2   ; INI
site 013F4   ; INI
site 013F6   ; INI
site 013F8   ; INI
site 013FA   ; INI
site 013FC   ; INI
site 013FE   ; INI
site 01400   ; INI
site 01402   ; INI
site 01404   ; INI
site 01406   ; INI
site 01408   ; INI
site 0140A   ; INI
site 0140C   ; INI
site 0140E   ; INI
site 015D8   ; OUT ($BE),A
site 015DD   ; OUT ($BE),A
site 015E3   ; OUT ($BE),A
site 015E8   ; OUT ($BE),A
site 015F1   ; OUT ($BE),A
site 015F6   ; OUT ($BE),A
site 016BC   ; OUT ($BF),A
site 016C2   ; OUT ($BF),A
site 016D2   ; OUT ($BF),A
site 016D8   ; OUT ($BF),A
site 0177D   ; OUT ($BF),A
site 01781   ; OUT ($BF),A
site 01784   ; OUT ($BF),A
site 01788   ; OUT ($BF),A
site 0178C   ; OUT ($BF),A
site 01790   ; OUT ($BF),A
site 017C3   ; OUT ($BF),A
site 017C7   ; OUT ($BF),A
site 017D1   ; OUT ($BF),A
site 017D5   ; OUT ($BF),A
site 017DB   ; OUT ($BF),A
site 017DF   ; OUT ($BF),A
site 017E6   ; OUT ($BF),A
site 017EA   ; OUT ($BF),A
otir 60ED1   ; OUTI
site 610DB   ; OUT ($BE),A
site 64062   ; OUT ($BF),A
site 64066   ; OUT ($BF),A
site 6413B   ; OUT ($BF),A
site 6413F   ; OUT ($BF),A
site 64142   ; OUT ($BF),A
site 64146   ; OUT ($BF),A
site 645B2   ; OUT ($BF),A
site 645B6   ; OUT ($BF),A
site 645CE   ; OUT ($BF),A
site 645D2   ; OUT ($BF),A
site 645E1   ; OUT ($BF),A
site 645E5   ; OUT ($BF),A
site 645F5   ; OUT ($BF),A
site 645F9   ; OUT ($BF),A
site 679B3   ; OUT (C),E
site 679B5   ; OUT (C),D
site 679B7   ; OUT ($BE),A
site 679C6   ; OUT (C),E
site 679C8   ; OUT (C),D
site 679CA   ; OUT ($BE),A
site 679D6   ; OUT (C),E
site 679D8   ; OUT (C),D
site 679E4   ; OUT ($BE),A
site 67A0B   ; OUT (C),L
site 67A0D   ; OUT (C),H
site 67A12   ; IN A,($BE)
site 67A16   ; OUT (C),E
site 67A18   ; OUT (C),D
site 67A1A   ; OUT ($BE),A
site 67A89   ; OUT ($BF),A
site 67A8C   ; OUT ($BF),A
site 67A8F   ; OUT ($BE),A
site 67AC0   ; OUT (C),L
site 67AC2   ; OUT (C),H
site 67AC8   ; IN A,($BE)
site 67ACC   ; OUT (C),E
site 67ACE   ; OUT (C),D
site 67AD0   ; OUT ($BE),A
site 67B20   ; OUT ($BF),A
site 67B25   ; OUT ($BF),A
site 67B28   ; OUT ($BE),A
site 7800D   ; OUT ($7F),A
site 78011   ; OUT ($7F),A
site 78015   ; OUT ($7F),A
site 78019   ; OUT ($7F),A
site 7801D   ; OUT ($7F),A
site 78021   ; OUT ($7F),A
site 78031   ; OUT ($7F),A
site 78035   ; OUT ($7F),A
site 78039   ; OUT ($7F),A
site 78044   ; OUT ($7F),A
site 78048   ; OUT ($7F),A
site 7804C   ; OUT ($7F),A
site 798EB   ; OUT ($7F),A
site 798EF   ; OUT ($7F),A
site 798F3   ; OUT ($7F),A
site 798F7   ; OUT ($7F),A
site 798FB   ; OUT ($7F),A
site 798FF   ; OUT ($7F),A
site 7990F   ; OUT ($7F),A
site 79913   ; OUT ($7F),A
site 79917   ; OUT ($7F),A
site 79922   ; OUT ($7F),A
site 79926   ; OUT ($7F),A
site 7992A   ; OUT ($7F),A
site 7C1E2   ; OUT ($7F),A
site 7C308   ; OUT ($7F),A
site 7C4A9   ; OTIR
site 7C5C1   ; OUT ($7F),A
site 7C5CB   ; OUT ($7F),A
site 7C5E8   ; OUT ($7F),A
site 7C6EC   ; OUT ($7F),A
site 7C76B   ; OUT ($7F),A
site 7C80D   ; OUT ($7F),A
site 7C816   ; OUT ($7F),A
site 7C826   ; OUT ($7F),A
site 7C88C   ; OUT ($7F),A
site 7C8A9   ; OUT ($7F),A
mapldk 0006F   # LD HL,$FFFC; LD (HL),$00
maphl 00075   # LD (HL),$00, HL = $FFFD
maphl 00078   # LD (HL),$01, HL = $FFFE
maphl 0007B   # LD (HL),$02, HL = $FFFF
mapst 0007F   ; LD ($FFFF),A
mapst 000C1   ; LD ($FFFF),A
mapst 00106   ; LD ($FFFF),A
mapst 00169   ; LD ($FFFE),A
mapst 00240   ; LD ($FFFF),A
mapsthl 00267   ; LD ($FFFE),HL
mapst 00465   ; LD ($FFFF),A
mapst 004CC   ; LD ($FFFE),A
mapst 00983   ; LD ($FFFF),A
mapst 00D9E   ; LD ($FFFE),A
mapstbc 00DA5   ; LD ($FFFE),BC
mapst 00DB1   ; LD ($FFFE),A
mapstbc 00DB8   ; LD ($FFFE),BC
mapst 00DC0   ; LD ($FFFF),A
mapst 00E06   ; LD ($FFFE),A
mapstbc 00E0D   ; LD ($FFFE),BC
mapst 01449   ; LD ($FFFF),A
mapst 01459   ; LD ($FFFF),A
mapst 01469   ; LD ($FFFF),A
mapst 0147B   ; LD ($FFFE),A
mapsthl 01482   ; LD ($FFFE),HL
mapst 0148C   ; LD ($FFFE),A
mapsthl 01493   ; LD ($FFFE),HL
mapst 015FB   ; LD ($FFFF),A
mapst 01647   ; LD ($FFFF),A
mapst 0167D   ; LD ($FFFF),A
mapst 016A3   ; LD ($FFFF),A
mapst 0170A   ; LD ($FFFF),A
mapst 01717   ; LD ($FFFF),A
mapst 01722   ; LD ($FFFF),A
mapst 01736   ; LD ($FFFE),A
mapsthl 0173D   ; LD ($FFFE),HL
mapst 01747   ; LD ($FFFE),A
mapsthl 0174E   ; LD ($FFFE),HL
mapst 0179B   ; LD ($FFFE),A
mapsthl 017A2   ; LD ($FFFE),HL
mapst 017B2   ; LD ($FFFE),A
mapsthl 017B9   ; LD ($FFFE),HL
mapst 018E1   ; LD ($FFFE),A
mapsthl 018E8   ; LD ($FFFE),HL
mapst 018F2   ; LD ($FFFE),A
mapsthl 018F9   ; LD ($FFFE),HL
mapst 01A11   ; LD ($FFFF),A
mapst 01A48   ; LD ($FFFF),A
mapst 01B6D   ; LD ($FFFF),A
mapst 01DFD   ; LD ($FFFF),A
mapst 01E2A   ; LD ($FFFE),A
mapst 01E31   ; LD ($FFFE),A
mapst 01E3B   ; LD ($FFFE),A
mapst 01E42   ; LD ($FFFE),A
mapst 01E4C   ; LD ($FFFE),A
mapst 01E53   ; LD ($FFFE),A
mapst 01E5D   ; LD ($FFFE),A
mapst 01E64   ; LD ($FFFE),A
mapst 01E6E   ; LD ($FFFE),A
mapst 01E75   ; LD ($FFFE),A
mapst 01E84   ; LD ($FFFE),A
mapsthl 01E8B   ; LD ($FFFE),HL
mapst 01FB9   ; LD ($FFFF),A
mapst 02915   ; LD ($FFFF),A
mapst 07DC2   ; LD ($FFFF),A
mapst 07DD9   ; LD ($FFFF),A
mapst 07EA9   ; LD ($FFFF),A
mapst 6007A   ; LD ($FFFF),A
mapst 60088   ; LD ($FFFF),A
mapst 600AA   ; LD ($FFFF),A
mapst 6015C   ; LD ($FFFF),A
mapst 60515   ; LD ($FFFF),A
mapst 60543   ; LD ($FFFF),A
mapst 60566   ; LD ($FFFF),A
mapst 6058C   ; LD ($FFFF),A
mapst 6084C   ; LD ($FFFF),A
mapst 60865   ; LD ($FFFF),A
mapst 60998   ; LD ($FFFF),A
mapst 60A0D   ; LD ($FFFF),A
mapst 60ADA   ; LD ($FFFC),A
mapst 60B01   ; LD ($FFFC),A
mapst 60B58   ; LD ($FFFF),A
mapst 60D4D   ; LD ($FFFF),A
mapst 61100   ; LD ($FFFF),A
mapst 61106   ; LD ($FFFF),A
mapst 61129   ; LD ($FFFF),A
mapst 61173   ; LD ($FFFF),A
mapst 6125B   ; LD ($FFFF),A
mapst 61492   ; LD ($FFFF),A
mapst 6160B   ; LD ($FFFF),A
mapst 623CC   ; LD ($FFFF),A
mapst 623E4   ; LD ($FFFF),A
mapst 623EA   ; LD ($FFFF),A
mapst 624E1   ; LD ($FFFF),A
mapst 62570   ; LD ($FFFF),A
mapst 629C4   ; LD ($FFFF),A
mapst 629D2   ; LD ($FFFF),A
mapst 629E0   ; LD ($FFFF),A
mapst 62C48   ; LD ($FFFF),A
mapst 64042   ; LD ($FFFF),A
mapst 640EE   ; LD ($FFFF),A
mapst 64100   ; LD ($FFFF),A
mapst 6411E   ; LD ($FFFF),A
mapst 6412D   ; LD ($FFFF),A
mapst 641DE   ; LD ($FFFF),A
mapst 64227   ; LD ($FFFF),A
mapst 67A73   ; LD ($FFFF),A
mapst 67AF8   ; LD ($FFFF),A
# Mapper stores found by the byte scan in bytes no path reached:
mapst 00E15   # LD ($FFFF),A; after LD ($C791),A; 32 bytes of valid code before it
mapst 00E3C   # LD ($FFFE),A; after LD A,$19; JP/CALL target from $4AE32; 32 bytes of valid code before it
mapstbc 00E43   # LD ($FFFE),BC; after POP BC; 32 bytes of valid code before it
mapst 014E8   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 02957   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 03B97   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 03FEC   # LD ($FFFF),A; after LD A,$02; JP/CALL target from $25344 $5D33C; 32 bytes of valid code before it
mapst 0422B   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 04EFB   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 606A6   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 606D0   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 60792   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 607B1   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 607D0   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 607EF   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 6080E   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 6082D   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 608BF   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 608DD   # LD ($FFFF),A; after LD A,$03; 32 bytes of valid code before it
mapst 6110C   # LD ($FFFF),A; after another mapper store, LD ($FFFF),A at $61106; 32 bytes of valid code before it
mapst 614B4   # LD ($FFFF),A; after LD A,$09; 32 bytes of valid code before it
mapst 617D2   # LD ($FFFF),A; after LD A,$16; 32 bytes of valid code before it
mapst 623F0   # LD ($FFFF),A; after another mapper store, LD ($FFFF),A at $623EA; 32 bytes of valid code before it
mapst 623F6   # LD ($FFFF),A; after another mapper store, LD ($FFFF),A at $623F0; 32 bytes of valid code before it
mapst 624B6   # LD ($FFFF),A; after POP AF; 32 bytes of valid code before it
mapst 62EBE   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 62F9B   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 62FA6   # LD ($FFFF),A; after LD A,$1E; 32 bytes of valid code before it
mapst 62FCE   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 6303D   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 63059   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 6310D   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 63201   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 6325A   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 63276   # LD ($FFFF),A; after LD A,$0B; 32 bytes of valid code before it
mapst 63290   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 63342   # LD ($FFFF),A; after LD A,$0B; 32 bytes of valid code before it
mapst 6335C   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 633D2   # LD ($FFFF),A; after LD A,$0A; 32 bytes of valid code before it
mapst 633E0   # LD ($FFFF),A; after LD A,$0B; 32 bytes of valid code before it
mapst 633FA   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 63485   # LD ($FFFF),A; after LD A,$0A; 32 bytes of valid code before it
mapst 6349F   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 63534   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 637E6   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 6386F   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 63916   # LD ($FFFF),A; after LD A,$06; 32 bytes of valid code before it
mapst 63A0E   # LD ($FFFF),A; after LD A,($DDA7); 30 bytes of valid code before it
mapst 677E9   # LD ($FFFF),A; after LD A,$10; 32 bytes of valid code before it
mapst 67815   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 68043   # LD ($FFFF),A; after LD A,$1D; 32 bytes of valid code before it
mapst 68051   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 6809C   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 68134   # LD ($FFFF),A; after LD A,$1D; 32 bytes of valid code before it
mapst 68142   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 68162   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 6830D   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 6833E   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 68364   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 6838A   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 68641   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 68655   # LD ($FFFF),A; after LD A,$11; 32 bytes of valid code before it
mapst 686FA   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 6870E   # LD ($FFFF),A; after LD A,$11; 32 bytes of valid code before it
mapst 68AF8   # LD ($FFFF),A; after LD A,$10; 32 bytes of valid code before it
mapst 68BEC   # LD ($FFFF),A; after LD A,$10; 32 bytes of valid code before it
mapst 6923E   # LD ($FFFF),A; after LD A,$11; 32 bytes of valid code before it
mapst 69286   # LD ($FFFF),A; after LD A,$11; 32 bytes of valid code before it
mapst 692FE   # LD ($FFFF),A; after LD A,$11; 32 bytes of valid code before it
mapst 69306   # LD ($FFFF),A; after LD A,$11; 32 bytes of valid code before it
mapst 6939A   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 693EB   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 6946D   # LD ($FFFF),A; after LD A,$1C; 32 bytes of valid code before it
mapst 69496   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 69921   # LD ($FFFF),A; after LD A,$10; 32 bytes of valid code before it
mapst 699B0   # LD ($FFFF),A; after LD A,$10; 32 bytes of valid code before it
mapst 69A2A   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 69B5C   # LD ($FFFF),A; after LD A,$10; 32 bytes of valid code before it
mapst 69BB9   # LD ($FFFF),A; after LD A,$10; 32 bytes of valid code before it
mapst 6AA77   # LD ($FFFF),A; after another mapper store, LD ($FFFF),A at $6AA71; 32 bytes of valid code before it
mapst 6AA7D   # LD ($FFFF),A; after another mapper store, LD ($FFFF),A at $6AA77; 32 bytes of valid code before it
mapst 6AA93   # LD ($FFFF),A; after LD A,$17; 32 bytes of valid code before it
mapst 6AAA6   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
mapst 6AB22   # LD ($FFFF),A; after LD A,$02; 32 bytes of valid code before it
# Sites judged by hand (see Decisions).
site 017F0   ; OUT ($BF),A
site 017F4   ; OUT ($BF),A
site 017FB   ; OUT ($BF),A
site 017FF   ; OUT ($BF),A
site 01962   ; OUTI
site 01966   ; OUTI
site 0197B   ; OUTI
site 0197F   ; OUTI
otir 6073F   ; OUTI; JR NZ,-2 (the sprite table from $DA00)
site 61808   ; OUT ($BF),A
site 6180C   ; OUT ($BF),A
site 6180F   ; OUT ($BE),A
site 6243F   ; OUT (C),L
site 62441   ; OUT (C),H
site 6244A   ; INI
site 62454   ; OUT (C),E
site 62456   ; OUT (C),D
site 62461   ; OUT ($BE),A
site 62473   ; OUT ($BE),A
site 62478   ; OUT ($BE),A
site 6247D   ; OUT ($BE),A
site 6248B   ; OUT (C),L
site 6248D   ; OUT (C),H
site 62496   ; OUT ($BE),A
site 6249B   ; OUT ($BE),A
site 624A0   ; OUT ($BE),A
site 624A5   ; OUT ($BE),A
site 62F00   ; OUT ($BE),A
site 62F05   ; OUT ($BE),A
site 62F1B   ; OUT ($BE),A
site 62F20   ; OUT ($BE),A
site 62F2D   ; OUT ($BE),A
site 62F32   ; OUT ($BE),A
site 633C7   ; OUT ($BF),A
site 633CB   ; OUT ($BF),A
site 6347A   ; OUT ($BF),A
site 6347E   ; OUT ($BF),A
site 63569   ; OUT ($BE),A
site 6356E   ; OUT ($BE),A
site 6357B   ; OUT ($BE),A
site 63581   ; OUT ($BE),A
site 6367B   ; OUT (C),A
site 63A8E   ; OUT ($BE),A
site 63A93   ; OUT ($BE),A
site 63A98   ; OUT ($BE),A
site 63A9D   ; OUT ($BE),A
site 6ABEF   ; OUT ($BE),A
site 6AC48   ; OUT ($BE),A
site 6AC4B   ; OUT ($BE),A
mapst 6A267   ; LD ($FFFF),A
mapst 6A331   ; LD ($FFFF),A
mapst 6A33C   ; LD ($FFFF),A
mapst 6AA71   ; LD ($FFFF),A
asm 00343 6   ; LD C,$BE; LD A,$00; OUT ($BF),A: the sprite table upload as a far call and RET
    rst $28
    db far_io, pg_sat_plain, ent_sat_plain
    ret
endasm
asm 00362 6   ; LD C,$BE; LD A,$00; OUT ($BF),A: the rotated sprite table upload as a far call and RET
    rst $28
    db far_io, pg_sat_rot, ent_sat_rot
    ret
endasm
asm 0093A 7   ; LD HL,$FFFF; LD A,(HL); LD (HL),$17; PUSH AF: the bank $17 mapping as a call to the cave at $0051
    call $0051
    push af
    nop
    nop
    nop
endasm
asm 00051 9   ; free bytes ($FF) after the VDP register table at $003B
    ld a,($ffff)        ; the bank in slot 2, as LD A,(HL) read it
    rst $28
    db $14, $17, 0, 0   ; LD HL,$FFFF : LD (HL),$17
    ret
endasm
asm 005C4 22  ; LD A,($CAF3) .. LD A,$8A; OUT ($BF),A: the line handler $05BD with single traps
    ld a,($caf3)
    dec a
    dec a
    ld ($caf3),a
    rst $28
    db 5                ; OUT ($BF),A
    ld a,$88
    rst $28
    db 5                ; register 8
    ld a,$0f
    rst $28
    db 5
    ld a,$8a
    rst $28
    db 5                ; register 10
endasm
asm 005F8 28  ; LD A,$26; OUT ($BF),A; LD A,$80; OUT ($BF),A; register 8; POP AF; EI; RET
    ld a,($caf5)        ; the bottom band's H scroll, 5 pixels a frame
    dec a
    dec a
    dec a
    dec a
    dec a
    ld ($caf5),a
    rst $28
    db 5                ; OUT ($BF),A
    ld a,$88
    rst $28
    db 5                ; register 8, written while line interrupts are still on
    ld a,$26
    rst $28
    db 5
    ld a,$80
    rst $28
    db 5                ; register 0 = $26: line interrupts off
    pop af
    ei
    ret
endasm
asm 01651 42  ; LD A,$40; OUT ($BF),A x2 .. JP $114B: the player tile upload as a far call and RET
    rst $28
    db far_io, pg_tiles_up, ent_tiles_up
    ret
endasm
page 0 sat_plain sat_rot tiles_up
; The sprite table ($3F00: 64 Y bytes, $3F80: 64 X and tile pairs) from the game's copy at
; $C600-$C6BF, as $0343 (sat_plain, every sprite in order) and $0362 (sat_rot, rotated by
; n = ($C6C1)) write it through the unrolled chains: sprites 0 to n-1 from the start of the copy,
; sprites n to 63 from its end backwards. Runtime internals: jt_vwrite only.
; Returns C = $BE, as the chains leave it; no caller uses the other registers.
sat_plain:
    ld a,64
    jr sat_go
sat_rot:
    ld a,($c6c1)
    cp 65
    jr c,sat_go
    ld a,64
sat_go:
    push ix
    push iy
    ld (nsat),a
    ld de,ybuf
    ld hl,$c600
    or a
    jr z,.y2
    ld c,a
    ld b,0
    ldir                ; Y of sprites 0 to n-1, forward
.y2:
    ld a,(nsat)
    neg
    add a,64
    jr z,.x1
    ld b,a
    ld hl,$c63f
.yb:
    ld a,(hl)           ; Y of sprites n to 63, from $C63F backwards
    ld (de),a
    inc de
    dec hl
    djnz .yb
.x1:
    ld de,xbuf
    ld a,(nsat)
    add a,a
    jr z,.x2
    ld c,a
    ld b,0
    ld hl,$c640
    ldir                ; X and tile of sprites 0 to n-1, forward
.x2:
    ld a,(nsat)
    neg
    add a,64
    jr z,.out
    ld b,a
    ld hl,$c6be
.xb:
    ld a,(hl)           ; X and tile of sprites n to 63, pairs from $C6BE backwards
    ld (de),a
    inc de
    inc hl
    ld a,(hl)
    ld (de),a
    inc de
    dec hl
    dec hl
    dec hl
    djnz .xb
.out:
    ld ix,0
    ld iy,0
    ld hl,ybuf
    ld de,$3f00
    ld bc,$4001         ; one run of 64 bytes
    ld a,1              ; the source as mapped now (this page)
    call jt_vwrite
    ld hl,xbuf
    ld de,$3f80
    ld bc,$8001         ; one run of 128 bytes
    ld a,1
    call jt_vwrite
    pop iy
    pop ix
    ld c,$be
    ret
; The player's tiles ($1635, from its callers in every stage): 320 bytes from HL in slot 2 to
; VRAM $0040, as the game writes them through the unrolled chains. With bit 0 of ($C1D0) set each
; byte goes through the table at $CD00 (the mirror image, the chain at $114B), else straight (the
; OUTI chains at $0E48 and $0EC8). The first 192 bytes are written a second time, the same bytes to
; the same tiles: with 512 tile bytes or more since the last conversion the runtime converts the
; tiles at the end of that write, in the game's frame handler, and not in the once-a-frame work,
; which then ran past SMS line 3 and held the first line event (blue cells in stage $0F's leaves).
; Runtime internals: jt_vwrite, vdp_addr (set to $0180, where the game's chains leave it). No
; caller uses the registers the chains leave.
tiles_up:
    push ix
    push iy
    ld a,($c1d0)
    rrca
    ld a,1              ; the source as mapped now (slot 2, or this page's buffer)
    jr nc,.w
    ld de,tbuf
    ld b,$cd
    ld a,40
    ld (tcnt),a
.f:
    ld c,(hl)
    ld a,(bc)
    ld (de),a
    inc hl
    inc de
    ld c,(hl)
    ld a,(bc)
    ld (de),a
    inc hl
    inc de
    ld c,(hl)
    ld a,(bc)
    ld (de),a
    inc hl
    inc de
    ld c,(hl)
    ld a,(bc)
    ld (de),a
    inc hl
    inc de
    ld c,(hl)
    ld a,(bc)
    ld (de),a
    inc hl
    inc de
    ld c,(hl)
    ld a,(bc)
    ld (de),a
    inc hl
    inc de
    ld c,(hl)
    ld a,(bc)
    ld (de),a
    inc hl
    inc de
    ld c,(hl)
    ld a,(bc)
    ld (de),a
    inc hl
    inc de
    ld a,(tcnt)
    dec a
    ld (tcnt),a
    jr nz,.f
    ld hl,tbuf
    ld a,1
.w:
    ld (tsrc),hl
    ld (tmap),a
    ld de,$0040
    ld bc,$4005         ; five runs of 64 bytes, one after the other
    ld ix,64
    ld iy,64
    call jt_vwrite
    ld hl,(tsrc)        ; the first 192 bytes again: 512 tile bytes in all
    ld a,(tmap)
    ld de,$0040
    ld bc,$4003
    ld ix,64
    ld iy,64
    call jt_vwrite
    ld hl,$0180         ; the VDP address after the game's 320 bytes
    ld (vdp_addr),hl
    pop iy
    pop ix
    ret
tcnt:   db 0
tsrc:   dw 0
tmap:   db 0
tbuf:   ds 320
nsat:   db 0
ybuf:   ds 64
xbuf:   ds 128
endpage

# Jurassic Park (Europe, Brazil).cht, "Infinite Lives" (also "Infinite Lives (Player Levels)" and
# the Action Replay file): RAM $C030 is the lives count; held at 3 the count never falls
poke "Infinite lives"
ar 00C0-3003
endpoke

# Jurassic Park (Europe, Brazil).cht, "Infinite Continues" (also in the Action Replay file):
# RAM $C034 is the continues count; held at 9 the count never falls
poke "Infinite continues"
ar 00C0-3409
endpoke

# Jurassic Park (Europe, Brazil).cht, "Infinite Energy (Action Levels)" (also "Infinite Health"
# and the Action Replay file): RAM $C1EA is the energy on foot, 3 at most; held at 3 hits cost
# nothing
poke "Infinite energy (action)"
ar 00C1-EA03
endpoke

# Jurassic Park (Europe, Brazil).cht, "Infinite Energy (Car)" (also "Infinite Health" and the
# Action Replay file): RAM $CA00 is the energy in the car levels, 3 at most; held at 3 hits
# cost nothing
poke "Infinite energy (car)"
ar 00CA-0003
endpoke

# Jurassic Park (Europe, Brazil).cht, "Infinite Medkit": RAM $C033 is the medkit count; held at
# 9 the count is 9 again after a medkit is used in the pause screen
poke "Infinite medkits"
ar 00C0-3309
endpoke

# Jurassic Park (Europe, Brazil).cht, "Invincibility": changes the cart byte at $2979 from $20
# to $18; the hit timer $DD90 is never set and no hit costs energy
poke "Invincibility"
gg 189-79D-6EA
endpoke
