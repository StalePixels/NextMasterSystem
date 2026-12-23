# James Pond 2 - Codename RoboCod (Europe, Brazil) (En), CRC32 102D5FEA, 512K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the io vector, and the game starts at
#   $0003. The game has no RST $00, no jump or call to $0000 and no HALT. The RST $10 that
#   the scan lists at $0204 is in the data table $0200-$0214.
# - $001E, $0021, $0024 and $0027 (LD (HL),A to $FFFC-$FFFF at power-on) are not patched: they
#   write $80, $00, $01 and $02, the mapping the runtime starts the game with, and the RAM bytes
#   there get the values, as on a Master System.
# - Code runs in banks 0 and 1 (slot 1 always holds bank 1) and in bank 4 (the sound driver,
#   called from the frame handler with bank 4 in slot 2). The other banks are data.
# - The unrolled OUTI blocks $1A2C-$1AAB, $6657-$6696, $66B4-$66F3 and $6701-$6740 are entered
#   through JP (IX) or JP (IY) at an offset; their OUTIs are single sites, and the frame
#   handler no longer runs them (page 0 below). The LDI blocks $6390, $63DA and $644A copy into
#   the RAM buffer at $DDB6.
# - The frame handler ($0077) writes the scroll registers, then the name table cells the scroll
#   brings in: a column of 28 cells ($1968, $1957, or two columns at $19A5), a row of 32 cells
#   ($19EE, $19E4) and a rectangle of cells ($6631, from the buffer at $DDB6); then the sprite
#   table ($2A8D) and the sprite patterns ($2C26). Through the runtime's traps a column took up
#   to about 180 lines, so the handler kept interrupts off into the next picture and the
#   once-a-frame work, which waits for the handler's EI, moved the scroll and the sprites in
#   the middle of that picture. Caves at those entries far-call page 0, which writes the same
#   bytes to the same addresses with jt_vwrite: cola, colb and colc in runs between the source
#   ring's and the name table's wraps, rowa and rowb in the chunks of the game's own loop, rect
#   a row at a time. spat writes each 32-byte pattern with one jt_vwrite and writes the bank to
#   $FFFF through the runtime only when it changes.
# - The sprite table upload $2A8D (192 OUTIs) took about 27 lines through the runtime, so the
#   once-a-frame work, which starts at line 248 at the first trap exit, often ran before spat:
#   it converted the sprite patterns of the frame before, and the sprites showed new table
#   entries with old patterns (wrong score digits). The cave at $2A8D far-calls page 0 sprt,
#   which writes the table with jt_vwrite and goes on into spat. spat then writes its last tile
#   again until the runtime has 512 tile bytes since its last conversion, so the runtime
#   converts the patterns at the end of spat, in the handler.
# - The handler's restart word $D8F7: when the frame interrupt comes inside one of the VDP
#   transfers $2048, $298C or $29C4, the handler returns to the transfer's start, as on a
#   Master System. Those transfers run in one runtime call (trace forms), so the interrupt
#   rarely comes inside them.
# - The title splits the picture at line 135 with a line interrupt ($0042, register 8 =
#   8 - ($D958)). The band below the split shows H 0 on both machines; hsplit is not needed.
name James Pond 2 - Codename RoboCod
cart 102D5FEA
hz 50		; No-Intro regions Europe, Brazil
vector 00 io
start 0003
site 00039   ; IN A,($BF)
site 00050   ; OUT ($BF),A
site 00054   ; OUT ($BF),A
site 00253   ; IN A,($BF)
site 00419   ; OUT ($BE),A
site 00420   ; OUT ($BE),A
site 0051D   ; OUT ($BE),A
site 00BCC   ; OUT ($BE),A
site 00BD4   ; OUT ($BE),A
site 00CDC   ; OUT ($BE),A
site 00CE3   ; OUT ($BE),A
site 00D96   ; OUT ($BE),A
site 00D9D   ; OUT ($BE),A
site 0191E   ; OUT ($BF),A
site 01922   ; OUT ($BF),A
site 01927   ; OUT ($BF),A
site 0192B   ; OUT ($BF),A
site 0197C   ; OUT ($BF),A
site 01981   ; OUT ($BF),A
site 0198F   ; OUTI
site 01991   ; OUTI
site 019BB   ; OUT ($BF),A
site 019BF   ; OUT ($BF),A
site 019CA   ; OUTI
site 019CC   ; OUTI
site 019CE   ; OUTI
site 019D0   ; OUTI
site 01A0E   ; OUT ($BF),A
site 01A12   ; OUT ($BF),A
site 01A2C   ; OUTI
site 01A2E   ; OUTI
site 01A30   ; OUTI
site 01A32   ; OUTI
site 01A34   ; OUTI
site 01A36   ; OUTI
site 01A38   ; OUTI
site 01A3A   ; OUTI
site 01A3C   ; OUTI
site 01A3E   ; OUTI
site 01A40   ; OUTI
site 01A42   ; OUTI
site 01A44   ; OUTI
site 01A46   ; OUTI
site 01A48   ; OUTI
site 01A4A   ; OUTI
site 01A4C   ; OUTI
site 01A4E   ; OUTI
site 01A50   ; OUTI
site 01A52   ; OUTI
site 01A54   ; OUTI
site 01A56   ; OUTI
site 01A58   ; OUTI
site 01A5A   ; OUTI
site 01A5C   ; OUTI
site 01A5E   ; OUTI
site 01A60   ; OUTI
site 01A62   ; OUTI
site 01A64   ; OUTI
site 01A66   ; OUTI
site 01A68   ; OUTI
site 01A6A   ; OUTI
site 01A6C   ; OUTI
site 01A6E   ; OUTI
site 01A70   ; OUTI
site 01A72   ; OUTI
site 01A74   ; OUTI
site 01A76   ; OUTI
site 01A78   ; OUTI
site 01A7A   ; OUTI
site 01A7C   ; OUTI
site 01A7E   ; OUTI
site 01A80   ; OUTI
site 01A82   ; OUTI
site 01A84   ; OUTI
site 01A86   ; OUTI
site 01A88   ; OUTI
site 01A8A   ; OUTI
site 01A8C   ; OUTI
site 01A8E   ; OUTI
site 01A90   ; OUTI
site 01A92   ; OUTI
site 01A94   ; OUTI
site 01A96   ; OUTI
site 01A98   ; OUTI
site 01A9A   ; OUTI
site 01A9C   ; OUTI
site 01A9E   ; OUTI
site 01AA0   ; OUTI
site 01AA2   ; OUTI
site 01AA4   ; OUTI
site 01AA6   ; OUTI
site 01AA8   ; OUTI
site 01AAA   ; OUTI
site 01EB8   ; OUT ($BF),A
site 01EBC   ; OUT ($BF),A
site 01EC1   ; OUTI
site 01EC3   ; OUTI
site 01EC5   ; OUTI
site 01EC7   ; OUTI
site 01EC9   ; OUTI
site 01ECB   ; OUTI
site 01ECD   ; OUTI
site 01ECF   ; OUTI
site 01ED1   ; OUTI
site 01ED3   ; OUTI
site 01ED5   ; OUTI
site 01ED7   ; OUTI
site 01ED9   ; OUTI
site 01EDB   ; OUTI
site 01EDD   ; OUTI
site 01EDF   ; OUTI
site 01EE1   ; OUTI
site 01EE3   ; OUTI
site 01EE5   ; OUTI
site 01EE7   ; OUTI
site 01EE9   ; OUTI
site 01EEB   ; OUTI
site 01EED   ; OUTI
site 01EEF   ; OUTI
site 01EF1   ; OUTI
site 01EF3   ; OUTI
site 01EF5   ; OUTI
site 01EF7   ; OUTI
site 01EF9   ; OUTI
site 01EFB   ; OUTI
site 01EFD   ; OUTI
site 01EFF   ; OUTI
site 01F01   ; OUTI
site 01F03   ; OUTI
site 01F05   ; OUTI
site 01F07   ; OUTI
site 01F09   ; OUTI
site 01F0B   ; OUTI
site 01F0D   ; OUTI
site 01F0F   ; OUTI
site 01F11   ; OUTI
site 01F13   ; OUTI
site 01F15   ; OUTI
site 01F17   ; OUTI
site 01F19   ; OUTI
site 01F1B   ; OUTI
site 01F1D   ; OUTI
site 01F1F   ; OUTI
site 01F21   ; OUTI
site 01F23   ; OUTI
site 01F25   ; OUTI
site 01F27   ; OUTI
site 01F29   ; OUTI
site 01F2B   ; OUTI
site 01F2D   ; OUTI
site 01F2F   ; OUTI
site 01F31   ; OUTI
site 01F33   ; OUTI
site 01F35   ; OUTI
site 01F37   ; OUTI
site 01F39   ; OUTI
site 01F3B   ; OUTI
site 01F3D   ; OUTI
site 01F3F   ; OUTI
site 01F44   ; OUTI
site 01F46   ; OUTI
site 01F48   ; OUTI
site 01F4A   ; OUTI
site 01F4C   ; OUTI
site 01F4E   ; OUTI
site 01F50   ; OUTI
site 01F52   ; OUTI
site 01F54   ; OUTI
site 01F56   ; OUTI
site 01F58   ; OUTI
site 01F5A   ; OUTI
site 01F5C   ; OUTI
site 01F5E   ; OUTI
site 01F60   ; OUTI
site 01F62   ; OUTI
site 01F64   ; OUTI
site 01F66   ; OUTI
site 01F68   ; OUTI
site 01F6A   ; OUTI
site 01F6C   ; OUTI
site 01F6E   ; OUTI
site 01F70   ; OUTI
site 01F72   ; OUTI
site 01F74   ; OUTI
site 01F76   ; OUTI
site 01F78   ; OUTI
site 01F7A   ; OUTI
site 01F7C   ; OUTI
site 01F7E   ; OUTI
site 01F80   ; OUTI
site 01F82   ; OUTI
site 01F84   ; OUTI
site 01F86   ; OUTI
site 01F88   ; OUTI
site 01F8A   ; OUTI
site 01F8C   ; OUTI
site 01F8E   ; OUTI
site 01F90   ; OUTI
site 01F92   ; OUTI
site 01F94   ; OUTI
site 01F96   ; OUTI
site 01F98   ; OUTI
site 01F9A   ; OUTI
site 01F9C   ; OUTI
site 01F9E   ; OUTI
site 01FA0   ; OUTI
site 01FA2   ; OUTI
site 01FA4   ; OUTI
site 01FA6   ; OUTI
site 01FA8   ; OUTI
site 01FAA   ; OUTI
site 01FAC   ; OUTI
site 01FAE   ; OUTI
site 01FB0   ; OUTI
site 01FB2   ; OUTI
site 01FB4   ; OUTI
site 01FB6   ; OUTI
site 01FB8   ; OUTI
site 01FBA   ; OUTI
site 01FBC   ; OUTI
site 01FBE   ; OUTI
site 01FC0   ; OUTI
site 01FC2   ; OUTI
site 02039   ; OUT ($BE),A
site 02041   ; OUT ($BE),A
site 0205E   ; OUT ($BF),A
site 02064   ; OUT ($BF),A
site 0206C   ; OUTI
site 02087   ; OUTI
site 02095   ; OUT ($BF),A
site 0209C   ; OUT ($BF),A
site 020BF   ; OUT ($BF),A
site 020C7   ; OUT ($BF),A
site 020D1   ; OUT ($BE),A
site 0212A   ; OUT ($3F),A
site 0212C   ; IN A,($DC)
site 02169   ; IN A,($DD)
site 02186   ; IN A,($DD)
site 021D3   ; OTIR
site 021DF   ; OUT ($BF),A
site 021E6   ; OUT ($BF),A
site 02216   ; OUT ($BE),A
site 02990   ; OUT ($BF),A
site 02996   ; OUT ($BF),A
site 029A7   ; OUTI
site 029C8   ; OUT ($BF),A
site 029CE   ; OUT ($BF),A
site 029E3   ; OUT ($BE),A
site 029E8   ; OUT ($BE),A
site 029ED   ; OUT ($BE),A
site 029F2   ; OUT ($BE),A
site 029F7   ; OUT ($BE),A
site 029FC   ; OUT ($BE),A
site 02A01   ; OUT ($BE),A
site 02A06   ; OUT ($BE),A
site 02A0B   ; OUT ($BE),A
site 02A10   ; OUT ($BE),A
site 02A15   ; OUT ($BE),A
site 02A1A   ; OUT ($BE),A
site 02A1F   ; OUT ($BE),A
site 02A24   ; OUT ($BE),A
site 02A29   ; OUT ($BE),A
site 02A2E   ; OUT ($BE),A
site 02A33   ; OUT ($BE),A
site 02A38   ; OUT ($BE),A
site 02A3D   ; OUT ($BE),A
site 02A42   ; OUT ($BE),A
site 02A47   ; OUT ($BE),A
site 02A4C   ; OUT ($BE),A
site 02A51   ; OUT ($BE),A
site 02A56   ; OUT ($BE),A
site 02A5B   ; OUT ($BE),A
site 02A60   ; OUT ($BE),A
site 02A65   ; OUT ($BE),A
site 02A6A   ; OUT ($BE),A
site 02A6F   ; OUT ($BE),A
site 02A74   ; OUT ($BE),A
site 02A79   ; OUT ($BE),A
site 02A7E   ; OUT ($BE),A
site 02A93   ; OUT ($BF),A
site 02A9D   ; OUTI
site 02A9F   ; OUTI
site 02AA1   ; OUTI
site 02AA3   ; OUTI
site 02AA5   ; OUTI
site 02AA7   ; OUTI
site 02AA9   ; OUTI
site 02AAB   ; OUTI
site 02AAD   ; OUTI
site 02AAF   ; OUTI
site 02AB1   ; OUTI
site 02AB3   ; OUTI
site 02AB5   ; OUTI
site 02AB7   ; OUTI
site 02AB9   ; OUTI
site 02ABB   ; OUTI
site 02ABD   ; OUTI
site 02ABF   ; OUTI
site 02AC1   ; OUTI
site 02AC3   ; OUTI
site 02AC5   ; OUTI
site 02AC7   ; OUTI
site 02AC9   ; OUTI
site 02ACB   ; OUTI
site 02ACD   ; OUTI
site 02ACF   ; OUTI
site 02AD1   ; OUTI
site 02AD3   ; OUTI
site 02AD5   ; OUTI
site 02AD7   ; OUTI
site 02AD9   ; OUTI
site 02ADB   ; OUTI
site 02ADD   ; OUTI
site 02ADF   ; OUTI
site 02AE1   ; OUTI
site 02AE3   ; OUTI
site 02AE5   ; OUTI
site 02AE7   ; OUTI
site 02AE9   ; OUTI
site 02AEB   ; OUTI
site 02AED   ; OUTI
site 02AEF   ; OUTI
site 02AF1   ; OUTI
site 02AF3   ; OUTI
site 02AF5   ; OUTI
site 02AF7   ; OUTI
site 02AF9   ; OUTI
site 02AFB   ; OUTI
site 02AFD   ; OUTI
site 02AFF   ; OUTI
site 02B01   ; OUTI
site 02B03   ; OUTI
site 02B05   ; OUTI
site 02B07   ; OUTI
site 02B09   ; OUTI
site 02B0B   ; OUTI
site 02B0D   ; OUTI
site 02B0F   ; OUTI
site 02B11   ; OUTI
site 02B13   ; OUTI
site 02B15   ; OUTI
site 02B17   ; OUTI
site 02B19   ; OUTI
site 02B1B   ; OUTI
site 02B1F   ; OUT ($BF),A
site 02B23   ; OUT ($BF),A
site 02B26   ; OUTI
site 02B28   ; OUTI
site 02B2A   ; OUTI
site 02B2C   ; OUTI
site 02B2E   ; OUTI
site 02B30   ; OUTI
site 02B32   ; OUTI
site 02B34   ; OUTI
site 02B36   ; OUTI
site 02B38   ; OUTI
site 02B3A   ; OUTI
site 02B3C   ; OUTI
site 02B3E   ; OUTI
site 02B40   ; OUTI
site 02B42   ; OUTI
site 02B44   ; OUTI
site 02B46   ; OUTI
site 02B48   ; OUTI
site 02B4A   ; OUTI
site 02B4C   ; OUTI
site 02B4E   ; OUTI
site 02B50   ; OUTI
site 02B52   ; OUTI
site 02B54   ; OUTI
site 02B56   ; OUTI
site 02B58   ; OUTI
site 02B5A   ; OUTI
site 02B5C   ; OUTI
site 02B5E   ; OUTI
site 02B60   ; OUTI
site 02B62   ; OUTI
site 02B64   ; OUTI
site 02B66   ; OUTI
site 02B68   ; OUTI
site 02B6A   ; OUTI
site 02B6C   ; OUTI
site 02B6E   ; OUTI
site 02B70   ; OUTI
site 02B72   ; OUTI
site 02B74   ; OUTI
site 02B76   ; OUTI
site 02B78   ; OUTI
site 02B7A   ; OUTI
site 02B7C   ; OUTI
site 02B7E   ; OUTI
site 02B80   ; OUTI
site 02B82   ; OUTI
site 02B84   ; OUTI
site 02B86   ; OUTI
site 02B88   ; OUTI
site 02B8A   ; OUTI
site 02B8C   ; OUTI
site 02B8E   ; OUTI
site 02B90   ; OUTI
site 02B92   ; OUTI
site 02B94   ; OUTI
site 02B96   ; OUTI
site 02B98   ; OUTI
site 02B9A   ; OUTI
site 02B9C   ; OUTI
site 02B9E   ; OUTI
site 02BA0   ; OUTI
site 02BA2   ; OUTI
site 02BA4   ; OUTI
site 02BA6   ; OUTI
site 02BA8   ; OUTI
site 02BAA   ; OUTI
site 02BAC   ; OUTI
site 02BAE   ; OUTI
site 02BB0   ; OUTI
site 02BB2   ; OUTI
site 02BB4   ; OUTI
site 02BB6   ; OUTI
site 02BB8   ; OUTI
site 02BBA   ; OUTI
site 02BBC   ; OUTI
site 02BBE   ; OUTI
site 02BC0   ; OUTI
site 02BC2   ; OUTI
site 02BC4   ; OUTI
site 02BC6   ; OUTI
site 02BC8   ; OUTI
site 02BCA   ; OUTI
site 02BCC   ; OUTI
site 02BCE   ; OUTI
site 02BD0   ; OUTI
site 02BD2   ; OUTI
site 02BD4   ; OUTI
site 02BD6   ; OUTI
site 02BD8   ; OUTI
site 02BDA   ; OUTI
site 02BDC   ; OUTI
site 02BDE   ; OUTI
site 02BE0   ; OUTI
site 02BE2   ; OUTI
site 02BE4   ; OUTI
site 02BE6   ; OUTI
site 02BE8   ; OUTI
site 02BEA   ; OUTI
site 02BEC   ; OUTI
site 02BEE   ; OUTI
site 02BF0   ; OUTI
site 02BF2   ; OUTI
site 02BF4   ; OUTI
site 02BF6   ; OUTI
site 02BF8   ; OUTI
site 02BFA   ; OUTI
site 02BFC   ; OUTI
site 02BFE   ; OUTI
site 02C00   ; OUTI
site 02C02   ; OUTI
site 02C04   ; OUTI
site 02C06   ; OUTI
site 02C08   ; OUTI
site 02C0A   ; OUTI
site 02C0C   ; OUTI
site 02C0E   ; OUTI
site 02C10   ; OUTI
site 02C12   ; OUTI
site 02C14   ; OUTI
site 02C16   ; OUTI
site 02C18   ; OUTI
site 02C1A   ; OUTI
site 02C1C   ; OUTI
site 02C1E   ; OUTI
site 02C20   ; OUTI
site 02C22   ; OUTI
site 02C24   ; OUTI
site 02C33   ; OUT ($BF),A
site 02C39   ; OUT ($BF),A
site 02C49   ; OUTI
site 02C4B   ; OUTI
site 02C4D   ; OUTI
site 02C4F   ; OUTI
site 02C51   ; OUTI
site 02C53   ; OUTI
site 02C55   ; OUTI
site 02C57   ; OUTI
site 02C59   ; OUTI
site 02C5B   ; OUTI
site 02C5D   ; OUTI
site 02C5F   ; OUTI
site 02C61   ; OUTI
site 02C63   ; OUTI
site 02C65   ; OUTI
site 02C67   ; OUTI
site 02C69   ; OUTI
site 02C6B   ; OUTI
site 02C6D   ; OUTI
site 02C6F   ; OUTI
site 02C71   ; OUTI
site 02C73   ; OUTI
site 02C75   ; OUTI
site 02C77   ; OUTI
site 02C79   ; OUTI
site 02C7B   ; OUTI
site 02C7D   ; OUTI
site 02C7F   ; OUTI
site 02C81   ; OUTI
site 02C83   ; OUTI
site 02C85   ; OUTI
site 02C87   ; OUTI
site 02D36   ; OUT ($BE),A
site 02D3B   ; OUT ($BE),A
site 02D40   ; OUT ($BE),A
site 02D45   ; OUT ($BE),A
site 02DAC   ; OUT ($BE),A
site 02DB3   ; OUT ($BE),A
site 02DB8   ; OUT ($BE),A
site 02DC5   ; OUT ($BE),A
site 0664E   ; OUT ($BF),A
site 06652   ; OUT ($BF),A
site 06657   ; OUTI
site 06659   ; OUTI
site 0665B   ; OUTI
site 0665D   ; OUTI
site 0665F   ; OUTI
site 06661   ; OUTI
site 06663   ; OUTI
site 06665   ; OUTI
site 06667   ; OUTI
site 06669   ; OUTI
site 0666B   ; OUTI
site 0666D   ; OUTI
site 0666F   ; OUTI
site 06671   ; OUTI
site 06673   ; OUTI
site 06675   ; OUTI
site 06677   ; OUTI
site 06679   ; OUTI
site 0667B   ; OUTI
site 0667D   ; OUTI
site 0667F   ; OUTI
site 06681   ; OUTI
site 06683   ; OUTI
site 06685   ; OUTI
site 06687   ; OUTI
site 06689   ; OUTI
site 0668B   ; OUTI
site 0668D   ; OUTI
site 0668F   ; OUTI
site 06691   ; OUTI
site 06693   ; OUTI
site 06695   ; OUTI
site 066AB   ; OUT ($BF),A
site 066AF   ; OUT ($BF),A
site 066B4   ; OUTI
site 066B6   ; OUTI
site 066B8   ; OUTI
site 066BA   ; OUTI
site 066BC   ; OUTI
site 066BE   ; OUTI
site 066C0   ; OUTI
site 066C2   ; OUTI
site 066C4   ; OUTI
site 066C6   ; OUTI
site 066C8   ; OUTI
site 066CA   ; OUTI
site 066CC   ; OUTI
site 066CE   ; OUTI
site 066D0   ; OUTI
site 066D2   ; OUTI
site 066D4   ; OUTI
site 066D6   ; OUTI
site 066D8   ; OUTI
site 066DA   ; OUTI
site 066DC   ; OUTI
site 066DE   ; OUTI
site 066E0   ; OUTI
site 066E2   ; OUTI
site 066E4   ; OUTI
site 066E6   ; OUTI
site 066E8   ; OUTI
site 066EA   ; OUTI
site 066EC   ; OUTI
site 066EE   ; OUTI
site 066F0   ; OUTI
site 066F2   ; OUTI
site 066F8   ; OUT ($BF),A
site 066FC   ; OUT ($BF),A
site 06701   ; OUTI
site 06703   ; OUTI
site 06705   ; OUTI
site 06707   ; OUTI
site 06709   ; OUTI
site 0670B   ; OUTI
site 0670D   ; OUTI
site 0670F   ; OUTI
site 06711   ; OUTI
site 06713   ; OUTI
site 06715   ; OUTI
site 06717   ; OUTI
site 06719   ; OUTI
site 0671B   ; OUTI
site 0671D   ; OUTI
site 0671F   ; OUTI
site 06721   ; OUTI
site 06723   ; OUTI
site 06725   ; OUTI
site 06727   ; OUTI
site 06729   ; OUTI
site 0672B   ; OUTI
site 0672D   ; OUTI
site 0672F   ; OUTI
site 06731   ; OUTI
site 06733   ; OUTI
site 06735   ; OUTI
site 06737   ; OUTI
site 06739   ; OUTI
site 0673B   ; OUTI
site 0673D   ; OUTI
site 0673F   ; OUTI
site 07C58   ; OUT ($BE),A
site 07C5F   ; OUT ($BE),A
site 07C65   ; OUT ($BE),A
site 07C6C   ; OUT ($BE),A
site 10360   ; OUT ($7F),A
site 10366   ; OUT ($7F),A
site 10371   ; OUT ($7F),A
site 10378   ; OUT ($7F),A
site 10380   ; OUT ($7F),A
mapst 0008A   ; LD ($FFFF),A
mapst 000B4   ; LD ($FFFF),A
mapst 000C2   ; LD ($FFFF),A
mapst 00257   ; LD ($FFFF),A
mapst 00294   ; LD ($FFFF),A
mapst 0029C   ; LD ($FFFF),A
mapst 0035F   ; LD ($FFFF),A
mapst 0050F   ; LD ($FFFF),A
mapst 0052C   ; LD ($FFFF),A
mapst 005D7   ; LD ($FFFF),A
mapst 00828   ; LD ($FFFF),A
mapst 00838   ; LD ($FFFF),A
mapst 00BC1   ; LD ($FFFF),A
mapst 00BF5   ; LD ($FFFF),A
mapst 00C60   ; LD ($FFFF),A
mapst 00C69   ; LD ($FFFF),A
mapst 00C74   ; LD ($FFFF),A
mapst 00CA0   ; LD ($FFFF),A
mapst 00CB0   ; LD ($FFFF),A
mapst 00CBB   ; LD ($FFFF),A
mapst 00CC5   ; LD ($FFFF),A
mapst 00CE9   ; LD ($FFFF),A
mapst 00E48   ; LD ($FFFF),A
mapst 00E7B   ; LD ($FFFF),A
mapst 00EBA   ; LD ($FFFF),A
mapst 00ECA   ; LD ($FFFF),A
mapst 00F34   ; LD ($FFFF),A
mapst 0102B   ; LD ($FFFF),A
mapst 01048   ; LD ($FFFF),A
mapst 01B21   ; LD ($FFFF),A
mapst 01C46   ; LD ($FFFF),A
mapst 01EB1   ; LD ($FFFF),A
mapst 021A4   ; LD ($FFFF),A
mapst 021AC   ; LD ($FFFF),A
mapst 022BB   ; LD ($FFFF),A
mapst 022CE   ; LD ($FFFF),A
mapst 023D1   ; LD ($FFFF),A
mapst 025B1   ; LD ($FFFF),A
mapst 027C2   ; LD ($FFFF),A
mapst 02835   ; LD ($FFFF),A
mapst 028BF   ; LD ($FFFF),A
mapst 0299C   ; LD ($FFFF),A
mapst 029D4   ; LD ($FFFF),A
mapst 02C3F   ; LD ($FFFF),A
mapst 02C96   ; LD ($FFFF),A
mapst 02CC6   ; LD ($FFFF),A
mapst 02D02   ; LD ($FFFF),A
mapst 02D7B   ; LD ($FFFF),A
mapst 02E4F   ; LD ($FFFF),A
mapst 02E57   ; LD ($FFFF),A
mapst 040A2   ; LD ($FFFF),A
mapst 0411B   ; LD ($FFFF),A
mapst 04132   ; LD ($FFFF),A
mapst 04174   ; LD ($FFFF),A
mapst 041EC   ; LD ($FFFF),A
mapst 041FD   ; LD ($FFFF),A
mapst 042ED   ; LD ($FFFF),A
mapst 04396   ; LD ($FFFF),A
mapst 043E4   ; LD ($FFFF),A
mapst 04430   ; LD ($FFFF),A
mapst 0444B   ; LD ($FFFF),A
mapst 04456   ; LD ($FFFF),A
mapst 04473   ; LD ($FFFF),A
mapst 064AD   ; LD ($FFFF),A
mapst 065D0   ; LD ($FFFF),A
mapst 06BC7   ; LD ($FFFF),A
mapst 06BD1   ; LD ($FFFF),A
mapst 07C80   ; LD ($FFFF),A
mapst 07CAB   ; LD ($FFFF),A
mapst 07CC6   ; LD ($FFFF),A
mapst 07CD7   ; LD ($FFFF),A
mapst 07CFC   ; LD ($FFFF),A
mapst 07D15   ; LD ($FFFF),A
mapst 07D1D   ; LD ($FFFF),A
mapst 07E17   ; LD ($FFFF),A
mapst 07E9B   ; LD ($FFFF),A
asm 02A8D 5          ; $2A8D: the sprite table upload and the sprite pattern upload: page 0 sprt
    rst $00
    db far_io, pg_sprt, ent_sprt
    ret
endasm
asm 02C26 5          ; $2C26: the sprite pattern upload: page 0 spat
    rst $00
    db far_io, pg_spat, ent_spat
    ret
endasm
asm 01957 5          ; $1957: the column writer for ($D7F7)/($D7F9): page 0 colb
    rst $00
    db far_io, pg_colb, ent_colb
    ret
endasm
asm 01968 5          ; $1968: the column writer for ($D7F3)/($D7F5): page 0 cola
    rst $00
    db far_io, pg_cola, ent_cola
    ret
endasm
asm 019A5 5          ; $19A5: the double column writer: page 0 colc
    rst $00
    db far_io, pg_colc, ent_colc
    ret
endasm
asm 019E4 5          ; $19E4: the row writer for source ($D813), VRAM ($D815): page 0 rowb
    rst $00
    db far_io, pg_rowb, ent_rowb
    ret
endasm
asm 019EE 5          ; $19EE: the row writer for source ($D80F), VRAM ($D811): page 0 rowa
    rst $00
    db far_io, pg_rowa, ent_rowa
    ret
endasm
asm 06631 5          ; $6631: the rectangle writer: page 0 rect
    rst $00
    db far_io, pg_rect, ent_rect
    ret
endasm
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# James Pond 2 - Codename RoboCod (Europe, Brazil).cht, "Infinite Energy" (also in the Action
# Replay file): RAM $DA7E is the energy, 3 at the start; held at 3 a hit costs nothing
poke "Infinite energy"
ar 00DA-7E03
endpoke

# James Pond 2 - Codename RoboCod (Europe, Brazil).cht, "Infinite Lives" (also in the Action
# Replay file): RAM $DA7D is the lives count; held at 3 the count never falls
poke "Infinite lives"
ar 00DA-7D03
endpoke

# James Pond 2 - Codename RoboCod (Europe, Brazil).cht, "Infinite Continues" (also in the Action
# Replay file): RAM $DA7C is the continues count; held at 3 the count never falls
poke "Infinite continues"
ar 00DA-7C03
endpoke

# James Pond 2 - Codename RoboCod (Europe, Brazil).cht, "Invincible" (also in the Action Replay
# file): RAM $DAC3 is the timer that follows a hit; held at 3 no hit takes energy
poke "Invincibility"
ar 00DA-C303
endpoke

# James Pond 2 - Codename RoboCod (Europe, Brazil).cht, "Start with ?? Lives, instead of 3":
# the game's start value for the lives count at $0575
poke "Start lives"
gg ??5-75F-E66
endpoke

# James Pond 2 - Codename RoboCod (Europe, Brazil).cht, "Start with 4 Health Bars, instead of
# 3" and "Start with 5 Health Bars": the two places that set the start energy, $057A and $06E3,
# take one value together
poke "Start energy"
gg ??5-7AF-E66
gg ??6-E3F-E66
endpoke

page 0 cola colb colc rowa rowb rect spat sprt
; The frame handler's name table writers, with jt_vwrite. They run in the frame handler, with
; interrupts off, on their own stack, and keep IX and IY; the handler saves every other register.
;
; cola, colb, colc: the column writers $1968 and $1957 (one cell a row) and $19A5 (two cells a
; row): 28 rows, VRAM step $40 with the address wrapping from $3F00 to $3800, source step $50 in
; the ring $CA00-$D3FF (H at $D4 or above: H - $0A). Then ($D7F2) = 0, as the game's loops end.
cola:   ld (psp),sp
        ld sp,pstk
        push ix
        push iy
        ld hl,($D7F3)
        ld de,($D7F5)
        ld bc,$021C
        jr colgo
colb:   ld (psp),sp
        ld sp,pstk
        push ix
        push iy
        ld hl,($D7F7)
        ld de,($D7F9)
        ld bc,$021C
        jr colgo
colc:   ld (psp),sp
        ld sp,pstk
        push ix
        push iy
        ld hl,($D7F3)
        ld de,($D7F5)
        ld bc,$041C
colgo:  ld a,b
        ld (c_len),a
c_seg:  ld (c_src),hl
        ld (c_dst),de
        ld b,0                  ; rows in this segment
c_row:  inc b
        dec c
        xor a
        ld (c_wrap),a
        push bc
        ld bc,$0050
        add hl,bc
        ld a,h
        cp $D4
        jr c,c_s
        sub $0A
        ld h,a
        ld a,1
        ld (c_wrap),a
c_s:    ex de,hl
        ld bc,$0040
        add hl,bc
        ld a,h
        and $3F
        cp $3F
        jr c,c_d
        ld a,h
        sub 7
        ld h,a
        ld a,1
        ld (c_wrap),a
c_d:    ex de,hl
        pop bc
        ld a,c
        or a
        jr z,c_out
        ld a,(c_wrap)
        or a
        jr z,c_row
c_out:  push hl
        push de
        push bc
        ld c,b
        ld a,(c_len)
        ld b,a
        ld hl,(c_src)
        ld de,(c_dst)
        ld ix,$0050
        ld iy,$0040
        xor a
        call jt_vwrite
        pop bc
        pop de
        pop hl
        ld a,c
        or a
        jr nz,c_seg
        ld ($D7F2),a
        jp pexit

; rowa, rowb: the row writers $19EE and $19E4 with $19F9-$1AD5. One name table row of 64 bytes
; from the VRAM address in the row, wrapping to the row's start, from an 80-byte source ring
; that holds 2 * (40 - ($D817)) bytes up to its end. The bytes go in the chunks the game's
; loop makes, one jt_vwrite each. Then ($D80E) = 0.
rowa:   ld (psp),sp
        ld sp,pstk
        push ix
        push iy
        ld de,($D811)
        ld hl,($D80F)
        jr rowgo
rowb:   ld (psp),sp
        ld sp,pstk
        push ix
        push iy
        ld de,($D815)
        ld hl,($D813)
rowgo:  ld a,($D817)                ; HL = source, DE = VRAM address
        neg
        add a,$28
        sla a
        ld (r_e),a              ; bytes up to the source ring's end
        ld a,e
        and $C0
        ld (r_row),a            ; the row's start
        ld a,e
        and $3F
        neg
        add a,$40
        ld (r_d),a              ; bytes up to the row's end
        ld a,$40
        ld (r_c),a              ; bytes left
r_lp:   ld a,(r_d)
        ld b,a
        ld a,(r_c)
        cp b
        jr c,r_m1
        ld a,b
r_m1:   ld b,a
        ld a,(r_e)
        cp b
        jr c,r_m2
        ld a,b
r_m2:   ld b,a                  ; B = min(C, D, E)
        ld c,1
        ld ix,0
        ld iy,0
        xor a
        call jt_vwrite
        ld a,l
        add a,b
        ld l,a
        adc a,h
        sub l
        ld h,a                  ; source + B
        ld a,e
        add a,b
        ld e,a                  ; VRAM address + B, inside the row
        ld a,(r_c)
        sub b
        jr z,r_end
        ld (r_c),a
        ld a,(r_e)
        sub b
        jr nz,r_e1
        push bc
        ld bc,$0050
        and a
        sbc hl,bc
        pop bc
        ld a,$50
r_e1:   ld (r_e),a
        ld a,(r_d)
        sub b
        jr nz,r_d1
        ld a,(r_row)
        ld e,a
        ld a,$40
r_d1:   ld (r_d),a
        jr r_lp
r_end:  ld ($D80E),a
        jp pexit

; rect: the rectangle writer $6631-$6753, from the buffer at $DDB6, ($DDAC) rows at the VRAM
; address ($DDAA), step $40, the address wrapping from $3F00 to $3800. ($DDA3) = 1: each row is
; the OUTIs from ($DDAE) to $6697. ($DDA3) = 2: the OUTIs from ($DDAE) to $66F4, then from the
; row's start the OUTIs from ($DDB0) to $6741. Then ($DDA3) = 0.
rect:   ld (psp),sp
        ld sp,pstk
        push ix
        push iy
        ld de,($DDAE)
        ld a,($DDA3)
        dec a
        jr nz,t_two
        ld hl,$6697
        and a
        sbc hl,de
        srl l
        ld a,l
        ld (t_n1),a
        xor a
        ld (t_n2),a
        jr t_go
t_two:  ld hl,$66F4
        and a
        sbc hl,de
        srl l
        ld a,l
        ld (t_n1),a
        ld de,($DDB0)
        ld hl,$6741
        and a
        sbc hl,de
        srl l
        ld a,l
        ld (t_n2),a
t_go:   ld hl,$DDB6
        ld de,($DDAA)
        ld a,($DDAC)
        ld c,a
        ld ix,0
        ld iy,0
t_row:  push bc
        push de
        ld c,1
        ld a,(t_n1)
        or a
        jr z,t_a
        ld b,a
        xor a
        call jt_vwrite
        ld a,b
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
t_a:    ld a,(t_n2)
        or a
        jr z,t_b
        ld b,a
        ld a,e
        and $C0
        ld e,a
        xor a
        call jt_vwrite
        ld a,b
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
t_b:    pop de
        ex de,hl
        ld bc,$0040
        add hl,bc
        ld a,h
        cp $7F
        jr c,t_w
        ld h,$78
t_w:    ex de,hl
        pop bc
        dec c
        jr nz,t_row
        xor a
        ld ($DDA3),a
        jp pexit

; sprt: the sprite table upload $2A8D-$2C25, then the sprite pattern upload as spat. The 64 Y
; bytes from $D400 to VRAM $3F00 and the 128 X and tile bytes from $D460 to $3F80, one
; jt_vwrite each; the game's code then goes on into $2C26.
sprt:   ld (psp),sp
        ld sp,pstk
        push ix
        push iy
        ld hl,$D400
        ld de,$3F00
        ld bc,$4001
        ld ix,0
        ld iy,0
        xor a
        call jt_vwrite
        ld hl,$D460
        ld de,$3F80
        ld bc,$8001
        xor a
        call jt_vwrite
        jr s_go

; spat: the sprite pattern upload $2C26-$2C8D. ($D7BD) entries from $D539, up to a first byte
; $AA: the VRAM address (2 bytes), the bank less 6, the source address; 32 bytes each. The
; bank goes to $FFFF through the runtime, as the game's write at $2C3F, but not again for an
; entry with the bank the entry before wrote; the bytes go with jt_vwrite from the source as
; the game then sees it. Before each tile, tw_cnt ($E083, the tile bytes since the runtime's
; last conversion) is held under 480, so no tile write reaches 512 and starts a conversion
; (and the once-a-frame work after it) before the last tile. After the last entry, the last
; tile is written again (spad) until tw_cnt reaches 512: the runtime then converts the tiles
; at the end of that write, here in the frame handler, and not in the once-a-frame work,
; which can start before the handler gets here.
spat:   ld (psp),sp
        ld sp,pstk
        push ix
        push iy
s_go:   xor a
        ld (s_n),a
        ld a,($D7BD)
        or a
        jr z,s_end
        ld b,a
        ld a,$FF
        ld (s_bank),a
        ld hl,$D539
s_lp:   ld a,(hl)
        cp $AA
        jr z,s_end
        ld e,a
        inc hl
        ld d,(hl)
        inc hl
        ld a,(hl)
        inc hl
        add a,$06
        ld c,a
        ld a,(s_bank)
        cp c
        jr z,s_same             ; the bank the last entry wrote: no write
        ld a,c
        ld (s_bank),a
        rst $00
        db $13, 0               ; LD ($FFFF),A
s_same:
        push bc
        push de
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ex (sp),hl              ; HL = VRAM address, the table pointer on the stack
        ex de,hl                ; HL = source, DE = VRAM address
        ld (s_src),hl
        ld (s_dst),de
        push hl
        ld hl,($E083)           ; tw_cnt: held under 480, so this write does not reach 512
        ld a,h
        cp 1
        jr c,s_ok
        jr nz,s_cap
        ld a,l
        cp $E0
        jr c,s_ok
s_cap:  ld hl,$01DF
        ld ($E083),hl
s_ok:   pop hl
        ld bc,$2001
        ld ix,0
        ld iy,0
        xor a
        call jt_vwrite
        ld a,1
        ld (s_n),a
        pop hl
        pop bc
        djnz s_lp
s_end:  call spad
        jp pexit
; spad: with a tile written (s_n), and tw_cnt between 1 and 511, the last tile (s_src to
; s_dst, its bank still in slot 2) written again (512 - tw_cnt) / 32 times, rounded up, in
; one jt_vwrite. The same bytes to the same place: VRAM and the VDP state end as after the
; game's last tile.
spad:   ld a,(s_n)
        or a
        ret z
        ld hl,($E083)           ; tw_cnt
        ld a,h
        or l
        ret z
        ld a,h
        cp 2
        ret nc
        ex de,hl
        ld hl,512+31
        or a
        sbc hl,de
        ld b,5
.div:   srl h
        rr l
        djnz .div
        ld c,l                  ; 1 to 16 tiles
        ld hl,(s_src)
        ld de,(s_dst)
        ld b,32
        ld ix,0
        ld iy,0
        xor a
        jp jt_vwrite
pexit:  pop iy
        pop ix
        ld sp,(psp)
        ret
psp:    dw 0
c_len:  db 0
c_wrap: db 0
c_src:  dw 0
c_dst:  dw 0
r_c:    db 0
r_d:    db 0
r_e:    db 0
r_row:  db 0
s_bank: db 0
s_n:    db 0
s_src:  dw 0
s_dst:  dw 0
t_n1:   db 0
t_n2:   db 0
        ds 64
pstk:
endpage
