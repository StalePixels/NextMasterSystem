# SpellCaster (USA, Europe, Brazil) (En), CRC32 4752CAE7, 512K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from the sitescan output with a 600 s reference I/O log, then
# decided by hand.
#
# Decisions:
# - No free RST vector: the game uses RST $08, $10, $20, $28, $30 and $38, and $0018 is
#   inside the RST $10 routine. $0000-$0002 (DI; IM 1) becomes the io vector, and the game
#   starts at $0003 (LD SP,$DFF0). The game has no RST $00 and no jump to $0000 of its own:
#   the C7 at $0185 is in the word table at $0173, and the one at $7EE3 in bank 18 is data
#   reached only through a misread table.
# - $03DD sets the VDP address and runs into an unrolled block of 8-byte groups (OUTI, OUTI,
#   OUT ($BE),A, OUT ($BE),A) from $03E3 to the RET at $0423; its callers enter it at a
#   group start. $0424-$0463 is a run of 32 OUTI before the RET at $0464. Every
#   instruction of both is patched. The address $0400 that the scanner takes from a store
#   at $5571 is not an entry: it is the second byte of the OUT ($BE),A at $03FF.
# - $AE8A-$B389 in bank 2 is a run of 768 OUTI before the RET at $B38A. The sprite table
#   writer enters it at $B30C ($02FE) and $B28A ($030E); bank 18 stores entries such as
#   $AE8A, $AECA and $B08A at $C194 ($578A), and $3108 jumps there with JP (IX). Every
#   OUTI of the run is patched.
# - Bank 21 holds code that runs in slot 1 ($FFFE = $95). The scanner reached it only from
#   the reference log; its VDP writes at $549B8-$549C0, $54BC1-$54BC8, $55765-$55778,
#   $557C5-$557D5 and $5583A-$5584D, and the VRAM fill at $4BD80 in bank 18, are patched
#   from the byte scan, read by hand.
# - The game writes bank numbers with bit 7 set ($82 for bank 2); the mapper masks them.
name SpellCaster
cart 4752CAE7
hz any		; No-Intro regions USA, Europe, Brazil
vector 00 io
start 0003
site 00009   ; OUT ($BF),A
site 0000C   ; OUT ($BF),A
otir 00033   ; OUTI
site 00137   ; OUT ($3E),A
site 0013F   ; OUT ($F2),A
site 00142   ; IN A,($F2)
site 00154   ; OUT ($F2),A
site 0015C   ; OUT ($3E),A
site 00188   ; IN A,($BF)
site 00197   ; IN A,($DD)
site 001F1   ; OUT ($BE),A
otir 00203   ; OUTI
site 00217   ; OUTI
site 0021B   ; OUT (C),A
site 00231   ; INI
site 00251   ; OUT ($BE),A
site 00256   ; OUT ($BE),A
site 00263   ; OUTI
otir 00278   ; OUTI
site 0028F   ; OUTI
site 00295   ; OUT (C),A
site 002AE   ; OUTI
site 002B4   ; OUT (C),A
site 002D7   ; OUT (C),D
site 002FB   ; OUT (C),B
site 00305   ; OUT ($BE),A
site 00317   ; OTIR
site 0031A   ; OUT ($BE),A
site 00357   ; OUT (C),D
site 00359   ; IN A,($BE)
site 0035B   ; IN A,($BE)
site 0035D   ; IN A,($BE)
site 00367   ; OUTI
site 00369   ; IN A,($BE)
site 0036B   ; IN A,($BE)
site 0036D   ; IN A,($BE)
site 0038C   ; OUT ($BF),A
site 0038F   ; OUT ($BF),A
site 00394   ; OUT ($BE),A
site 003E3   ; OUTI
site 003E5   ; OUTI
site 003E7   ; OUT ($BE),A
site 003E9   ; OUT ($BE),A
site 003EB   ; OUTI
site 003ED   ; OUTI
site 003EF   ; OUT ($BE),A
site 003F1   ; OUT ($BE),A
site 003F3   ; OUTI
site 003F5   ; OUTI
site 003F7   ; OUT ($BE),A
site 003F9   ; OUT ($BE),A
site 003FB   ; OUTI
site 003FD   ; OUTI
site 003FF   ; OUT ($BE),A
site 00401   ; OUT ($BE),A
site 00403   ; OUTI
site 00405   ; OUTI
site 00407   ; OUT ($BE),A
site 00409   ; OUT ($BE),A
site 0040B   ; OUTI
site 0040D   ; OUTI
site 0040F   ; OUT ($BE),A
site 00411   ; OUT ($BE),A
site 00413   ; OUTI
site 00415   ; OUTI
site 00417   ; OUT ($BE),A
site 00419   ; OUT ($BE),A
site 0041B   ; OUTI
site 0041D   ; OUTI
site 0041F   ; OUT ($BE),A
site 00421   ; OUT ($BE),A
site 00424   ; OUTI
site 00426   ; OUTI
site 00428   ; OUTI
site 0042A   ; OUTI
site 0042C   ; OUTI
site 0042E   ; OUTI
site 00430   ; OUTI
site 00432   ; OUTI
site 00434   ; OUTI
site 00436   ; OUTI
site 00438   ; OUTI
site 0043A   ; OUTI
site 0043C   ; OUTI
site 0043E   ; OUTI
site 00440   ; OUTI
site 00442   ; OUTI
site 00444   ; OUTI
site 00446   ; OUTI
site 00448   ; OUTI
site 0044A   ; OUTI
site 0044C   ; OUTI
site 0044E   ; OUTI
site 00450   ; OUTI
site 00452   ; OUTI
site 00454   ; OUTI
site 00456   ; OUTI
site 00458   ; OUTI
site 0045A   ; OUTI
site 0045C   ; OUTI
site 0045E   ; OUTI
site 00460   ; OUTI
site 00462   ; OUTI
site 00467   ; OUT ($BE),A
site 0046C   ; OUT ($BE),A
site 00471   ; OUT ($BE),A
site 00476   ; OUT ($BE),A
site 0047B   ; OUT ($BE),A
site 00480   ; OUT ($BE),A
site 00485   ; OUT ($BE),A
site 0048A   ; OUT ($BE),A
site 0048F   ; OUT ($BE),A
site 00494   ; OUT ($BE),A
site 00499   ; OUT ($BE),A
site 0049E   ; OUT ($BE),A
site 004A3   ; OUT ($BE),A
site 004A8   ; OUT ($BE),A
site 004AD   ; OUT ($BE),A
site 004B2   ; OUT ($BE),A
site 004B7   ; OUT ($BE),A
site 004BC   ; OUT ($BE),A
site 004C1   ; OUT ($BE),A
site 004C6   ; OUT ($BE),A
site 004CB   ; OUT ($BE),A
site 004D0   ; OUT ($BE),A
site 004D5   ; OUT ($BE),A
site 004DA   ; OUT ($BE),A
site 004DF   ; OUT ($BE),A
site 004E4   ; OUT ($BE),A
site 004E9   ; OUT ($BE),A
site 004EE   ; OUT ($BE),A
site 004F3   ; OUT ($BE),A
site 004F8   ; OUT ($BE),A
site 004FD   ; OUT ($BE),A
site 00502   ; OUT ($BE),A
site 00595   ; IN A,($DC)
site 005AD   ; IN A,($DC)
site 00616   ; OUT ($BE),A
site 0061A   ; IN A,($BE)
site 00AA2   ; OUT ($BE),A
site 00AB0   ; OUT ($BE),A
site 00AC3   ; OUT ($BE),A
site 00AD0   ; OUT ($BE),A
otir 00AE3   ; OUTI
site 00C38   ; OTIR
site 0183C   ; OUTI
site 0183E   ; OUTI
site 01840   ; OUTI
site 01842   ; OUT ($BE),A
site 01844   ; OUTI
site 01846   ; OUTI
site 01848   ; OUTI
site 0184A   ; OUT ($BE),A
site 0184C   ; OUTI
site 0184E   ; OUTI
site 01850   ; OUTI
site 01852   ; OUT ($BE),A
site 01854   ; OUTI
site 01856   ; OUTI
site 01858   ; OUTI
site 0185A   ; OUT ($BE),A
site 0185C   ; OUTI
site 0185E   ; OUTI
site 01860   ; OUTI
site 01862   ; OUT ($BE),A
site 01864   ; OUTI
site 01866   ; OUTI
site 01868   ; OUTI
site 0186A   ; OUT ($BE),A
site 0186C   ; OUTI
site 0186E   ; OUTI
site 01870   ; OUTI
site 01872   ; OUT ($BE),A
site 01874   ; OUTI
site 01876   ; OUTI
site 01878   ; OUTI
site 0187A   ; OUT ($BE),A
otir 032A5   ; OUTI
site 032CF   ; OUT ($BE),A
site 032D6   ; OUT ($BE),A
site 046A8   ; OTIR
site 048B2   ; OUT ($BE),A
site 0794F   ; OUT ($BE),A
site 07956   ; OUT ($BE),A
site 08151   ; OUT ($F0),A
site 0815A   ; OUT ($F1),A
site 08172   ; OUT ($7F),A
site 08182   ; OUT (C),D
site 08188   ; OUT ($F1),A
site 081B9   ; OUT ($F0),A
site 081C7   ; OUT ($F1),A
site 081CE   ; OUT ($7F),A
site 081E7   ; OUT ($7F),A
site 081EB   ; OUT ($7F),A
site 08219   ; OTIR
site 08227   ; OTIR
site 08231   ; OUT ($F0),A
site 08237   ; OUT ($F1),A
site 08243   ; OUTI
site 08249   ; OUTI
site 0842F   ; OUT ($7F),A
site 08433   ; OUT ($7F),A
site 08451   ; OUT ($7F),A
site 08455   ; OUT ($7F),A
site 08459   ; OUT ($7F),A
site 084E9   ; OUT ($7F),A
site 084ED   ; OUT ($7F),A
site 0851B   ; OUT ($7F),A
site 0851F   ; OUT ($7F),A
site 08528   ; OUT ($7F),A
site 0852C   ; OUT ($7F),A
site 0852F   ; OUT ($7F),A
site 08595   ; OUT ($F0),A
site 0859C   ; OUT ($F1),A
site 085A4   ; OUT ($F0),A
site 085AA   ; OUT ($F1),A
site 0869F   ; OUT ($F0),A
site 086A9   ; OUT (C),L
site 086B2   ; OUT ($F0),A
site 086CD   ; OUT (C),H
site 086D5   ; OUT ($F0),A
site 086E3   ; OUT ($F1),A
site 086EF   ; OUT ($F0),A
site 086F8   ; OUT ($F1),A
site 0889B   ; OUT ($F0),A
site 088A3   ; OUT (C),A
site 088AA   ; OUT ($F0),A
site 088B2   ; OUT (C),A
site 088CD   ; OUT ($F0),A
site 088D6   ; OUT (C),A
site 088DB   ; OUT ($F0),A
site 088E1   ; OUTI
site 08952   ; OUT ($7F),A
site 08A1A   ; OUT ($7F),A
site 08A64   ; OUT ($7F),A
site 08A68   ; OUT ($7F),A
site 08A72   ; OUT ($7F),A
site 08A80   ; OUT ($7F),A
site 08AAE   ; OUT ($F0),A
site 08AC2   ; OUT ($F0),A
site 08AD0   ; OUT ($F1),A
site 08AE4   ; OUT (C),A
site 08AEF   ; OUT ($F0),A
site 08AF5   ; OUTI
site 08B00   ; OUT ($F0),A
site 08B14   ; OUT ($F0),A
site 08BA8   ; OUTI
site 08BAA   ; OUTI
site 08BAC   ; OUTI
site 08BAE   ; OUTI
site 08BB0   ; OUTI
site 08BB2   ; OUTI
site 08BB4   ; OUTI
site 08BB6   ; OUTI
site 08BB8   ; OUTI
site 08BBA   ; OUTI
site 08BBC   ; OUTI
site 08BC6   ; OUT (C),D
site 08BCC   ; OUT ($F1),A
site 08C0B   ; OUT ($7F),A
site 08C61   ; OUT ($7F),A
site 08CA0   ; OUT ($7F),A
site 08D02   ; OUT ($7F),A
site 08D22   ; OUT ($7F),A
site 08D62   ; OUT ($7F),A
site 08D6C   ; OUT ($7F),A
site 08DB4   ; OUT ($7F),A
site 0AE8A   ; OUTI
site 0AE8C   ; OUTI
site 0AE8E   ; OUTI
site 0AE90   ; OUTI
site 0AE92   ; OUTI
site 0AE94   ; OUTI
site 0AE96   ; OUTI
site 0AE98   ; OUTI
site 0AE9A   ; OUTI
site 0AE9C   ; OUTI
site 0AE9E   ; OUTI
site 0AEA0   ; OUTI
site 0AEA2   ; OUTI
site 0AEA4   ; OUTI
site 0AEA6   ; OUTI
site 0AEA8   ; OUTI
site 0AEAA   ; OUTI
site 0AEAC   ; OUTI
site 0AEAE   ; OUTI
site 0AEB0   ; OUTI
site 0AEB2   ; OUTI
site 0AEB4   ; OUTI
site 0AEB6   ; OUTI
site 0AEB8   ; OUTI
site 0AEBA   ; OUTI
site 0AEBC   ; OUTI
site 0AEBE   ; OUTI
site 0AEC0   ; OUTI
site 0AEC2   ; OUTI
site 0AEC4   ; OUTI
site 0AEC6   ; OUTI
site 0AEC8   ; OUTI
site 0AECA   ; OUTI
site 0AECC   ; OUTI
site 0AECE   ; OUTI
site 0AED0   ; OUTI
site 0AED2   ; OUTI
site 0AED4   ; OUTI
site 0AED6   ; OUTI
site 0AED8   ; OUTI
site 0AEDA   ; OUTI
site 0AEDC   ; OUTI
site 0AEDE   ; OUTI
site 0AEE0   ; OUTI
site 0AEE2   ; OUTI
site 0AEE4   ; OUTI
site 0AEE6   ; OUTI
site 0AEE8   ; OUTI
site 0AEEA   ; OUTI
site 0AEEC   ; OUTI
site 0AEEE   ; OUTI
site 0AEF0   ; OUTI
site 0AEF2   ; OUTI
site 0AEF4   ; OUTI
site 0AEF6   ; OUTI
site 0AEF8   ; OUTI
site 0AEFA   ; OUTI
site 0AEFC   ; OUTI
site 0AEFE   ; OUTI
site 0AF00   ; OUTI
site 0AF02   ; OUTI
site 0AF04   ; OUTI
site 0AF06   ; OUTI
site 0AF08   ; OUTI
site 0AF0A   ; OUTI
site 0AF0C   ; OUTI
site 0AF0E   ; OUTI
site 0AF10   ; OUTI
site 0AF12   ; OUTI
site 0AF14   ; OUTI
site 0AF16   ; OUTI
site 0AF18   ; OUTI
site 0AF1A   ; OUTI
site 0AF1C   ; OUTI
site 0AF1E   ; OUTI
site 0AF20   ; OUTI
site 0AF22   ; OUTI
site 0AF24   ; OUTI
site 0AF26   ; OUTI
site 0AF28   ; OUTI
site 0AF2A   ; OUTI
site 0AF2C   ; OUTI
site 0AF2E   ; OUTI
site 0AF30   ; OUTI
site 0AF32   ; OUTI
site 0AF34   ; OUTI
site 0AF36   ; OUTI
site 0AF38   ; OUTI
site 0AF3A   ; OUTI
site 0AF3C   ; OUTI
site 0AF3E   ; OUTI
site 0AF40   ; OUTI
site 0AF42   ; OUTI
site 0AF44   ; OUTI
site 0AF46   ; OUTI
site 0AF48   ; OUTI
site 0AF4A   ; OUTI
site 0AF4C   ; OUTI
site 0AF4E   ; OUTI
site 0AF50   ; OUTI
site 0AF52   ; OUTI
site 0AF54   ; OUTI
site 0AF56   ; OUTI
site 0AF58   ; OUTI
site 0AF5A   ; OUTI
site 0AF5C   ; OUTI
site 0AF5E   ; OUTI
site 0AF60   ; OUTI
site 0AF62   ; OUTI
site 0AF64   ; OUTI
site 0AF66   ; OUTI
site 0AF68   ; OUTI
site 0AF6A   ; OUTI
site 0AF6C   ; OUTI
site 0AF6E   ; OUTI
site 0AF70   ; OUTI
site 0AF72   ; OUTI
site 0AF74   ; OUTI
site 0AF76   ; OUTI
site 0AF78   ; OUTI
site 0AF7A   ; OUTI
site 0AF7C   ; OUTI
site 0AF7E   ; OUTI
site 0AF80   ; OUTI
site 0AF82   ; OUTI
site 0AF84   ; OUTI
site 0AF86   ; OUTI
site 0AF88   ; OUTI
site 0AF8A   ; OUTI
site 0AF8C   ; OUTI
site 0AF8E   ; OUTI
site 0AF90   ; OUTI
site 0AF92   ; OUTI
site 0AF94   ; OUTI
site 0AF96   ; OUTI
site 0AF98   ; OUTI
site 0AF9A   ; OUTI
site 0AF9C   ; OUTI
site 0AF9E   ; OUTI
site 0AFA0   ; OUTI
site 0AFA2   ; OUTI
site 0AFA4   ; OUTI
site 0AFA6   ; OUTI
site 0AFA8   ; OUTI
site 0AFAA   ; OUTI
site 0AFAC   ; OUTI
site 0AFAE   ; OUTI
site 0AFB0   ; OUTI
site 0AFB2   ; OUTI
site 0AFB4   ; OUTI
site 0AFB6   ; OUTI
site 0AFB8   ; OUTI
site 0AFBA   ; OUTI
site 0AFBC   ; OUTI
site 0AFBE   ; OUTI
site 0AFC0   ; OUTI
site 0AFC2   ; OUTI
site 0AFC4   ; OUTI
site 0AFC6   ; OUTI
site 0AFC8   ; OUTI
site 0AFCA   ; OUTI
site 0AFCC   ; OUTI
site 0AFCE   ; OUTI
site 0AFD0   ; OUTI
site 0AFD2   ; OUTI
site 0AFD4   ; OUTI
site 0AFD6   ; OUTI
site 0AFD8   ; OUTI
site 0AFDA   ; OUTI
site 0AFDC   ; OUTI
site 0AFDE   ; OUTI
site 0AFE0   ; OUTI
site 0AFE2   ; OUTI
site 0AFE4   ; OUTI
site 0AFE6   ; OUTI
site 0AFE8   ; OUTI
site 0AFEA   ; OUTI
site 0AFEC   ; OUTI
site 0AFEE   ; OUTI
site 0AFF0   ; OUTI
site 0AFF2   ; OUTI
site 0AFF4   ; OUTI
site 0AFF6   ; OUTI
site 0AFF8   ; OUTI
site 0AFFA   ; OUTI
site 0AFFC   ; OUTI
site 0AFFE   ; OUTI
site 0B000   ; OUTI
site 0B002   ; OUTI
site 0B004   ; OUTI
site 0B006   ; OUTI
site 0B008   ; OUTI
site 0B00A   ; OUTI
site 0B00C   ; OUTI
site 0B00E   ; OUTI
site 0B010   ; OUTI
site 0B012   ; OUTI
site 0B014   ; OUTI
site 0B016   ; OUTI
site 0B018   ; OUTI
site 0B01A   ; OUTI
site 0B01C   ; OUTI
site 0B01E   ; OUTI
site 0B020   ; OUTI
site 0B022   ; OUTI
site 0B024   ; OUTI
site 0B026   ; OUTI
site 0B028   ; OUTI
site 0B02A   ; OUTI
site 0B02C   ; OUTI
site 0B02E   ; OUTI
site 0B030   ; OUTI
site 0B032   ; OUTI
site 0B034   ; OUTI
site 0B036   ; OUTI
site 0B038   ; OUTI
site 0B03A   ; OUTI
site 0B03C   ; OUTI
site 0B03E   ; OUTI
site 0B040   ; OUTI
site 0B042   ; OUTI
site 0B044   ; OUTI
site 0B046   ; OUTI
site 0B048   ; OUTI
site 0B04A   ; OUTI
site 0B04C   ; OUTI
site 0B04E   ; OUTI
site 0B050   ; OUTI
site 0B052   ; OUTI
site 0B054   ; OUTI
site 0B056   ; OUTI
site 0B058   ; OUTI
site 0B05A   ; OUTI
site 0B05C   ; OUTI
site 0B05E   ; OUTI
site 0B060   ; OUTI
site 0B062   ; OUTI
site 0B064   ; OUTI
site 0B066   ; OUTI
site 0B068   ; OUTI
site 0B06A   ; OUTI
site 0B06C   ; OUTI
site 0B06E   ; OUTI
site 0B070   ; OUTI
site 0B072   ; OUTI
site 0B074   ; OUTI
site 0B076   ; OUTI
site 0B078   ; OUTI
site 0B07A   ; OUTI
site 0B07C   ; OUTI
site 0B07E   ; OUTI
site 0B080   ; OUTI
site 0B082   ; OUTI
site 0B084   ; OUTI
site 0B086   ; OUTI
site 0B088   ; OUTI
site 0B08A   ; OUTI
site 0B08C   ; OUTI
site 0B08E   ; OUTI
site 0B090   ; OUTI
site 0B092   ; OUTI
site 0B094   ; OUTI
site 0B096   ; OUTI
site 0B098   ; OUTI
site 0B09A   ; OUTI
site 0B09C   ; OUTI
site 0B09E   ; OUTI
site 0B0A0   ; OUTI
site 0B0A2   ; OUTI
site 0B0A4   ; OUTI
site 0B0A6   ; OUTI
site 0B0A8   ; OUTI
site 0B0AA   ; OUTI
site 0B0AC   ; OUTI
site 0B0AE   ; OUTI
site 0B0B0   ; OUTI
site 0B0B2   ; OUTI
site 0B0B4   ; OUTI
site 0B0B6   ; OUTI
site 0B0B8   ; OUTI
site 0B0BA   ; OUTI
site 0B0BC   ; OUTI
site 0B0BE   ; OUTI
site 0B0C0   ; OUTI
site 0B0C2   ; OUTI
site 0B0C4   ; OUTI
site 0B0C6   ; OUTI
site 0B0C8   ; OUTI
site 0B0CA   ; OUTI
site 0B0CC   ; OUTI
site 0B0CE   ; OUTI
site 0B0D0   ; OUTI
site 0B0D2   ; OUTI
site 0B0D4   ; OUTI
site 0B0D6   ; OUTI
site 0B0D8   ; OUTI
site 0B0DA   ; OUTI
site 0B0DC   ; OUTI
site 0B0DE   ; OUTI
site 0B0E0   ; OUTI
site 0B0E2   ; OUTI
site 0B0E4   ; OUTI
site 0B0E6   ; OUTI
site 0B0E8   ; OUTI
site 0B0EA   ; OUTI
site 0B0EC   ; OUTI
site 0B0EE   ; OUTI
site 0B0F0   ; OUTI
site 0B0F2   ; OUTI
site 0B0F4   ; OUTI
site 0B0F6   ; OUTI
site 0B0F8   ; OUTI
site 0B0FA   ; OUTI
site 0B0FC   ; OUTI
site 0B0FE   ; OUTI
site 0B100   ; OUTI
site 0B102   ; OUTI
site 0B104   ; OUTI
site 0B106   ; OUTI
site 0B108   ; OUTI
site 0B10A   ; OUTI
site 0B10C   ; OUTI
site 0B10E   ; OUTI
site 0B110   ; OUTI
site 0B112   ; OUTI
site 0B114   ; OUTI
site 0B116   ; OUTI
site 0B118   ; OUTI
site 0B11A   ; OUTI
site 0B11C   ; OUTI
site 0B11E   ; OUTI
site 0B120   ; OUTI
site 0B122   ; OUTI
site 0B124   ; OUTI
site 0B126   ; OUTI
site 0B128   ; OUTI
site 0B12A   ; OUTI
site 0B12C   ; OUTI
site 0B12E   ; OUTI
site 0B130   ; OUTI
site 0B132   ; OUTI
site 0B134   ; OUTI
site 0B136   ; OUTI
site 0B138   ; OUTI
site 0B13A   ; OUTI
site 0B13C   ; OUTI
site 0B13E   ; OUTI
site 0B140   ; OUTI
site 0B142   ; OUTI
site 0B144   ; OUTI
site 0B146   ; OUTI
site 0B148   ; OUTI
site 0B14A   ; OUTI
site 0B14C   ; OUTI
site 0B14E   ; OUTI
site 0B150   ; OUTI
site 0B152   ; OUTI
site 0B154   ; OUTI
site 0B156   ; OUTI
site 0B158   ; OUTI
site 0B15A   ; OUTI
site 0B15C   ; OUTI
site 0B15E   ; OUTI
site 0B160   ; OUTI
site 0B162   ; OUTI
site 0B164   ; OUTI
site 0B166   ; OUTI
site 0B168   ; OUTI
site 0B16A   ; OUTI
site 0B16C   ; OUTI
site 0B16E   ; OUTI
site 0B170   ; OUTI
site 0B172   ; OUTI
site 0B174   ; OUTI
site 0B176   ; OUTI
site 0B178   ; OUTI
site 0B17A   ; OUTI
site 0B17C   ; OUTI
site 0B17E   ; OUTI
site 0B180   ; OUTI
site 0B182   ; OUTI
site 0B184   ; OUTI
site 0B186   ; OUTI
site 0B188   ; OUTI
site 0B18A   ; OUTI
site 0B18C   ; OUTI
site 0B18E   ; OUTI
site 0B190   ; OUTI
site 0B192   ; OUTI
site 0B194   ; OUTI
site 0B196   ; OUTI
site 0B198   ; OUTI
site 0B19A   ; OUTI
site 0B19C   ; OUTI
site 0B19E   ; OUTI
site 0B1A0   ; OUTI
site 0B1A2   ; OUTI
site 0B1A4   ; OUTI
site 0B1A6   ; OUTI
site 0B1A8   ; OUTI
site 0B1AA   ; OUTI
site 0B1AC   ; OUTI
site 0B1AE   ; OUTI
site 0B1B0   ; OUTI
site 0B1B2   ; OUTI
site 0B1B4   ; OUTI
site 0B1B6   ; OUTI
site 0B1B8   ; OUTI
site 0B1BA   ; OUTI
site 0B1BC   ; OUTI
site 0B1BE   ; OUTI
site 0B1C0   ; OUTI
site 0B1C2   ; OUTI
site 0B1C4   ; OUTI
site 0B1C6   ; OUTI
site 0B1C8   ; OUTI
site 0B1CA   ; OUTI
site 0B1CC   ; OUTI
site 0B1CE   ; OUTI
site 0B1D0   ; OUTI
site 0B1D2   ; OUTI
site 0B1D4   ; OUTI
site 0B1D6   ; OUTI
site 0B1D8   ; OUTI
site 0B1DA   ; OUTI
site 0B1DC   ; OUTI
site 0B1DE   ; OUTI
site 0B1E0   ; OUTI
site 0B1E2   ; OUTI
site 0B1E4   ; OUTI
site 0B1E6   ; OUTI
site 0B1E8   ; OUTI
site 0B1EA   ; OUTI
site 0B1EC   ; OUTI
site 0B1EE   ; OUTI
site 0B1F0   ; OUTI
site 0B1F2   ; OUTI
site 0B1F4   ; OUTI
site 0B1F6   ; OUTI
site 0B1F8   ; OUTI
site 0B1FA   ; OUTI
site 0B1FC   ; OUTI
site 0B1FE   ; OUTI
site 0B200   ; OUTI
site 0B202   ; OUTI
site 0B204   ; OUTI
site 0B206   ; OUTI
site 0B208   ; OUTI
site 0B20A   ; OUTI
site 0B20C   ; OUTI
site 0B20E   ; OUTI
site 0B210   ; OUTI
site 0B212   ; OUTI
site 0B214   ; OUTI
site 0B216   ; OUTI
site 0B218   ; OUTI
site 0B21A   ; OUTI
site 0B21C   ; OUTI
site 0B21E   ; OUTI
site 0B220   ; OUTI
site 0B222   ; OUTI
site 0B224   ; OUTI
site 0B226   ; OUTI
site 0B228   ; OUTI
site 0B22A   ; OUTI
site 0B22C   ; OUTI
site 0B22E   ; OUTI
site 0B230   ; OUTI
site 0B232   ; OUTI
site 0B234   ; OUTI
site 0B236   ; OUTI
site 0B238   ; OUTI
site 0B23A   ; OUTI
site 0B23C   ; OUTI
site 0B23E   ; OUTI
site 0B240   ; OUTI
site 0B242   ; OUTI
site 0B244   ; OUTI
site 0B246   ; OUTI
site 0B248   ; OUTI
site 0B24A   ; OUTI
site 0B24C   ; OUTI
site 0B24E   ; OUTI
site 0B250   ; OUTI
site 0B252   ; OUTI
site 0B254   ; OUTI
site 0B256   ; OUTI
site 0B258   ; OUTI
site 0B25A   ; OUTI
site 0B25C   ; OUTI
site 0B25E   ; OUTI
site 0B260   ; OUTI
site 0B262   ; OUTI
site 0B264   ; OUTI
site 0B266   ; OUTI
site 0B268   ; OUTI
site 0B26A   ; OUTI
site 0B26C   ; OUTI
site 0B26E   ; OUTI
site 0B270   ; OUTI
site 0B272   ; OUTI
site 0B274   ; OUTI
site 0B276   ; OUTI
site 0B278   ; OUTI
site 0B27A   ; OUTI
site 0B27C   ; OUTI
site 0B27E   ; OUTI
site 0B280   ; OUTI
site 0B282   ; OUTI
site 0B284   ; OUTI
site 0B286   ; OUTI
site 0B288   ; OUTI
site 0B28A   ; OUTI
site 0B28C   ; OUTI
site 0B28E   ; OUTI
site 0B290   ; OUTI
site 0B292   ; OUTI
site 0B294   ; OUTI
site 0B296   ; OUTI
site 0B298   ; OUTI
site 0B29A   ; OUTI
site 0B29C   ; OUTI
site 0B29E   ; OUTI
site 0B2A0   ; OUTI
site 0B2A2   ; OUTI
site 0B2A4   ; OUTI
site 0B2A6   ; OUTI
site 0B2A8   ; OUTI
site 0B2AA   ; OUTI
site 0B2AC   ; OUTI
site 0B2AE   ; OUTI
site 0B2B0   ; OUTI
site 0B2B2   ; OUTI
site 0B2B4   ; OUTI
site 0B2B6   ; OUTI
site 0B2B8   ; OUTI
site 0B2BA   ; OUTI
site 0B2BC   ; OUTI
site 0B2BE   ; OUTI
site 0B2C0   ; OUTI
site 0B2C2   ; OUTI
site 0B2C4   ; OUTI
site 0B2C6   ; OUTI
site 0B2C8   ; OUTI
site 0B2CA   ; OUTI
site 0B2CC   ; OUTI
site 0B2CE   ; OUTI
site 0B2D0   ; OUTI
site 0B2D2   ; OUTI
site 0B2D4   ; OUTI
site 0B2D6   ; OUTI
site 0B2D8   ; OUTI
site 0B2DA   ; OUTI
site 0B2DC   ; OUTI
site 0B2DE   ; OUTI
site 0B2E0   ; OUTI
site 0B2E2   ; OUTI
site 0B2E4   ; OUTI
site 0B2E6   ; OUTI
site 0B2E8   ; OUTI
site 0B2EA   ; OUTI
site 0B2EC   ; OUTI
site 0B2EE   ; OUTI
site 0B2F0   ; OUTI
site 0B2F2   ; OUTI
site 0B2F4   ; OUTI
site 0B2F6   ; OUTI
site 0B2F8   ; OUTI
site 0B2FA   ; OUTI
site 0B2FC   ; OUTI
site 0B2FE   ; OUTI
site 0B300   ; OUTI
site 0B302   ; OUTI
site 0B304   ; OUTI
site 0B306   ; OUTI
site 0B308   ; OUTI
site 0B30A   ; OUTI
site 0B30C   ; OUTI
site 0B30E   ; OUTI
site 0B310   ; OUTI
site 0B312   ; OUTI
site 0B314   ; OUTI
site 0B316   ; OUTI
site 0B318   ; OUTI
site 0B31A   ; OUTI
site 0B31C   ; OUTI
site 0B31E   ; OUTI
site 0B320   ; OUTI
site 0B322   ; OUTI
site 0B324   ; OUTI
site 0B326   ; OUTI
site 0B328   ; OUTI
site 0B32A   ; OUTI
site 0B32C   ; OUTI
site 0B32E   ; OUTI
site 0B330   ; OUTI
site 0B332   ; OUTI
site 0B334   ; OUTI
site 0B336   ; OUTI
site 0B338   ; OUTI
site 0B33A   ; OUTI
site 0B33C   ; OUTI
site 0B33E   ; OUTI
site 0B340   ; OUTI
site 0B342   ; OUTI
site 0B344   ; OUTI
site 0B346   ; OUTI
site 0B348   ; OUTI
site 0B34A   ; OUTI
site 0B34C   ; OUTI
site 0B34E   ; OUTI
site 0B350   ; OUTI
site 0B352   ; OUTI
site 0B354   ; OUTI
site 0B356   ; OUTI
site 0B358   ; OUTI
site 0B35A   ; OUTI
site 0B35C   ; OUTI
site 0B35E   ; OUTI
site 0B360   ; OUTI
site 0B362   ; OUTI
site 0B364   ; OUTI
site 0B366   ; OUTI
site 0B368   ; OUTI
site 0B36A   ; OUTI
site 0B36C   ; OUTI
site 0B36E   ; OUTI
site 0B370   ; OUTI
site 0B372   ; OUTI
site 0B374   ; OUTI
site 0B376   ; OUTI
site 0B378   ; OUTI
site 0B37A   ; OUTI
site 0B37C   ; OUTI
site 0B37E   ; OUTI
site 0B380   ; OUTI
site 0B382   ; OUTI
site 0B384   ; OUTI
site 0B386   ; OUTI
site 0B388   ; OUTI
site 4BD80   ; OUT ($BE),A
site 54099   ; OUT ($BF),A
site 5409F   ; OUT ($BF),A
site 54192   ; OUT ($BF),A
site 54196   ; OUT ($BF),A
site 5419B   ; OUTI
site 5419D   ; OUTI
site 5419F   ; OUTI
site 541A1   ; OUTI
site 541A3   ; OUTI
site 541A5   ; OUTI
site 541A7   ; OUTI
site 541A9   ; OUTI
site 541AB   ; OUTI
site 541AD   ; OUTI
site 541AF   ; OUTI
site 541B1   ; OUTI
site 541B3   ; OUTI
site 541B5   ; OUTI
site 541B7   ; OUTI
site 541B9   ; OUTI
site 541BB   ; OUTI
site 541BD   ; OUTI
site 541BF   ; OUTI
site 541C1   ; OUTI
site 541C3   ; OUTI
site 541C5   ; OUTI
site 541C7   ; OUTI
site 541C9   ; OUTI
site 541CB   ; OUTI
site 541CD   ; OUTI
site 541CF   ; OUTI
site 541D1   ; OUTI
site 541D3   ; OUTI
site 541D5   ; OUTI
site 541D7   ; OUTI
site 541D9   ; OUTI
site 541DB   ; OUTI
site 541DD   ; OUTI
site 541DF   ; OUTI
site 541E1   ; OUTI
site 541E3   ; OUTI
site 541E5   ; OUTI
site 541E7   ; OUTI
site 541E9   ; OUTI
site 541EB   ; OUTI
site 541ED   ; OUTI
site 541EF   ; OUTI
site 541F1   ; OUTI
site 541F3   ; OUTI
site 541F5   ; OUTI
site 541F7   ; OUTI
site 541F9   ; OUTI
site 541FB   ; OUTI
site 541FD   ; OUTI
site 541FF   ; OUTI
site 54201   ; OUTI
site 54203   ; OUTI
site 54205   ; OUTI
site 54207   ; OUTI
site 54209   ; OUTI
site 5420B   ; OUTI
site 5420D   ; OUTI
site 5420F   ; OUTI
site 54211   ; OUTI
site 54213   ; OUTI
site 54215   ; OUTI
site 54217   ; OUTI
site 54219   ; OUTI
site 5421D   ; OUT ($BF),A
site 54221   ; OUT ($BF),A
site 54226   ; OUTI
site 54228   ; OUTI
site 5422A   ; OUTI
site 5422C   ; OUTI
site 5422E   ; OUTI
site 54230   ; OUTI
site 54232   ; OUTI
site 54234   ; OUTI
site 54236   ; OUTI
site 54238   ; OUTI
site 5423A   ; OUTI
site 5423C   ; OUTI
site 5423E   ; OUTI
site 54240   ; OUTI
site 54242   ; OUTI
site 54244   ; OUTI
site 54246   ; OUTI
site 54248   ; OUTI
site 5424A   ; OUTI
site 5424C   ; OUTI
site 5424E   ; OUTI
site 54250   ; OUTI
site 54252   ; OUTI
site 54254   ; OUTI
site 54256   ; OUTI
site 54258   ; OUTI
site 5425A   ; OUTI
site 5425C   ; OUTI
site 5425E   ; OUTI
site 54260   ; OUTI
site 54262   ; OUTI
site 54264   ; OUTI
site 54266   ; OUTI
site 54268   ; OUTI
site 5426A   ; OUTI
site 5426C   ; OUTI
site 5426E   ; OUTI
site 54270   ; OUTI
site 54272   ; OUTI
site 54274   ; OUTI
site 54276   ; OUTI
site 54278   ; OUTI
site 5427A   ; OUTI
site 5427C   ; OUTI
site 5427E   ; OUTI
site 54280   ; OUTI
site 54282   ; OUTI
site 54284   ; OUTI
site 54286   ; OUTI
site 54288   ; OUTI
site 5428A   ; OUTI
site 5428C   ; OUTI
site 5428E   ; OUTI
site 54290   ; OUTI
site 54292   ; OUTI
site 54294   ; OUTI
site 54296   ; OUTI
site 54298   ; OUTI
site 5429A   ; OUTI
site 5429C   ; OUTI
site 5429E   ; OUTI
site 542A0   ; OUTI
site 542A2   ; OUTI
site 542A4   ; OUTI
site 542A6   ; OUTI
site 542A8   ; OUTI
site 542AA   ; OUTI
site 542AC   ; OUTI
site 542AE   ; OUTI
site 542B0   ; OUTI
site 542B2   ; OUTI
site 542B4   ; OUTI
site 542B6   ; OUTI
site 542B8   ; OUTI
site 542BA   ; OUTI
site 542BC   ; OUTI
site 542BE   ; OUTI
site 542C0   ; OUTI
site 542C2   ; OUTI
site 542C4   ; OUTI
site 542C6   ; OUTI
site 542C8   ; OUTI
site 542CA   ; OUTI
site 542CC   ; OUTI
site 542CE   ; OUTI
site 542D0   ; OUTI
site 542D2   ; OUTI
site 542D4   ; OUTI
site 542D6   ; OUTI
site 542D8   ; OUTI
site 542DA   ; OUTI
site 542DC   ; OUTI
site 542DE   ; OUTI
site 542E0   ; OUTI
site 542E2   ; OUTI
site 542E4   ; OUTI
site 542E6   ; OUTI
site 542E8   ; OUTI
site 542EA   ; OUTI
site 542EC   ; OUTI
site 542EE   ; OUTI
site 542F0   ; OUTI
site 542F2   ; OUTI
site 542F4   ; OUTI
site 542F6   ; OUTI
site 542F8   ; OUTI
site 542FA   ; OUTI
site 542FC   ; OUTI
site 542FE   ; OUTI
site 54300   ; OUTI
site 54302   ; OUTI
site 54304   ; OUTI
site 54306   ; OUTI
site 54308   ; OUTI
site 5430A   ; OUTI
site 5430C   ; OUTI
site 5430E   ; OUTI
site 54310   ; OUTI
site 54312   ; OUTI
site 54314   ; OUTI
site 54316   ; OUTI
site 54318   ; OUTI
site 5431A   ; OUTI
site 5431C   ; OUTI
site 5431E   ; OUTI
site 54320   ; OUTI
site 54322   ; OUTI
site 54324   ; OUTI
site 54346   ; OUT ($BF),A
site 5434A   ; OUT ($BF),A
otir 54356   ; OUTI
site 54369   ; OUT ($BF),A
site 5436D   ; OUT ($BF),A
otir 54379   ; OUTI
site 54381   ; OUTI
site 54383   ; OUTI
site 54385   ; OUTI
site 54387   ; OUTI
site 54389   ; OUTI
site 5438B   ; OUTI
site 5438D   ; OUTI
site 5438F   ; OUTI
site 54391   ; OUTI
site 54393   ; OUTI
site 54395   ; OUTI
site 54397   ; OUTI
site 54399   ; OUTI
site 5439B   ; OUTI
site 5439D   ; OUTI
site 5439F   ; OUTI
site 543A1   ; OUTI
site 543A3   ; OUTI
site 543A5   ; OUTI
site 543A7   ; OUTI
site 543A9   ; OUTI
site 543AB   ; OUTI
site 543AD   ; OUTI
site 543AF   ; OUTI
site 543B1   ; OUTI
site 543B3   ; OUTI
site 543B5   ; OUTI
site 543B7   ; OUTI
site 543B9   ; OUTI
site 543BB   ; OUTI
site 543BD   ; OUTI
site 543BF   ; OUTI
site 543C1   ; OUTI
site 543C3   ; OUTI
site 543C5   ; OUTI
site 543C7   ; OUTI
site 543C9   ; OUTI
site 543CB   ; OUTI
site 543CD   ; OUTI
site 543CF   ; OUTI
site 543D1   ; OUTI
site 543D3   ; OUTI
site 543D5   ; OUTI
site 543D7   ; OUTI
site 543D9   ; OUTI
site 543DB   ; OUTI
site 543DD   ; OUTI
site 543DF   ; OUTI
site 543E1   ; OUTI
site 543E3   ; OUTI
site 543E5   ; OUTI
site 543E7   ; OUTI
site 543E9   ; OUTI
site 543EB   ; OUTI
site 543ED   ; OUTI
site 543EF   ; OUTI
site 543F1   ; OUTI
site 543F3   ; OUTI
site 543F5   ; OUTI
site 543F7   ; OUTI
site 543F9   ; OUTI
site 543FB   ; OUTI
site 543FD   ; OUTI
site 543FF   ; OUTI
site 54401   ; OUTI
site 54403   ; OUTI
site 54405   ; OUTI
site 54407   ; OUTI
site 54409   ; OUTI
site 5440B   ; OUTI
site 5440D   ; OUTI
site 5440F   ; OUTI
site 54411   ; OUTI
site 54413   ; OUTI
site 54415   ; OUTI
site 54417   ; OUTI
site 54419   ; OUTI
site 5441B   ; OUTI
site 5441D   ; OUTI
site 5441F   ; OUTI
site 54421   ; OUTI
site 54423   ; OUTI
site 54425   ; OUTI
site 54427   ; OUTI
site 54429   ; OUTI
site 5442B   ; OUTI
site 5442D   ; OUTI
site 5442F   ; OUTI
site 54431   ; OUTI
site 54433   ; OUTI
site 54435   ; OUTI
site 54437   ; OUTI
site 54439   ; OUTI
site 5443B   ; OUTI
site 5443D   ; OUTI
site 5443F   ; OUTI
site 54441   ; OUTI
site 54443   ; OUTI
site 54445   ; OUTI
site 54447   ; OUTI
site 54449   ; OUTI
site 5444B   ; OUTI
site 5444D   ; OUTI
site 5444F   ; OUTI
site 54451   ; OUTI
site 54453   ; OUTI
site 54455   ; OUTI
site 54457   ; OUTI
site 54459   ; OUTI
site 5445B   ; OUTI
site 5445D   ; OUTI
site 5445F   ; OUTI
site 54461   ; OUTI
site 54463   ; OUTI
site 54465   ; OUTI
site 54467   ; OUTI
site 54469   ; OUTI
site 5446B   ; OUTI
site 5446D   ; OUTI
site 5446F   ; OUTI
site 54471   ; OUTI
site 54473   ; OUTI
site 54475   ; OUTI
site 54477   ; OUTI
site 54479   ; OUTI
site 5447B   ; OUTI
site 5447D   ; OUTI
site 5447F   ; OUTI
site 54481   ; OUTI
site 54483   ; OUTI
site 54485   ; OUTI
site 54487   ; OUTI
site 54489   ; OUTI
site 5448B   ; OUTI
site 5448D   ; OUTI
site 5448F   ; OUTI
site 54491   ; OUTI
site 54493   ; OUTI
site 54495   ; OUTI
site 54497   ; OUTI
site 54499   ; OUTI
site 5449B   ; OUTI
site 5449D   ; OUTI
site 5449F   ; OUTI
site 544A1   ; OUTI
site 544A3   ; OUTI
site 544A5   ; OUTI
site 544A7   ; OUTI
site 544A9   ; OUTI
site 544AB   ; OUTI
site 544AD   ; OUTI
site 544AF   ; OUTI
site 544B1   ; OUTI
site 544B3   ; OUTI
site 544B5   ; OUTI
site 544B7   ; OUTI
site 544B9   ; OUTI
site 544BB   ; OUTI
site 544BD   ; OUTI
site 544BF   ; OUTI
site 544C1   ; OUTI
site 544C3   ; OUTI
site 544C5   ; OUTI
site 544C7   ; OUTI
site 544C9   ; OUTI
site 544CB   ; OUTI
site 544CD   ; OUTI
site 544CF   ; OUTI
site 544D1   ; OUTI
site 544D3   ; OUTI
site 544D5   ; OUTI
site 544D7   ; OUTI
site 544D9   ; OUTI
site 544DB   ; OUTI
site 544DD   ; OUTI
site 544DF   ; OUTI
site 544E1   ; OUTI
site 544E3   ; OUTI
site 544E5   ; OUTI
site 544E7   ; OUTI
site 544E9   ; OUTI
site 544EB   ; OUTI
site 544ED   ; OUTI
site 544EF   ; OUTI
site 544F1   ; OUTI
site 544F3   ; OUTI
site 544F5   ; OUTI
site 544F7   ; OUTI
site 544F9   ; OUTI
site 544FB   ; OUTI
site 544FD   ; OUTI
site 544FF   ; OUTI
site 54501   ; OUTI
site 54503   ; OUTI
site 54505   ; OUTI
site 54507   ; OUTI
site 54509   ; OUTI
site 5450B   ; OUTI
site 5450D   ; OUTI
site 5450F   ; OUTI
site 54511   ; OUTI
site 54513   ; OUTI
site 54515   ; OUTI
site 54517   ; OUTI
site 54519   ; OUTI
site 5451B   ; OUTI
site 5451D   ; OUTI
site 5451F   ; OUTI
site 54521   ; OUTI
site 54523   ; OUTI
site 54525   ; OUTI
site 54527   ; OUTI
site 54529   ; OUTI
site 5452B   ; OUTI
site 5452D   ; OUTI
site 5452F   ; OUTI
site 54531   ; OUTI
site 54533   ; OUTI
site 54535   ; OUTI
site 54537   ; OUTI
site 54539   ; OUTI
site 5453B   ; OUTI
site 5453D   ; OUTI
site 5453F   ; OUTI
site 54541   ; OUTI
site 54543   ; OUTI
site 54545   ; OUTI
site 54547   ; OUTI
site 54549   ; OUTI
site 5454B   ; OUTI
site 5454D   ; OUTI
site 5454F   ; OUTI
site 54551   ; OUTI
site 54553   ; OUTI
site 54555   ; OUTI
site 54557   ; OUTI
site 54559   ; OUTI
site 5455B   ; OUTI
site 5455D   ; OUTI
site 5455F   ; OUTI
site 54561   ; OUTI
site 54563   ; OUTI
site 54565   ; OUTI
site 54567   ; OUTI
site 54569   ; OUTI
site 5456B   ; OUTI
site 5456D   ; OUTI
site 5456F   ; OUTI
site 54571   ; OUTI
site 54573   ; OUTI
site 54575   ; OUTI
site 54577   ; OUTI
site 54579   ; OUTI
site 5457B   ; OUTI
site 5457D   ; OUTI
site 5457F   ; OUTI
site 54581   ; OUTI
site 54583   ; OUTI
site 54585   ; OUTI
site 54587   ; OUTI
site 54589   ; OUTI
site 5458B   ; OUTI
site 5458D   ; OUTI
site 5458F   ; OUTI
site 54591   ; OUTI
site 54593   ; OUTI
site 54595   ; OUTI
site 54597   ; OUTI
site 54599   ; OUTI
site 5459B   ; OUTI
site 5459D   ; OUTI
site 5459F   ; OUTI
site 545A1   ; OUTI
site 545A3   ; OUTI
site 545A5   ; OUTI
site 545A7   ; OUTI
site 545A9   ; OUTI
site 545AB   ; OUTI
site 545AD   ; OUTI
site 545AF   ; OUTI
site 545B1   ; OUTI
site 545B3   ; OUTI
site 545B5   ; OUTI
site 545B7   ; OUTI
site 545B9   ; OUTI
site 545BB   ; OUTI
site 545BD   ; OUTI
site 545BF   ; OUTI
site 545C1   ; OUTI
site 545C3   ; OUTI
site 545C5   ; OUTI
site 545C7   ; OUTI
site 545C9   ; OUTI
site 545CB   ; OUTI
site 545CD   ; OUTI
site 545CF   ; OUTI
site 545D1   ; OUTI
site 545D3   ; OUTI
site 545D5   ; OUTI
site 545D7   ; OUTI
site 545D9   ; OUTI
site 545DB   ; OUTI
site 545DD   ; OUTI
site 545DF   ; OUTI
site 545E1   ; OUTI
site 545E3   ; OUTI
site 545E5   ; OUTI
site 545E7   ; OUTI
site 545E9   ; OUTI
site 545EB   ; OUTI
site 545ED   ; OUTI
site 545EF   ; OUTI
site 545F1   ; OUTI
site 545F3   ; OUTI
site 545F5   ; OUTI
site 545F7   ; OUTI
site 545F9   ; OUTI
site 545FB   ; OUTI
site 545FD   ; OUTI
site 545FF   ; OUTI
site 54601   ; OUTI
site 54603   ; OUTI
site 54605   ; OUTI
site 54607   ; OUTI
site 54609   ; OUTI
site 5460B   ; OUTI
site 5460D   ; OUTI
site 5460F   ; OUTI
site 54611   ; OUTI
site 54613   ; OUTI
site 54615   ; OUTI
site 54617   ; OUTI
site 54619   ; OUTI
site 5461B   ; OUTI
site 5461D   ; OUTI
site 5461F   ; OUTI
site 54621   ; OUTI
site 54623   ; OUTI
site 54625   ; OUTI
site 54627   ; OUTI
site 54629   ; OUTI
site 5462B   ; OUTI
site 5462D   ; OUTI
site 5462F   ; OUTI
site 54631   ; OUTI
site 54633   ; OUTI
site 54635   ; OUTI
site 54637   ; OUTI
site 54639   ; OUTI
site 5463B   ; OUTI
site 5463D   ; OUTI
site 5463F   ; OUTI
site 54641   ; OUTI
site 54643   ; OUTI
site 54645   ; OUTI
site 54647   ; OUTI
site 54649   ; OUTI
site 5464B   ; OUTI
site 5464D   ; OUTI
site 5464F   ; OUTI
site 54651   ; OUTI
site 54653   ; OUTI
site 54655   ; OUTI
site 54657   ; OUTI
site 54659   ; OUTI
site 5465B   ; OUTI
site 5465D   ; OUTI
site 5465F   ; OUTI
site 54661   ; OUTI
site 54663   ; OUTI
site 54665   ; OUTI
site 54667   ; OUTI
site 54669   ; OUTI
site 5466B   ; OUTI
site 5466D   ; OUTI
site 5466F   ; OUTI
site 54671   ; OUTI
site 54673   ; OUTI
site 54675   ; OUTI
site 54677   ; OUTI
site 54679   ; OUTI
site 5467B   ; OUTI
site 5467D   ; OUTI
site 5467F   ; OUTI
site 54681   ; OUTI
site 54683   ; OUTI
site 54685   ; OUTI
site 54687   ; OUTI
site 54689   ; OUTI
site 5468B   ; OUTI
site 5468D   ; OUTI
site 5468F   ; OUTI
site 54691   ; OUTI
site 54693   ; OUTI
site 54695   ; OUTI
site 54697   ; OUTI
site 54699   ; OUTI
site 5469B   ; OUTI
site 5469D   ; OUTI
site 5469F   ; OUTI
site 546A1   ; OUTI
site 546A3   ; OUTI
site 546A5   ; OUTI
site 546A7   ; OUTI
site 546A9   ; OUTI
site 546AB   ; OUTI
site 546AD   ; OUTI
site 546AF   ; OUTI
site 546B1   ; OUTI
site 546B3   ; OUTI
site 546B5   ; OUTI
site 546B7   ; OUTI
site 546B9   ; OUTI
site 546BB   ; OUTI
site 546BD   ; OUTI
site 546BF   ; OUTI
site 546C1   ; OUTI
site 546C3   ; OUTI
site 546C5   ; OUTI
site 546C7   ; OUTI
site 546C9   ; OUTI
site 546CB   ; OUTI
site 546CD   ; OUTI
site 546CF   ; OUTI
site 546D1   ; OUTI
site 546D3   ; OUTI
site 546D5   ; OUTI
site 546D7   ; OUTI
site 546D9   ; OUTI
site 546DB   ; OUTI
site 546DD   ; OUTI
site 546DF   ; OUTI
site 546E1   ; OUTI
site 546E3   ; OUTI
site 546E5   ; OUTI
site 546E7   ; OUTI
site 546E9   ; OUTI
site 546EB   ; OUTI
site 546ED   ; OUTI
site 546EF   ; OUTI
site 546F1   ; OUTI
site 546F3   ; OUTI
site 546F5   ; OUTI
site 546F7   ; OUTI
site 546F9   ; OUTI
site 546FB   ; OUTI
site 546FD   ; OUTI
site 546FF   ; OUTI
site 54701   ; OUTI
site 54703   ; OUTI
site 54705   ; OUTI
site 54707   ; OUTI
site 54709   ; OUTI
site 5470B   ; OUTI
site 5470D   ; OUTI
site 5470F   ; OUTI
site 54711   ; OUTI
site 54713   ; OUTI
site 54715   ; OUTI
site 54717   ; OUTI
site 54719   ; OUTI
site 5471B   ; OUTI
site 5471D   ; OUTI
site 5471F   ; OUTI
site 54721   ; OUTI
site 54723   ; OUTI
site 54725   ; OUTI
site 54727   ; OUTI
site 54729   ; OUTI
site 5472B   ; OUTI
site 5472D   ; OUTI
site 5472F   ; OUTI
site 54731   ; OUTI
site 54733   ; OUTI
site 54735   ; OUTI
site 54737   ; OUTI
site 54739   ; OUTI
site 5473B   ; OUTI
site 5473D   ; OUTI
site 5473F   ; OUTI
site 54741   ; OUTI
site 54743   ; OUTI
site 54745   ; OUTI
site 54747   ; OUTI
site 54749   ; OUTI
site 5474B   ; OUTI
site 5474D   ; OUTI
site 5474F   ; OUTI
site 54751   ; OUTI
site 54753   ; OUTI
site 54755   ; OUTI
site 54757   ; OUTI
site 54759   ; OUTI
site 5475B   ; OUTI
site 5475D   ; OUTI
site 5475F   ; OUTI
site 54761   ; OUTI
site 54763   ; OUTI
site 54765   ; OUTI
site 54767   ; OUTI
site 54769   ; OUTI
site 5476B   ; OUTI
site 5476D   ; OUTI
site 5476F   ; OUTI
site 54771   ; OUTI
site 54773   ; OUTI
site 54775   ; OUTI
site 54777   ; OUTI
site 54779   ; OUTI
site 5477B   ; OUTI
site 5477D   ; OUTI
site 5477F   ; OUTI
site 54781   ; OUTI
site 54783   ; OUTI
site 54785   ; OUTI
site 54787   ; OUTI
site 54789   ; OUTI
site 5478B   ; OUTI
site 5478D   ; OUTI
site 5478F   ; OUTI
site 54791   ; OUTI
site 54793   ; OUTI
site 54795   ; OUTI
site 54797   ; OUTI
site 54799   ; OUTI
site 5479B   ; OUTI
site 5479D   ; OUTI
site 5479F   ; OUTI
site 547A1   ; OUTI
site 547A3   ; OUTI
site 547A5   ; OUTI
site 547A7   ; OUTI
site 547A9   ; OUTI
site 547AB   ; OUTI
site 547AD   ; OUTI
site 547AF   ; OUTI
site 547B1   ; OUTI
site 547B3   ; OUTI
site 547B5   ; OUTI
site 547B7   ; OUTI
site 547B9   ; OUTI
site 547BB   ; OUTI
site 547BD   ; OUTI
site 547BF   ; OUTI
site 547C1   ; OUTI
site 547C3   ; OUTI
site 547C5   ; OUTI
site 547C7   ; OUTI
site 547C9   ; OUTI
site 547CB   ; OUTI
site 547CD   ; OUTI
site 547CF   ; OUTI
site 547D1   ; OUTI
site 547D3   ; OUTI
site 547D5   ; OUTI
site 547D7   ; OUTI
site 547D9   ; OUTI
site 547DB   ; OUTI
site 547DD   ; OUTI
site 547DF   ; OUTI
site 547E1   ; OUTI
site 547E3   ; OUTI
site 547E5   ; OUTI
site 547E7   ; OUTI
site 547E9   ; OUTI
site 547EB   ; OUTI
site 547ED   ; OUTI
site 547EF   ; OUTI
site 547F1   ; OUTI
site 547F3   ; OUTI
site 547F5   ; OUTI
site 547F7   ; OUTI
site 547F9   ; OUTI
site 547FB   ; OUTI
site 547FD   ; OUTI
site 547FF   ; OUTI
site 54801   ; OUTI
site 54803   ; OUTI
site 54805   ; OUTI
site 54807   ; OUTI
site 54809   ; OUTI
site 5480B   ; OUTI
site 5480D   ; OUTI
site 5480F   ; OUTI
site 54811   ; OUTI
site 54813   ; OUTI
site 54815   ; OUTI
site 54817   ; OUTI
site 54819   ; OUTI
site 5481B   ; OUTI
site 5481D   ; OUTI
site 5481F   ; OUTI
site 54821   ; OUTI
site 54823   ; OUTI
site 54825   ; OUTI
site 54827   ; OUTI
site 54829   ; OUTI
site 5482B   ; OUTI
site 5482D   ; OUTI
site 5482F   ; OUTI
site 54831   ; OUTI
site 54833   ; OUTI
site 54835   ; OUTI
site 54837   ; OUTI
site 54839   ; OUTI
site 5483B   ; OUTI
site 5483D   ; OUTI
site 5483F   ; OUTI
site 54841   ; OUTI
site 54843   ; OUTI
site 54845   ; OUTI
site 54847   ; OUTI
site 54849   ; OUTI
site 5484B   ; OUTI
site 5484D   ; OUTI
site 5484F   ; OUTI
site 54851   ; OUTI
site 54853   ; OUTI
site 54855   ; OUTI
site 54857   ; OUTI
site 54859   ; OUTI
site 5485B   ; OUTI
site 5485D   ; OUTI
site 5485F   ; OUTI
site 54861   ; OUTI
site 54863   ; OUTI
site 54865   ; OUTI
site 54867   ; OUTI
site 54869   ; OUTI
site 5486B   ; OUTI
site 5486D   ; OUTI
site 5486F   ; OUTI
site 54871   ; OUTI
site 54873   ; OUTI
site 54875   ; OUTI
site 54877   ; OUTI
site 54879   ; OUTI
site 5487B   ; OUTI
site 5487D   ; OUTI
site 5487F   ; OUTI
site 54881   ; OUTI
site 54883   ; OUTI
site 54885   ; OUTI
site 54887   ; OUTI
site 54889   ; OUTI
site 5488B   ; OUTI
site 5488D   ; OUTI
site 5488F   ; OUTI
site 54891   ; OUTI
site 54893   ; OUTI
site 54895   ; OUTI
site 54897   ; OUTI
site 54899   ; OUTI
site 5489B   ; OUTI
site 5489D   ; OUTI
site 5489F   ; OUTI
site 548A1   ; OUTI
site 548A3   ; OUTI
site 548A5   ; OUTI
site 548A7   ; OUTI
site 548A9   ; OUTI
site 548AB   ; OUTI
site 548AD   ; OUTI
site 548AF   ; OUTI
site 548B1   ; OUTI
site 548B3   ; OUTI
site 548B5   ; OUTI
site 548B7   ; OUTI
site 548B9   ; OUTI
site 548BB   ; OUTI
site 548BD   ; OUTI
site 548BF   ; OUTI
site 549B8   ; OUT ($BF),A
site 549BB   ; OUT ($BF),A
site 549C0   ; OUT ($BE),A
site 54BC1   ; OUT ($BF),A
site 54BC4   ; OUT ($BF),A
site 54BC8   ; IN A,($BE)
site 55765   ; OUT ($BF),A
site 5576B   ; OUT ($BF),A
site 55778   ; OUT ($BE),A
site 557C5   ; OUT ($BF),A
site 557CB   ; OUT ($BF),A
site 557D5   ; OUT ($BE),A
site 5583A   ; OUT ($BF),A
site 55840   ; OUT ($BF),A
site 5584D   ; OUT ($BE),A
mapldk 00083   # LD HL,$FFFE; LD (HL),$01
maphl 00089   # LD (HL),$00, HL = $FFFD
maphl 0008C   # LD (HL),$00, HL = $FFFC
mapst 00099   ; LD ($FFFF),A
mapst 000C6   ; LD ($FFFF),A
mapst 000EF   ; LD ($FFFE),A
mapst 00112   ; LD ($FFFE),A
mapst 001CF   ; LD ($FFFF),A
mapst 001DA   ; LD ($FFFF),A
mapst 002ED   ; LD ($FFFF),A
mapst 00568   ; LD ($FFFF),A
mapst 0062D   ; LD ($FFFF),A
mapst 00634   ; LD ($FFFF),A
mapst 006F9   ; LD ($FFFF),A
mapst 00D32   ; LD ($FFFF),A
mapst 00EA2   ; LD ($FFFF),A
mapst 00EBB   ; LD ($FFFE),A
mapst 00ECA   ; LD ($FFFE),A
mapst 00EDA   ; LD ($FFFF),A
mapst 00F23   ; LD ($FFFE),A
mapst 00F28   ; LD ($FFFF),A
mapst 00F42   ; LD ($FFFE),A
mapst 00F60   ; LD ($FFFF),A
mapst 00FDD   ; LD ($FFFF),A
mapst 00FF8   ; LD ($FFFF),A
mapst 0105C   ; LD ($FFFF),A
mapst 01299   ; LD ($FFFF),A
mapld 017D2   # LD HL,$FFFF; LD (HL),$83
mapst 017EF   ; LD ($FFFF),A
mapst 01828   ; LD ($FFFF),A
mapst 024C6   ; LD ($FFFF),A
mapst 024D4   ; LD ($FFFF),A
mapst 02D8B   ; LD ($FFFF),A
mapst 02D9B   ; LD ($FFFF),A
mapst 02FDD   ; LD ($FFFF),A
mapst 030C3   ; LD ($FFFF),A
mapst 030E2   ; LD ($FFFF),A
mapst 030FE   ; LD ($FFFF),A
mapst 0310C   ; LD ($FFFF),A
mapst 03114   ; LD ($FFFF),A
mapst 0321C   ; LD ($FFFF),A
mapst 032ED   ; LD ($FFFF),A
mapst 032FC   ; LD ($FFFF),A
mapst 033BC   ; LD ($FFFF),A
mapst 033D3   ; LD ($FFFF),A
mapst 0344E   ; LD ($FFFF),A
mapst 03499   ; LD ($FFFF),A
mapst 034D7   ; LD ($FFFF),A
mapst 03509   ; LD ($FFFF),A
mapst 0352D   ; LD ($FFFF),A
mapst 0355B   ; LD ($FFFF),A
mapst 03B88   ; LD ($FFFF),A
mapst 03B96   ; LD ($FFFF),A
mapst 04436   ; LD ($FFFF),A
mapst 0445B   ; LD ($FFFF),A
mapst 044EC   ; LD ($FFFF),A
mapst 04508   ; LD ($FFFF),A
mapst 0469A   ; LD ($FFFF),A
mapst 04703   ; LD ($FFFF),A
mapst 04740   ; LD ($FFFF),A
mapst 047F7   ; LD ($FFFF),A
mapst 048BC   ; LD ($FFFF),A
mapst 07980   ; LD ($FFFF),A
mapst 07A3C   ; LD ($FFFF),A
mapst 48002   ; LD ($FFFF),A
mapst 48622   ; LD ($FFFF),A
mapst 488B1   ; LD ($FFFF),A
mapst 488D7   ; LD ($FFFF),A
mapst 48942   ; LD ($FFFF),A
mapst 48A20   ; LD ($FFFF),A
mapst 48A32   ; LD ($FFFF),A
mapst 49690   ; LD ($FFFF),A
mapst 540A4   ; LD ($FFFF),A
mapst 540B2   ; LD ($FFFF),A
mapst 54110   ; LD ($FFFF),A
mapst 54140   ; LD ($FFFF),A
mapst 54DD8   ; LD ($FFFF),A
mapst 54E19   ; LD ($FFFF),A
mapst 54E42   ; LD ($FFFF),A
mapst 5500A   ; LD ($FFFF),A
mapst 55485   ; LD ($FFFF),A
mapst 554B6   ; LD ($FFFF),A
mapst 5568C   ; LD ($FFFF),A
mapst 55716   ; LD ($FFFF),A
mapst 55B38   ; LD ($FFFF),A
mapst 55B4F   ; LD ($FFFF),A
mapst 55B77   ; LD ($FFFF),A
mapst 55B86   ; LD ($FFFF),A
mapst 55C09   ; LD ($FFFF),A
mapst 55CDE   ; LD ($FFFF),A
mapst 55D97   ; LD ($FFFF),A
mapst 5602C   ; LD ($FFFF),A
mapst 560FF   ; LD ($FFFF),A
# Mapper stores found by the byte scan in bytes no path reached:
mapst 02A95   # LD ($FFFF),A; after LD A,$8A; JP/CALL target from $459AA; 32 bytes of valid code before it
mapst 02AA9   # LD ($FFFF),A; after LD A,$84; 32 bytes of valid code before it
mapst 02DE1   # LD ($FFFF),A; after LD A,$85; 32 bytes of valid code before it
mapst 02DEF   # LD ($FFFF),A; after LD A,$84; 32 bytes of valid code before it
mapst 03E50   # LD ($FFFF),A; after LD A,$8C; 32 bytes of valid code before it
mapst 03E58   # LD ($FFFF),A; after LD A,$84; 32 bytes of valid code before it
mapst 03FA6   # LD ($FFFF),A; after LD A,$92; 32 bytes of valid code before it
mapst 03FBF   # LD ($FFFF),A; after LD A,$84; JP/CALL target from $72392; 32 bytes of valid code before it
mapst 04271   # LD ($FFFF),A; after LD A,$8A; 32 bytes of valid code before it
mapst 042B4   # LD ($FFFF),A; after LD A,$84; 32 bytes of valid code before it
mapst 042F2   # LD ($FFFF),A; after LD A,$8A; 32 bytes of valid code before it
mapst 0435A   # LD ($FFFF),A; after LD A,$84; JP/CALL target from $4820B; 32 bytes of valid code before it
mapst 480C7   # LD ($FFFF),A; after LD A,$94; 32 bytes of valid code before it
mapst 480D5   # LD ($FFFF),A; after LD A,$82; 32 bytes of valid code before it
mapst 480FF   # LD ($FFFF),A; after LD A,$8D; 32 bytes of valid code before it
mapst 48136   # LD ($FFFF),A; after LD A,$85; 32 bytes of valid code before it
mapst 4817C   # LD ($FFFF),A; after LD A,$8D; 32 bytes of valid code before it
mapst 48193   # LD ($FFFF),A; after LD A,$8D; 32 bytes of valid code before it
mapst 481AD   # LD ($FFFF),A; after LD A,$8D; 32 bytes of valid code before it
mapst 481D0   # LD ($FFFF),A; after LD A,$85; 32 bytes of valid code before it
mapst 48202   # LD ($FFFF),A; after LD A,$8D; JP/CALL target from $4BE3F; 32 bytes of valid code before it
mapst 48229   # LD ($FFFF),A; after LD A,$86; 32 bytes of valid code before it
mapst 48287   # LD ($FFFF),A; after LD A,$8D; 32 bytes of valid code before it
mapst 4828F   # LD ($FFFF),A; after LD A,$8D; 32 bytes of valid code before it
mapst 485D1   # LD ($FFFF),A; after LD A,$85; 32 bytes of valid code before it
mapst 485E2   # LD ($FFFF),A; after LD A,$85; 32 bytes of valid code before it
mapst 485F3   # LD ($FFFF),A; after LD A,$85; 32 bytes of valid code before it
mapst 48604   # LD ($FFFF),A; after LD A,$85; 32 bytes of valid code before it
mapst 486C5   # LD ($FFFF),A; after LD A,$88; 32 bytes of valid code before it
mapst 498EB   # LD ($FFFF),A; after LD A,($C066); 32 bytes of valid code before it
mapst 49926   # LD ($FFFF),A; after LD A,$82; 32 bytes of valid code before it
mapst 4A9CD   # LD ($FFFF),A; after LD A,$89; 32 bytes of valid code before it
mapst 4A9ED   # LD ($FFFF),A; after LD A,$84; 32 bytes of valid code before it
mapst 4ACEA   # LD ($FFFF),A; after LD A,$89; 32 bytes of valid code before it
mapst 4AD19   # LD ($FFFF),A; after LD A,$84; 32 bytes of valid code before it
mapst 4AD99   # LD ($FFFF),A; after LD A,$89; 32 bytes of valid code before it
mapst 4ADC5   # LD ($FFFF),A; after LD A,$84; 32 bytes of valid code before it
mapst 4AEA5   # LD ($FFFF),A; after LD A,$89; 32 bytes of valid code before it
mapst 4AED7   # LD ($FFFF),A; after LD A,$84; 32 bytes of valid code before it
mapst 4B8AF   # LD ($FFFF),A; after LD A,$82; 32 bytes of valid code before it
mapst 4B913   # LD ($FFFF),A; after LD A,$82; 32 bytes of valid code before it
mapst 4B920   # LD ($FFFF),A; after LD A,$91; 32 bytes of valid code before it
mapst 4B964   # LD ($FFFF),A; after LD A,$82; 32 bytes of valid code before it
mapst 4BA5F   # LD ($FFFF),A; after LD A,$91; 32 bytes of valid code before it
mapst 4BBFB   # LD ($FFFF),A; after LD A,$91; 32 bytes of valid code before it
mapld 4BC48   # LD HL,$FFFF; LD (HL),$91; after LD HL,$FFFF; 32 bytes of valid code before it
mapst 54904   # LD ($FFFF),A; after LD A,$0C; 32 bytes of valid code before it
mapst 5491D   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 54A1A   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 54B77   # LD ($FFFF),A; after LD A,$16; 32 bytes of valid code before it
mapst 54BF9   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 54FDE   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 558C4   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 5590D   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 55A44   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 55A98   # LD ($FFFF),A; after LD A,$13; 32 bytes of valid code before it
mapst 55E9E   # LD ($FFFF),A; after LD A,$16; 32 bytes of valid code before it
mapst 56209   # LD ($FFFF),A; after LD A,$16; 32 bytes of valid code before it
mapst 56306   # LD ($FFFF),A; after LD A,$84; 32 bytes of valid code before it

# SpellCaster (USA, Europe, Brazil).cht, "Invincibility": the Game Genie code turns the store
# of the new strength into $C025 after a hit ($24B8) into a RET, so a hit takes no strength
poke "Invincibility"
gg C94-B8D-5DD
endpoke

# SpellCaster (USA, Europe, Brazil).cht, "Infinite Strength (Health)": RAM $C025 is the
# strength in BCD; the code holds it at 99
poke "Infinite strength"
ar 00C0-2599
endpoke

# SpellCaster (USA, Europe, Brazil).cht, "Infinite MP": the Game Genie code turns the store
# of the new energy into $C027 after a cast ($2D7C) into a load, so a cast costs nothing
poke "Infinite MP"
gg 5BD-7CD-A27
endpoke
