# Zool - Ninja of the 'Nth' Dimension (Europe), CRC32 9D9D0A5F, 256K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output with a 600 s reference I/O log and the
# entries $0FF8, $109F and $10AA, then decided by hand.
#
# Decisions:
# - $0011-$0037 are $00 filler after the RST $08 routine and no code uses RST $18: $0018 is
#   the io vector. The game uses only RST $08 of its own.
# - The interrupt routine at $0038 reads the VDP status and jumps to $CC9E, a JP that $1355
#   writes into RAM; its target is the frame routine $0FF8 in play (set at $1366) and $109F
#   or $10AA on other screens (set from bank 15 at $9130 and $9141). The scanner reaches them
#   only from those entries.
# - $0100-$02FF is a run of 256 OUTI before the RET at $0300. The palette, sprite and tile
#   writers enter it at even addresses ($0100 from $1087, $0200, $0280, $02C0 and $02E6;
#   bank 10 through JP (IY) at $BC15 and $BC23 with the word at $CACC and $CACE). Every OUTI
#   is patched. $01BF, $0100 and $0200 that the pointer harvest takes from stores to $CAAE
#   and $CAB4 are scroll values, not entries.
# - The VDP routines at $0BE3 (address set with delays), $0C63 (fill), $0C7F (rectangle
#   writer) and $0C9A (pad read) in bank 0, and $BDC4 in bank 10 (called from $1028 with
#   bank 10 in slot 2), are code that the scan reaches only through the byte scan; their
#   sites are patched.
# - The frame routine's name table and palette writers go through page 0 (code caves at
#   $BBB1, $BBFE and $A708): the column writer, the row writer and the palette write each
#   cost a trap per byte, and a play frame that holds two runs of the frame routine went
#   over the frame.
# - The frame routine uploads Zool's sprite tiles (VRAM $0000 on) in every frame, the same
#   tiles in most frames. Page 0 (code cave at $107B) writes only the tiles that differ from
#   the VRAM copy, so the runtime converts them and drops their sprite patterns only when
#   they change.
# - Scenery in front of Zool (chimney stacks, candy poles) is name table cells with the
#   priority bit: `priority`. No tile that priority cells show is written again while they
#   show it, so no `prichg`. The title's block writer at $9491 (bank 15) writes the same 96
#   name table cells, 16 by 6 from $39D0, in every frame; with `priority` each write of a
#   priority cell costs its Layer 2 redraw, and the title stepped every third frame. Page 0
#   (code cave at $9491) writes only the rows that differ from the VRAM copy.
name Zool
cart 9D9D0A5F
hz 50		; No-Intro region Europe
priority
vector 18 io
asm 00001 2   ; IM 1 -> IM 2
    im 2
endasm
site 00009   ; OUT ($BF),A
site 0000E   ; OUT ($BF),A
site 00040   ; IN A,($BF)
site 00100   ; OUTI
site 00102   ; OUTI
site 00104   ; OUTI
site 00106   ; OUTI
site 00108   ; OUTI
site 0010A   ; OUTI
site 0010C   ; OUTI
site 0010E   ; OUTI
site 00110   ; OUTI
site 00112   ; OUTI
site 00114   ; OUTI
site 00116   ; OUTI
site 00118   ; OUTI
site 0011A   ; OUTI
site 0011C   ; OUTI
site 0011E   ; OUTI
site 00120   ; OUTI
site 00122   ; OUTI
site 00124   ; OUTI
site 00126   ; OUTI
site 00128   ; OUTI
site 0012A   ; OUTI
site 0012C   ; OUTI
site 0012E   ; OUTI
site 00130   ; OUTI
site 00132   ; OUTI
site 00134   ; OUTI
site 00136   ; OUTI
site 00138   ; OUTI
site 0013A   ; OUTI
site 0013C   ; OUTI
site 0013E   ; OUTI
site 00140   ; OUTI
site 00142   ; OUTI
site 00144   ; OUTI
site 00146   ; OUTI
site 00148   ; OUTI
site 0014A   ; OUTI
site 0014C   ; OUTI
site 0014E   ; OUTI
site 00150   ; OUTI
site 00152   ; OUTI
site 00154   ; OUTI
site 00156   ; OUTI
site 00158   ; OUTI
site 0015A   ; OUTI
site 0015C   ; OUTI
site 0015E   ; OUTI
site 00160   ; OUTI
site 00162   ; OUTI
site 00164   ; OUTI
site 00166   ; OUTI
site 00168   ; OUTI
site 0016A   ; OUTI
site 0016C   ; OUTI
site 0016E   ; OUTI
site 00170   ; OUTI
site 00172   ; OUTI
site 00174   ; OUTI
site 00176   ; OUTI
site 00178   ; OUTI
site 0017A   ; OUTI
site 0017C   ; OUTI
site 0017E   ; OUTI
site 00180   ; OUTI
site 00182   ; OUTI
site 00184   ; OUTI
site 00186   ; OUTI
site 00188   ; OUTI
site 0018A   ; OUTI
site 0018C   ; OUTI
site 0018E   ; OUTI
site 00190   ; OUTI
site 00192   ; OUTI
site 00194   ; OUTI
site 00196   ; OUTI
site 00198   ; OUTI
site 0019A   ; OUTI
site 0019C   ; OUTI
site 0019E   ; OUTI
site 001A0   ; OUTI
site 001A2   ; OUTI
site 001A4   ; OUTI
site 001A6   ; OUTI
site 001A8   ; OUTI
site 001AA   ; OUTI
site 001AC   ; OUTI
site 001AE   ; OUTI
site 001B0   ; OUTI
site 001B2   ; OUTI
site 001B4   ; OUTI
site 001B6   ; OUTI
site 001B8   ; OUTI
site 001BA   ; OUTI
site 001BC   ; OUTI
site 001BE   ; OUTI
site 001C0   ; OUTI
site 001C2   ; OUTI
site 001C4   ; OUTI
site 001C6   ; OUTI
site 001C8   ; OUTI
site 001CA   ; OUTI
site 001CC   ; OUTI
site 001CE   ; OUTI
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
site 00250   ; OUTI
site 00252   ; OUTI
site 00254   ; OUTI
site 00256   ; OUTI
site 00258   ; OUTI
site 0025A   ; OUTI
site 0025C   ; OUTI
site 0025E   ; OUTI
site 00260   ; OUTI
site 00262   ; OUTI
site 00264   ; OUTI
site 00266   ; OUTI
site 00268   ; OUTI
site 0026A   ; OUTI
site 0026C   ; OUTI
site 0026E   ; OUTI
site 00270   ; OUTI
site 00272   ; OUTI
site 00274   ; OUTI
site 00276   ; OUTI
site 00278   ; OUTI
site 0027A   ; OUTI
site 0027C   ; OUTI
site 0027E   ; OUTI
site 00280   ; OUTI
site 00282   ; OUTI
site 00284   ; OUTI
site 00286   ; OUTI
site 00288   ; OUTI
site 0028A   ; OUTI
site 0028C   ; OUTI
site 0028E   ; OUTI
site 00290   ; OUTI
site 00292   ; OUTI
site 00294   ; OUTI
site 00296   ; OUTI
site 00298   ; OUTI
site 0029A   ; OUTI
site 0029C   ; OUTI
site 0029E   ; OUTI
site 002A0   ; OUTI
site 002A2   ; OUTI
site 002A4   ; OUTI
site 002A6   ; OUTI
site 002A8   ; OUTI
site 002AA   ; OUTI
site 002AC   ; OUTI
site 002AE   ; OUTI
site 002B0   ; OUTI
site 002B2   ; OUTI
site 002B4   ; OUTI
site 002B6   ; OUTI
site 002B8   ; OUTI
site 002BA   ; OUTI
site 002BC   ; OUTI
site 002BE   ; OUTI
site 002C0   ; OUTI
site 002C2   ; OUTI
site 002C4   ; OUTI
site 002C6   ; OUTI
site 002C8   ; OUTI
site 002CA   ; OUTI
site 002CC   ; OUTI
site 002CE   ; OUTI
site 002D0   ; OUTI
site 002D2   ; OUTI
site 002D4   ; OUTI
site 002D6   ; OUTI
site 002D8   ; OUTI
site 002DA   ; OUTI
site 002DC   ; OUTI
site 002DE   ; OUTI
site 002E0   ; OUTI
site 002E2   ; OUTI
site 002E4   ; OUTI
site 002E6   ; OUTI
site 002E8   ; OUTI
site 002EA   ; OUTI
site 002EC   ; OUTI
site 002EE   ; OUTI
site 002F0   ; OUTI
site 002F2   ; OUTI
site 002F4   ; OUTI
site 002F6   ; OUTI
site 002F8   ; OUTI
site 002FA   ; OUTI
site 002FC   ; OUTI
site 002FE   ; OUTI
mapst 00306   ; LD ($FFFC),A
mapst 00309   ; LD ($FFFD),A
mapst 0030D   ; LD ($FFFE),A
mapst 00311   ; LD ($FFFF),A
mapst 00BD6   ; LD ($FFFF),A
site 00BDB   ; OUT ($BF),A
site 00BE0   ; OUT ($BF),A
site 00BEA   ; OUT ($BF),A
site 00BF5   ; OUT ($BF),A
site 00C22   ; OUT ($BE),A
site 00C33   ; OUT ($BF),A
site 00C3B   ; OUT ($BF),A
site 00C41   ; IN A,($BF)
site 00C5A   ; OUT ($BF),A
site 00C60   ; OUT ($BF),A
site 00C66   ; OUT ($BE),A
site 00C68   ; OUT ($BE),A
site 00C6A   ; OUT ($BE),A
site 00C6C   ; OUT ($BE),A
site 00C77   ; OUT ($BE),A
site 00C8C   ; OUT ($BE),A
site 00C8F   ; OUT ($BE),A
site 00C9D   ; IN A,($DC)
site 00CEC   ; IN A,($BE)
site 00CEF   ; IN A,($BE)
site 00CF2   ; IN A,($BE)
site 00CF5   ; IN A,($BE)
site 00CFC   ; OUT ($BE),A
site 00CFF   ; OUT ($BE),A
site 00D02   ; OUT ($BE),A
site 00D05   ; OUT ($BE),A
site 00D2D   ; IN A,($BE)
site 00D33   ; OUT ($BE),A
site 00D64   ; IN A,($BE)
site 00D6A   ; OUT ($BE),A
site 00D9A   ; IN A,($BE)
site 00D9D   ; IN A,($BE)
site 00DA0   ; IN A,($BE)
site 00DA5   ; OUT ($BE),A
site 00DA8   ; OUT ($BE),A
site 00DAB   ; OUT ($BE),A
site 00DDB   ; IN A,($BE)
site 00DDE   ; IN A,($BE)
site 00DE4   ; OUT ($BE),A
site 00DE8   ; OUT ($BE),A
site 00DEC   ; OUT ($BE),A
site 00DF0   ; OUT ($BE),A
site 00DFC   ; OUT ($BE),A
site 00E00   ; OUT ($BE),A
site 00E3D   ; IN A,($BE)
site 00E43   ; OUT ($BE),A
site 00E46   ; OUT ($BE),A
site 00E49   ; OUT ($BE),A
site 00E61   ; OUT ($BE),A
site 00E89   ; IN A,($BE)
site 00E8C   ; IN A,($BE)
site 00E8F   ; IN A,($BE)
site 00E92   ; IN A,($BE)
site 00EA0   ; IN A,($BE)
site 00EA3   ; IN A,($BE)
site 00EAA   ; OUT ($BE),A
site 00EAE   ; OUT ($BE),A
site 00EB3   ; OUT ($BE),A
site 00EB7   ; OUT ($BE),A
site 00EF0   ; OUT ($BE),A
site 00EF4   ; OUT ($BE),A
site 00F1A   ; IN A,($BE)
site 00F1D   ; IN A,($BE)
site 00F28   ; OUT ($BE),A
site 00F2C   ; OUT ($BE),A
site 00F30   ; OUT ($BE),A
site 00F58   ; OUT ($BE),A
site 00FD8   ; OUT ($BE),A
site 00FDD   ; OUT ($BE),A
site 00FE2   ; OUT ($BE),A
site 00FE7   ; OUT ($BE),A
mapst 0100A   ; LD ($FFFF),A
mapst 0101C   ; LD ($FFFF),A
mapst 0102D   ; LD ($FFFF),A
mapst 01035   ; LD ($FFFF),A
site 01041   ; OUT ($BF),A
site 01045   ; OUT ($BF),A
site 0104A   ; OUT ($BF),A
site 0104E   ; OUT ($BF),A
mapst 01058   ; LD ($FFFF),A
mapst 01061   ; LD ($FFFF),A
mapst 01078   ; LD ($FFFF),A
mapst 010A1   ; LD ($FFFF),A
site 010B3   ; OUT (C),A
site 010B5   ; OUT (C),B
site 010C0   ; OUT (C),A
site 010C2   ; OUT (C),B
mapst 010CC   ; LD ($FFFF),A
mapst 010D4   ; LD ($FFFF),A
mapst 010DC   ; LD ($FFFF),A
site 010FE   ; IN A,($DC)
mapst 01133   ; LD ($FFFF),A
mapst 0113C   ; LD ($FFFF),A
site 075EC   ; OUT ($7F),A
site 075F0   ; OUT ($7F),A
site 07609   ; OUT ($7F),A
site 0760D   ; OUT ($7F),A
site 07619   ; OTIR
site 07643   ; OUT ($7F),A
site 0765A   ; OUT ($7F),A
site 0766E   ; OUT ($7F),A
site 0767D   ; OUT ($7F),A
site 07694   ; OUT ($7F),A
site 076A8   ; OUT ($7F),A
site 076D5   ; OUT ($7F),A
site 076E8   ; OUT ($7F),A
site 076FF   ; OUT ($7F),A
site 07705   ; OUT ($7F),A
site 07729   ; OUT ($7F),A
site 07740   ; OUT ($7F),A
site 07754   ; OUT ($7F),A
site 077B1   ; OUT ($7F),A
site 079AD   ; OUT ($7F),A
site 079B2   ; OUT ($7F),A
site 079C6   ; OUT ($7F),A
site 079D9   ; OUT ($7F),A
site 079E5   ; OUT ($7F),A
site 079F8   ; OUT ($7F),A
site 2BB9E   ; OUT ($BE),A
asm 2BBB1 77   ; the column part of $BBA5: LD HL,($CABC) ... the second loop's RET at $BBFD
    rst $18
    db far_io, pg_col, ent_col
    ret
endasm
asm 2BBFE 39   ; the row writer $BBFE: LD C,$BE ... JP (IY) at $BC23 (OUTI run entries $CACC, $CACE)
    rst $18
    db far_io, pg_row, ent_row
    ret
endasm
site 2BC70   ; OUT ($BF),A
site 2BC73   ; OUT ($BF),A
site 2BC7A   ; OUT ($BE),A
site 2BC7D   ; OUT ($BE),A
site 2BC84   ; OUT ($BF),A
site 2BC87   ; OUT ($BF),A
site 2BC8E   ; OUT ($BE),A
site 2BC91   ; OUT ($BE),A
site 2BC9E   ; OUT ($BF),A
site 2BCA1   ; OUT ($BF),A
site 2BCA8   ; OUT ($BE),A
site 2BCAB   ; OUT ($BE),A
site 2BCB2   ; OUT ($BF),A
site 2BCB5   ; OUT ($BF),A
site 2BCBC   ; OUT ($BE),A
site 2BCBF   ; OUT ($BE),A
site 2BCC6   ; OUT ($BF),A
site 2BCC9   ; OUT ($BF),A
site 2BCD0   ; OUT ($BE),A
site 2BCD3   ; OUT ($BE),A
site 2BCDA   ; OUT ($BF),A
site 2BCDD   ; OUT ($BF),A
site 2BCE4   ; OUT ($BE),A
site 2BCE7   ; OUT ($BE),A
site 2BCF4   ; OUT ($BF),A
site 2BCF7   ; OUT ($BF),A
site 2BCFE   ; OUT ($BE),A
site 2BD01   ; OUT ($BE),A
site 2BD08   ; OUT ($BF),A
site 2BD0B   ; OUT ($BF),A
site 2BD12   ; OUT ($BE),A
site 2BD15   ; OUT ($BE),A
site 2BD1C   ; OUT ($BF),A
site 2BD1F   ; OUT ($BF),A
site 2BD26   ; OUT ($BE),A
site 2BD29   ; OUT ($BE),A
site 2BD30   ; OUT ($BF),A
site 2BD33   ; OUT ($BF),A
site 2BD3A   ; OUT ($BE),A
site 2BD3D   ; OUT ($BE),A
site 2BD4A   ; OUT ($BF),A
site 2BD4D   ; OUT ($BF),A
site 2BD54   ; OUT ($BE),A
site 2BD57   ; OUT ($BE),A
site 2BD5E   ; OUT ($BF),A
site 2BD61   ; OUT ($BF),A
site 2BD68   ; OUT ($BE),A
site 2BD6B   ; OUT ($BE),A
site 2BD72   ; OUT ($BF),A
site 2BD75   ; OUT ($BF),A
site 2BD7C   ; OUT ($BE),A
site 2BD7F   ; OUT ($BE),A
site 2BD86   ; OUT ($BF),A
site 2BD89   ; OUT ($BF),A
site 2BD90   ; OUT ($BE),A
site 2BD93   ; OUT ($BE),A
site 2BDA0   ; OUT ($BF),A
site 2BDA3   ; OUT ($BF),A
site 2BDAA   ; OUT ($BE),A
site 2BDAD   ; OUT ($BE),A
site 2BDB4   ; OUT ($BF),A
site 2BDB7   ; OUT ($BF),A
site 2BDBE   ; OUT ($BE),A
site 2BDC1   ; OUT ($BE),A
site 2BDD0   ; OUT ($BF),A
site 2BDD3   ; OUT ($BF),A
site 2BDD7   ; OUT ($BE),A
site 2BDDA   ; OUT ($BE),A
site 2BDE6   ; OUT ($BF),A
site 2BDE9   ; OUT ($BF),A
site 2BDED   ; OUT ($BE),A
site 2BDF0   ; OUT ($BE),A
site 2BDF6   ; OUT ($BF),A
site 2BDF9   ; OUT ($BF),A
site 2BDFD   ; OUT ($BE),A
site 2BE00   ; OUT ($BE),A
site 2BE0C   ; OUT ($BF),A
site 2BE0F   ; OUT ($BF),A
site 2BE13   ; OUT ($BE),A
site 2BE16   ; OUT ($BE),A
site 2BE22   ; OUT ($BF),A
site 2BE25   ; OUT ($BF),A
site 2BE29   ; OUT ($BE),A
site 2BE2C   ; OUT ($BE),A
site 2BE38   ; OUT ($BF),A
site 2BE3B   ; OUT ($BF),A
site 2BE3F   ; OUT ($BE),A
site 2BE42   ; OUT ($BE),A
site 2BE48   ; OUT ($BF),A
site 2BE4B   ; OUT ($BF),A
site 2BE4F   ; OUT ($BE),A
site 2BE52   ; OUT ($BE),A
site 2BE5E   ; OUT ($BF),A
site 2BE61   ; OUT ($BF),A
site 2BE65   ; OUT ($BE),A
site 2BE68   ; OUT ($BE),A
asm 0107B 27   ; $107B: LD HL,($CAB0) ... the RET at $1095 (Zool's tiles: 256 + ($CA3E) bytes to VRAM $0000)
    rst $18
    db far_io, pg_zup, ent_zup
    ret
endasm
asm 32708 12   ; $A708: LD DE,$C000 : RST $08 : LD HL,$DEB0 : LD C,$BE : JP $02C0 (32 CRAM bytes)
    rst $18
    db far_io, pg_pal, ent_pal
    ret
endasm
site 3CDF4   ; IN A,($DC)
site 3D1FB   ; OUTI
site 3D200   ; OUT (C),A
site 3D206   ; OUT (C),A
site 3D20C   ; OUTI
site 3D277   ; OUTI
site 3D27C   ; OUT (C),A
site 3D282   ; OUT (C),A
site 3D287   ; OUT (C),A
site 3D307   ; OUTI
site 3D30A   ; OUTI
site 3D30F   ; OUT (C),A
site 3D315   ; OUT (C),A
site 3D418   ; OUT (C),E
site 3D41C   ; OUT (C),D
site 3D42F   ; OUTI
site 3D435   ; OUT (C),A
site 3D43B   ; OUTI
site 3D441   ; OUT (C),A
site 3D44C   ; OUT (C),E
site 3D450   ; OUT (C),D
site 3D45C   ; OUTI
site 3D462   ; OUT (C),A
site 3D468   ; OUTI
site 3D46E   ; OUT (C),A
site 3D482   ; OUT (C),E
site 3D484   ; OUT (C),D
asm 3D491 51   ; $9491: LD HL,$0061 ... the JR $949F at $94C2 (96 title cells to VRAM $39D0)
    rst $18
    db far_io, pg_tb, ent_tb
    jp $94C4
endasm
site 3D4D7   ; IN A,($DC)
site 3D4E2   ; IN A,($DC)
site 3D5BA   ; OUT (C),L
site 3D5C0   ; OUT (C),H
site 3D5E1   ; OUT (C),L
site 3D5E3   ; OUT (C),H
site 3D5E6   ; OUT (C),L
site 3D5E8   ; OUT (C),H
site 3D5EC   ; OUT (C),L
site 3D5EE   ; OUT (C),H
site 3D5F1   ; OUT (C),L
site 3D5F3   ; OUT (C),H
site 3D665   ; OUT (C),A
site 3D66B   ; OUT (C),A
site 3D6A8   ; OUT (C),E
site 3D6AA   ; OUT (C),D
site 3D6DE   ; IN A,($DC)
site 3D6E8   ; IN A,($DC)
site 3D738   ; OUT (C),E
site 3D73A   ; OUT (C),D
site 3D7A3   ; OUTI
site 3D7A8   ; OUT (C),A
site 3D7AE   ; OUTI
site 3D7B3   ; OUT (C),A
site 3D7BE   ; OUTI
site 3D7C3   ; OUT (C),A
site 3D7C9   ; OUTI
site 3D7CE   ; OUT (C),A
site 3D803   ; OUT (C),A
site 3D809   ; OUT (C),H
site 3D812   ; OUT (C),A
site 3D818   ; OUT (C),H
site 3D83F   ; OUT (C),A
site 3D845   ; OUT (C),H
site 3D84E   ; OUT (C),A
site 3D854   ; OUT (C),H
site 3D8AD   ; OUT (C),E
site 3D8AF   ; OUT (C),D
site 3D94E   ; OUT (C),L
site 3D950   ; OUT (C),H
site 3D9AA   ; OUT (C),A
site 3D9B0   ; OUT (C),A

# Page 0. Each entry turns interrupts off and runs on the page's own stack, and turns them
# back on just before RET when they were on at the site ($BBA5 is also called from the
# foreground at $15A0). Runtime internals used: jt_vwrite, cram, cur_mmu, vdp_addr,
# vdp_code, vdp_latch, vdp_rbuf.
page 0 col row pal zup tb
; col: as the game's $BBB1-$BBFD. A name table column of cells, 2 bytes each, from
; $C944 (+2 when $CA64 is not 0), one jt_vwrite call for each part: $CA67 cells from
; the address in $CABC, then $CA68 cells from $7800 + L after the wrap; the VRAM step
; is 64 and the source step 2. Returns as the game's loops leave the registers:
; HL, C past the last cell, DE = $0040, IXL = 0 when a part ran, A = the last byte
; (0 when $CA68 is 0).
col:    ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af                 ; P/V = the interrupt state at the site
        push iy
        push ix
        xor a
        ld (ran),a
        ld hl,($CABC)
        ld bc,$C944
        ld a,($CA64)
        or a
        jr z,.p1
        inc c
        inc c
.p1:    ld a,($CA67)
        or a
        call nz,cells
        ld a,($CA68)
        or a
        jr z,.done
        ld h,$78
        call cells
        dec c
        ld a,(bc)
        inc c
.done:  ld (ra),a
        pop ix
        ld a,(ran)
        or a
        jr z,.ix
        ld ixl,0
.ix:    pop iy
        ld de,$0040
        pop af
        ld sp,(gsp)
        ld a,(ra)
        jp po,.ret
        ei
.ret:   ret
; A cells (1-255) from the source BC to the VRAM address HL, step 64; then HL += 64 A
; and C += 2 A, as the game's loop leaves them.
cells:  ld (ran),a
        push bc
        push hl
        ex de,hl                ; DE = VRAM address
        ld h,b
        ld l,c                  ; HL = source
        ld c,a                  ; C = cells
        ld b,2
        ld ix,2
        ld iy,64
        xor a                   ; the source as the game sees it
        call jt_vwrite
        ld a,c
        pop hl
        pop bc
        ld e,a
        add a,a
        add a,c
        ld c,a
        ld d,0
        ex de,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl               ; 64 A
        add hl,de
        ret
; row: as the game's $BBFE-$BC24. A name table row of 64 bytes from ($CABA) to the
; address in $CABE: ($0300 - ($CACC)) / 2 bytes there, then ($0300 - ($CACE)) / 2 bytes
; from the start of the same row. Returns as the OUTI run leaves the registers:
; HL past the source, DE = ($CABE), C = $BE, B less the bytes, IY = ($CACE), A = D.
row:    ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push ix
        push bc
        ld ix,1
        ld iy,1
        ld de,($CABE)
        ld hl,($CABA)
        ld a,($CACC)
        neg
        rrca                    ; the bytes of the first part, 2-64
        ld b,a
        ld (rn),a
        ld c,1
        xor a
        call jt_vwrite
        ld a,(rn)
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a                  ; HL past the first part
        ld a,($CACE)
        neg
        rrca                    ; the bytes of the second part, 0-62
        jr z,.end
        ld b,a
        ld (rn+1),a
        ld a,e
        and $C0
        ld e,a
        xor a
        call jt_vwrite
        ld a,(rn+1)
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
.end:   pop bc
        ld a,($CACC)
        neg
        rrca
        ld c,a
        ld a,($CACE)
        neg
        rrca
        add a,c
        neg
        add a,b
        ld b,a                  ; B less the bytes written
        ld c,$BE
        ld de,($CABE)
        ld iy,($CACE)
        pop ix
        pop af
        ld sp,(gsp)
        ld a,d
        jp po,.ret
        ei
.ret:   ret
; pal: as the game's $A708-$A713 and the 32 OUTI from $02C0: CRAM 0-31 from $DEB0,
; writing only the entries whose colour differs from the runtime's copy (cram_upd).
; Returns DE = $C000, HL = $DED0, C = $BE, B less 32 and A = $C0, as the game's
; code leaves them.
pal:    ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push bc
        ld hl,$DEB0
        ld bc,$2000             ; 32 entries from index 0
        call cram_upd
        pop bc
        ld a,b
        sub 32
        ld b,a
        ld c,$BE
        ld hl,$DED0
        ld de,$C000
        pop af
        ld sp,(gsp)
        ld a,$C0
        jp po,.ret
        ei
.ret:   ret
; HL = the source, C = the first CRAM index, B = the entries. Each entry whose colour
; (low 6 bits) differs from cram gets the VDP address and a write through the I/O RST;
; then the VDP state is as B writes from index C leave it: address C + B, code 3, latch
; clear, read buffer the last byte. Returns HL past the source and B = 0; A, C, DE and F
; change.
cram_upd:
        ld de,cram
        ld a,e
        add a,c
        ld e,a                  ; cram is inside one 256-byte page
.lp:    ld a,(hl)
        and $3F
        ex de,hl
        cp (hl)
        ex de,hl
        jr z,.same
        ld a,c
        ld (vdp_addr),a
        xor a
        ld (vdp_addr+1),a
        ld (vdp_latch),a
        ld a,3
        ld (vdp_code),a
        ld a,(hl)
        rst $18
        db $04                  ; OUT ($BE),A
.same:  inc hl
        inc de
        inc c
        djnz .lp
        dec hl
        ld a,(hl)
        inc hl
        ld (vdp_rbuf),a
        ld a,c
        ld (vdp_addr),a
        xor a
        ld (vdp_addr+1),a
        ld (vdp_latch),a
        ld a,3
        ld (vdp_code),a
        ret
;
; zup: as the game's $107B-$1095, which the frame routine runs in every frame: Zool's sprite
; tiles, 256 + ($CA3E) bytes from ($CAB0) (cart ROM, with the bank that $1078 maps in
; slot 2) to VRAM $0000 (tile 0 on). The game uploads the same tiles again in most frames.
; Each tile (32 bytes, the last one can be shorter) is compared with the VRAM copy
; (SHADOW_PAGE 28, mapped at $4000 for the compare) and written with jt_vwrite only when it
; differs, so a frame with the same tiles marks no tile for conversion and drops no cached
; sprite pattern. The VDP state is then as the game's writes leave it. Returns HL past the
; source, C = $BE and DE kept; with ($CA3E) = 0: A = 0, Z set and B kept, else
; A = ($CA3E), B = 0, Z set.
zup:    ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af                 ; P/V = the interrupt state at the site
        push ix
        push iy
        push de
        push bc
        ld hl,($CAB0)
        ld (zsrc),hl
        ld a,($CA3E)
        ld (zn2),a
        ld a,h
        cp $80
        sbc a,a
        and 1
        ld (zall),a             ; 1: a source below slot 2, every tile written
        jr nz,.cmp
        db $ED,$91,$52,28       ; nextreg $52,28: the VRAM copy's first 8K at $4000
.cmp:   ld ix,zmask
        ld de,$4000
        ld b,8
.t1:    push bc
        ld b,32
        call zcmp
        pop bc
        djnz .t1
        ld a,(zn2)
        ld c,a
.t2:    ld a,c
        or a
        jr z,.cmpd
        ld b,32
        cp b
        jr nc,.full
        ld b,a
.full:  sub b
        ld c,a
        call zcmp
        jr .t2
.cmpd:  ld (ix+0),$FF           ; end of the list
        ld a,(cur_mmu+2)
        db $ED,$92,$52          ; nextreg $52,a
; each tile marked: one jt_vwrite run of its bytes
        ld ix,zmask
        ld hl,(zsrc)
        ld de,0
.w1:    ld a,(ix+0)
        cp $FF
        jr z,.wend
        ld b,(ix+1)
        or a
        jr z,.wskip
        push hl
        push de
        push ix
        push bc
        ld c,1
        ld ix,32
        ld iy,32
        xor a                   ; the source as the game sees it
        call jt_vwrite
        pop bc
        pop ix
        pop de
        pop hl
.wskip: ld a,b
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        ld a,b
        add a,e
        ld e,a
        adc a,d
        sub e
        ld d,a
        inc ix
        inc ix
        jr .w1
.wend:  dec hl                  ; HL past the source, DE = 256 + ($CA3E)
        ld a,(hl)
        inc hl
        ld (vdp_rbuf),a
        ld (vdp_addr),de
        xor a
        ld (vdp_latch),a
        inc a
        ld (vdp_code),a
        pop bc
        pop de
        pop iy
        pop ix
        ld a,(zn2)
        or a
        jr z,.n0
        ld b,0
.n0:    ld c,$BE
        ld (ra),a
        pop af
        ld sp,(gsp)
        ld a,(ra)
        jp po,.di
        cp a
        ei
        ret
.di:    cp a
        ret
; B bytes (1-32) at HL against the VRAM copy at DE: (IX) = 1 when any differs or zall is
; set, else 0, and (IX+1) = B; HL and DE past them, IX + 2.
zcmp:   ld a,(zall)
        ld (ix+0),a
        ld (ix+1),b
.l:     ld a,(de)
        cp (hl)
        jr z,.s
        ld (ix+0),1
.s:     inc hl
        inc de
        djnz .l
        inc ix
        inc ix
        ret
;
; tb: as the game's $9491-$94C3 in bank 15, which the title runs in every frame: 6 rows of 16
; name table cells from VRAM $39D0 (64 bytes a row), cell k of the block = tile $61 + k with
; the high byte ($CB1B). Each row is compared with the VRAM copy (SHADOW_PAGE 29, mapped at
; $4000 for the compare) and written with jt_vwrite only when it differs, so unchanged
; priority cells are not marked for a Layer 2 redraw. The VDP state is then as the game's
; writes leave it: address $3B30, code 1, latch clear, read buffer ($CB1B). Returns as the
; game's loop leaves the registers: A = 1, B = 0, C = $BE, DE = $7B10, HL = ($CB1B) * 256 +
; $C1, carry clear; IX and IY kept.
tb:     ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af                 ; P/V = the interrupt state at the site
        push ix
        push iy
        ld a,($CB1B)
        ld (tbh),a
        ld h,a
        db $ED,$91,$52,29       ; nextreg $52,29: the VRAM copy's second 8K at $4000
        ld de,$59D0             ; VRAM $39D0 in the copy
        ld c,$61
        ld ix,tbflag
        ld b,6
.r1:    push bc
        push de
        ld b,16
        ld l,0                  ; bytes that differ in the row
.c1:    ld a,(de)
        cp c
        jr z,.c2
        inc l
.c2:    inc de
        ld a,(de)
        cp h
        jr z,.c3
        inc l
.c3:    inc de
        inc c
        djnz .c1
        ld (ix+0),l
        inc ix
        pop de
        ld a,e
        add a,$40
        ld e,a
        adc a,d
        sub e
        ld d,a
        pop bc
        ld a,c
        add a,16
        ld c,a
        djnz .r1
        ld a,(cur_mmu+2)
        db $ED,$92,$52          ; nextreg $52,a
        xor a
        ld (tbr),a
.r2:    ld a,(tbr)
        ld e,a
        ld d,0
        ld hl,tbflag
        add hl,de
        ld a,(hl)
        or a
        jr z,.n2
        ld a,e
        add a,a
        add a,a
        add a,a
        add a,a
        add a,$61
        ld c,a                  ; the row's first tile
        ld a,(tbh)
        ld d,a
        ld hl,tbbuf
        ld b,16
.f:     ld (hl),c
        inc hl
        ld (hl),d
        inc hl
        inc c
        djnz .f
        ld a,(tbr)
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl               ; 64 per row
        ld de,$39D0
        add hl,de
        ex de,hl
        ld hl,tbbuf
        ld bc,$2001             ; one run of 32 bytes
        ld ix,32
        ld iy,32
        ld a,1                  ; the source as mapped now: tbbuf in this page
        call jt_vwrite
.n2:    ld hl,tbr
        inc (hl)
        ld a,(hl)
        cp 6
        jr c,.r2
        ld a,(tbh)
        ld (vdp_rbuf),a
        ld hl,$3B30
        ld (vdp_addr),hl
        xor a
        ld (vdp_latch),a
        inc a
        ld (vdp_code),a
        pop iy
        pop ix
        ld a,(tbh)
        ld h,a
        ld l,$C1
        ld de,$7B10
        ld bc,$00BE
        pop af
        ld sp,(gsp)
        ld a,1
        jp po,.di
        or a
        ei
        ret
.di:    or a
        ret
tbh:    db 0
tbr:    db 0
tbflag: ds 6
tbbuf:  ds 32
zsrc:   dw 0
zn2:    db 0
zall:   db 0
zmask:  ds 33
gsp:    dw 0
ra:     db 0
ran:    db 0
rn:     db 0, 0
        ds 256
stk:
endpage

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Zool - Ninja of the 'Nth' Dimension (Europe).cht, "Infinite Lives": RAM $CA91 is
# the lives counter; held at 9 a restart of the area no longer costs a life
poke "Infinite lives"
ar 00CA-9109
endpoke
