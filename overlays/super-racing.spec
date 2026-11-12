# Super Racing (Japan) (En), CRC32 7E0EF8CB, 256K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output.
# Decisions:
# - RST $28 is free ($0026-$002F hold $FF), so $28 is the io vector.
# - $0097 writes $82 to $FFFF: bank 2 of the 16 banks, written as the mapper code for bank 2.
# - The VDP read routines at $020C, $0253, $0266 and the expander at $02D1 are the game's
#   VDP library; no scanned path reaches them, and their I/O sites are patched.
name Super Racing
cart 7E0EF8CB
hz 60		; No-Intro region Japan
vector 28 io
tilecache	; the car's tile upload converts tiles inside its write; without the cache the once-a-frame work runs up to 66 lines late and the top lines keep the old scroll
asm 00001 2   ; IM 1 -> IM 2
    im 2
endasm
mapldk 0008B   # LD HL,$FFFC; LD (HL),$80
maphl 00091   # LD (HL),$00, HL = $FFFD
maphl 00094   # LD (HL),$01, HL = $FFFE
asm 00097 2   ; LD (HL),$82, HL = $FFFF: bank 2
    rst $28
    db $32
endasm
mapst 00484   ; LD ($FFFF),A
mapst 00BAB   ; LD ($FFFF),A
mapst 00C98   ; LD ($FFFF),A
mapst 01426   ; LD ($FFFF),A
mapst 01441   ; LD ($FFFF),A
mapst 01449   ; LD ($FFFF),A
mapst 0173F   ; LD ($FFFF),A
mapst 01777   ; LD ($FFFF),A
mapst 017E1   ; LD ($FFFF),A
mapst 018D2   ; LD ($FFFF),A
mapst 018ED   ; LD ($FFFF),A
mapst 018FD   ; LD ($FFFF),A
mapst 01ACD   ; LD ($FFFF),A
mapst 01AE8   ; LD ($FFFF),A
mapst 01AF8   ; LD ($FFFF),A
mapst 01B45   ; LD ($FFFF),A
mapst 01C79   ; LD ($FFFF),A
mapst 01DE3   ; LD ($FFFF),A
mapst 02623   ; LD ($FFFF),A
mapst 02C24   ; LD ($FFFF),A
mapst 03093   ; LD ($FFFF),A
mapst 032BB   ; LD ($FFFF),A
mapst 0346E   ; LD ($FFFF),A
mapst 035F9   ; LD ($FFFF),A
mapst 0388A   ; LD ($FFFF),A
mapst 03A96   ; LD ($FFFF),A
mapst 03B92   ; LD ($FFFF),A
mapst 04E84   ; LD ($FFFF),A
mapst 053ED   ; LD ($FFFF),A
mapst 0544E   ; LD ($FFFF),A
mapst 05ABD   ; LD ($FFFF),A
mapst 05ADA   ; LD ($FFFF),A
mapst 05AF7   ; LD ($FFFF),A
mapst 05B08   ; LD ($FFFF),A
site 00009   ; OUT ($BF),A
site 0000C   ; OUT ($BF),A
site 00195   ; OTIR
site 00204   ; OUT ($BE),A
site 0021A   ; OUT ($BE),A
site 00227   ; OUTI
site 00246   ; OUTI
site 0024C   ; OUT (C),A
site 0028E   ; OUT ($BE),A
site 00293   ; OUT ($BE),A
site 002A3   ; OUTI
site 002AA   ; OUT (C),A
site 002C0   ; OUTI
site 0030E   ; OUT ($BE),A
site 00351   ; OUT ($BE),A
site 00490   ; OUT (C),E
site 00492   ; OUT (C),D
site 004E2   ; OUTI
site 004E4   ; OUTI
site 004E6   ; OUTI
site 004E8   ; OUTI
site 004EA   ; OUTI
site 004EC   ; OUTI
site 004EE   ; OUTI
site 004F0   ; OUTI
site 004F2   ; OUTI
site 004F4   ; OUTI
site 004F6   ; OUTI
site 004F8   ; OUTI
site 004FA   ; OUTI
site 004FC   ; OUTI
site 004FE   ; OUTI
site 00500   ; OUTI
site 00502   ; OUTI
site 00504   ; OUTI
site 00506   ; OUTI
site 00508   ; OUTI
site 0050A   ; OUTI
site 0050C   ; OUTI
site 0050E   ; OUTI
site 00510   ; OUTI
site 00512   ; OUTI
site 00514   ; OUTI
site 00516   ; OUTI
site 00518   ; OUTI
site 0051A   ; OUTI
site 0051C   ; OUTI
site 0051E   ; OUTI
site 00520   ; OUTI
site 00522   ; OUTI
site 00524   ; OUTI
site 00526   ; OUTI
site 00528   ; OUTI
site 0052A   ; OUTI
site 0052C   ; OUTI
site 0052E   ; OUTI
site 00530   ; OUTI
site 00532   ; OUTI
site 00534   ; OUTI
site 00536   ; OUTI
site 00538   ; OUTI
site 0053A   ; OUTI
site 0053C   ; OUTI
site 0053E   ; OUTI
site 00540   ; OUTI
site 00542   ; OUTI
site 00544   ; OUTI
site 00546   ; OUTI
site 00548   ; OUTI
site 0054A   ; OUTI
site 0054C   ; OUTI
site 0054E   ; OUTI
site 00550   ; OUTI
site 00552   ; OUTI
site 00554   ; OUTI
site 00556   ; OUTI
site 00558   ; OUTI
site 0055A   ; OUTI
site 0055C   ; OUTI
site 0055E   ; OUTI
site 00560   ; OUTI
site 00562   ; OUTI
site 00564   ; OUTI
site 00566   ; OUTI
site 00568   ; OUTI
site 0056A   ; OUTI
site 0056C   ; OUTI
site 0056E   ; OUTI
site 00570   ; OUTI
site 00572   ; OUTI
site 00574   ; OUTI
site 00576   ; OUTI
site 00578   ; OUTI
site 0057A   ; OUTI
site 0057C   ; OUTI
site 0057E   ; OUTI
site 00580   ; OUTI
site 00582   ; OUTI
site 00584   ; OUTI
site 00586   ; OUTI
site 00588   ; OUTI
site 0058A   ; OUTI
site 0058C   ; OUTI
site 0058E   ; OUTI
site 00590   ; OUTI
site 00592   ; OUTI
site 00594   ; OUTI
site 00596   ; OUTI
site 00598   ; OUTI
site 0059A   ; OUTI
site 0059C   ; OUTI
site 0059E   ; OUTI
site 005A0   ; OUTI
site 005A2   ; OUTI
site 005A4   ; OUTI
site 005A6   ; OUTI
site 005A8   ; OUTI
site 005AA   ; OUTI
site 005AC   ; OUTI
site 005AE   ; OUTI
site 005B0   ; OUTI
site 005B2   ; OUTI
site 005B4   ; OUTI
site 005B6   ; OUTI
site 005B8   ; OUTI
site 005BA   ; OUTI
site 005BC   ; OUTI
site 005BE   ; OUTI
site 005C0   ; OUTI
site 005C2   ; OUTI
site 005C4   ; OUTI
site 005C6   ; OUTI
site 005C8   ; OUTI
site 005CA   ; OUTI
site 005CC   ; OUTI
site 005CE   ; OUTI
site 005D0   ; OUTI
site 005D2   ; OUTI
site 005D4   ; OUTI
site 005D6   ; OUTI
site 005D8   ; OUTI
site 005DA   ; OUTI
site 005DC   ; OUTI
site 005DE   ; OUTI
site 005E0   ; OUTI
site 005E2   ; OUTI
site 005E4   ; OUTI
site 005E6   ; OUTI
site 005E8   ; OUTI
site 005EA   ; OUTI
site 005EC   ; OUTI
site 005EE   ; OUTI
site 005F0   ; OUTI
site 005F2   ; OUTI
site 005F4   ; OUTI
site 005F6   ; OUTI
site 005F8   ; OUTI
site 005FA   ; OUTI
site 005FC   ; OUTI
site 005FE   ; OUTI
site 00600   ; OUTI
site 00602   ; OUTI
site 00604   ; OUTI
site 00606   ; OUTI
site 00608   ; OUTI
site 0060A   ; OUTI
site 0060C   ; OUTI
site 0060E   ; OUTI
site 00610   ; OUTI
site 00612   ; OUTI
site 00614   ; OUTI
site 00616   ; OUTI
site 00618   ; OUTI
site 0061A   ; OUTI
site 0061C   ; OUTI
site 0061E   ; OUTI
site 00620   ; OUTI
site 00622   ; OUTI
site 00624   ; OUTI
site 00626   ; OUTI
site 00628   ; OUTI
site 0062A   ; OUTI
site 0062C   ; OUTI
site 0062E   ; OUTI
site 00630   ; OUTI
site 00632   ; OUTI
site 00634   ; OUTI
site 00636   ; OUTI
site 00638   ; OUTI
site 0063A   ; OUTI
site 0063C   ; OUTI
site 0063E   ; OUTI
site 00640   ; OUTI
site 00642   ; OUTI
site 00644   ; OUTI
site 00646   ; OUTI
site 00648   ; OUTI
site 0064A   ; OUTI
site 0064C   ; OUTI
site 0064E   ; OUTI
site 00650   ; OUTI
site 00652   ; OUTI
site 00654   ; OUTI
site 00656   ; OUTI
site 00658   ; OUTI
site 0065A   ; OUTI
site 0065C   ; OUTI
site 0065E   ; OUTI
site 00660   ; OUTI
site 00662   ; OUTI
site 00664   ; OUTI
site 00666   ; OUTI
site 00668   ; OUTI
site 0066A   ; OUTI
site 0066C   ; OUTI
site 0066E   ; OUTI
site 00670   ; OUTI
site 00672   ; OUTI
site 00674   ; OUTI
site 00676   ; OUTI
site 00678   ; OUTI
site 0067A   ; OUTI
site 0067C   ; OUTI
site 0067E   ; OUTI
site 00680   ; OUTI
site 00682   ; OUTI
site 00684   ; OUTI
site 00686   ; OUTI
site 00688   ; OUTI
site 0068A   ; OUTI
site 0068C   ; OUTI
site 0068E   ; OUTI
site 00690   ; OUTI
site 00692   ; OUTI
site 00694   ; OUTI
site 00696   ; OUTI
site 00698   ; OUTI
site 0069A   ; OUTI
site 0069C   ; OUTI
site 0069E   ; OUTI
site 006A0   ; OUTI
site 006A2   ; OUTI
site 006A4   ; OUTI
site 006A6   ; OUTI
site 006A8   ; OUTI
site 006AA   ; OUTI
site 006AC   ; OUTI
site 006AE   ; OUTI
site 006B0   ; OUTI
site 006B2   ; OUTI
site 006B4   ; OUTI
site 006B6   ; OUTI
site 006B8   ; OUTI
site 006BA   ; OUTI
site 006BC   ; OUTI
site 006BE   ; OUTI
site 006C0   ; OUTI
site 006C2   ; OUTI
site 006C4   ; OUTI
site 006C6   ; OUTI
site 006C8   ; OUTI
site 006CA   ; OUTI
site 006CC   ; OUTI
site 006CE   ; OUTI
site 006D0   ; OUTI
site 006D2   ; OUTI
site 006D4   ; OUTI
site 006D6   ; OUTI
site 006D8   ; OUTI
site 006DA   ; OUTI
site 006DC   ; OUTI
site 006DE   ; OUTI
site 006E0   ; OUTI
site 006E2   ; OUTI
site 006E4   ; OUTI
site 006E6   ; OUTI
site 006E8   ; OUTI
site 006EA   ; OUTI
site 006EC   ; OUTI
site 006EE   ; OUTI
site 006F0   ; OUTI
site 006F2   ; OUTI
site 006F4   ; OUTI
site 006F6   ; OUTI
site 006F8   ; OUTI
site 006FA   ; OUTI
site 006FC   ; OUTI
site 006FE   ; OUTI
site 00700   ; OUTI
site 00702   ; OUTI
site 00704   ; OUTI
site 00706   ; OUTI
site 00708   ; OUTI
site 0070A   ; OUTI
site 0070C   ; OUTI
site 0070E   ; OUTI
site 00710   ; OUTI
site 00712   ; OUTI
site 00714   ; OUTI
site 00716   ; OUTI
site 00718   ; OUTI
site 0071A   ; OUTI
site 0071C   ; OUTI
site 0071E   ; OUTI
site 00720   ; OUTI
site 00722   ; OUTI
site 00724   ; OUTI
site 00726   ; OUTI
site 00728   ; OUTI
site 0072A   ; OUTI
site 0072C   ; OUTI
site 0072E   ; OUTI
site 00730   ; OUTI
site 00732   ; OUTI
site 00734   ; OUTI
site 00736   ; OUTI
site 00738   ; OUTI
site 0073A   ; OUTI
site 0073C   ; OUTI
site 0073E   ; OUTI
site 00740   ; OUTI
site 00742   ; OUTI
site 00744   ; OUTI
site 00746   ; OUTI
site 00748   ; OUTI
site 0074A   ; OUTI
site 0074C   ; OUTI
site 0074E   ; OUTI
site 00750   ; OUTI
site 00752   ; OUTI
site 00754   ; OUTI
site 00756   ; OUTI
site 00758   ; OUTI
site 0075A   ; OUTI
site 0075C   ; OUTI
site 0075E   ; OUTI
site 00760   ; OUTI
site 00762   ; OUTI
site 00764   ; OUTI
site 00766   ; OUTI
site 00768   ; OUTI
site 0076A   ; OUTI
site 0076C   ; OUTI
site 0076E   ; OUTI
site 00770   ; OUTI
site 00772   ; OUTI
site 00774   ; OUTI
site 00776   ; OUTI
site 00778   ; OUTI
site 0077A   ; OUTI
site 0077C   ; OUTI
site 0077E   ; OUTI
site 00780   ; OUTI
site 00782   ; OUTI
site 00784   ; OUTI
site 00786   ; OUTI
site 00788   ; OUTI
site 0078A   ; OUTI
site 0078C   ; OUTI
site 0078E   ; OUTI
site 00790   ; OUTI
site 00792   ; OUTI
site 00794   ; OUTI
site 00796   ; OUTI
site 00798   ; OUTI
site 0079A   ; OUTI
site 0079C   ; OUTI
site 0079E   ; OUTI
site 007A0   ; OUTI
site 007A2   ; OUTI
site 007A4   ; OUTI
site 007A6   ; OUTI
site 007A8   ; OUTI
site 007AA   ; OUTI
site 007AC   ; OUTI
site 007AE   ; OUTI
site 007B0   ; OUTI
site 007B2   ; OUTI
site 007B4   ; OUTI
site 007B6   ; OUTI
site 007B8   ; OUTI
site 007BA   ; OUTI
site 007BC   ; OUTI
site 007BE   ; OUTI
site 007C0   ; OUTI
site 007C2   ; OUTI
site 007C4   ; OUTI
site 007C6   ; OUTI
site 007C8   ; OUTI
site 007CA   ; OUTI
site 007CC   ; OUTI
site 007CE   ; OUTI
site 007D0   ; OUTI
site 007D2   ; OUTI
site 007D4   ; OUTI
site 007D6   ; OUTI
site 007D8   ; OUTI
site 007DA   ; OUTI
site 007DC   ; OUTI
site 007DE   ; OUTI
site 007E0   ; OUTI
site 007E2   ; OUTI
site 007E4   ; OUTI
site 007E6   ; OUTI
site 007E8   ; OUTI
site 007EA   ; OUTI
site 007EC   ; OUTI
site 007EE   ; OUTI
site 007F0   ; OUTI
site 007F2   ; OUTI
site 007F4   ; OUTI
site 007F6   ; OUTI
site 007F8   ; OUTI
site 007FA   ; OUTI
site 007FC   ; OUTI
site 007FE   ; OUTI
site 00800   ; OUTI
site 00802   ; OUTI
site 00804   ; OUTI
site 00806   ; OUTI
site 00808   ; OUTI
site 0080A   ; OUTI
site 0080C   ; OUTI
site 0080E   ; OUTI
site 00810   ; OUTI
site 00812   ; OUTI
site 00814   ; OUTI
site 00816   ; OUTI
site 00818   ; OUTI
site 0081A   ; OUTI
site 0081C   ; OUTI
site 0081E   ; OUTI
site 00820   ; OUTI
site 00822   ; OUTI
site 00824   ; OUTI
site 00826   ; OUTI
site 00828   ; OUTI
site 0082A   ; OUTI
site 0082C   ; OUTI
site 0082E   ; OUTI
site 00830   ; OUTI
site 00832   ; OUTI
site 00834   ; OUTI
site 00836   ; OUTI
site 00838   ; OUTI
site 0083A   ; OUTI
site 0083C   ; OUTI
site 0083E   ; OUTI
site 00840   ; OUTI
site 00842   ; OUTI
site 00844   ; OUTI
site 00846   ; OUTI
site 00848   ; OUTI
site 0084A   ; OUTI
site 0084C   ; OUTI
site 0084E   ; OUTI
site 00850   ; OUTI
site 00852   ; OUTI
site 00854   ; OUTI
site 00856   ; OUTI
site 00858   ; OUTI
site 0085A   ; OUTI
site 0085C   ; OUTI
site 0085E   ; OUTI
site 00860   ; OUTI
site 00862   ; OUTI
site 00864   ; OUTI
site 00866   ; OUTI
site 00868   ; OUTI
site 0086A   ; OUTI
site 0086C   ; OUTI
site 0086E   ; OUTI
site 00870   ; OUTI
site 00872   ; OUTI
site 00874   ; OUTI
site 00876   ; OUTI
site 00878   ; OUTI
site 0087A   ; OUTI
site 0087C   ; OUTI
site 0087E   ; OUTI
site 00880   ; OUTI
site 00882   ; OUTI
site 00884   ; OUTI
site 00886   ; OUTI
site 00888   ; OUTI
site 0088A   ; OUTI
site 0088C   ; OUTI
site 0088E   ; OUTI
site 00890   ; OUTI
site 00892   ; OUTI
site 00894   ; OUTI
site 00896   ; OUTI
site 00898   ; OUTI
site 0089A   ; OUTI
site 0089C   ; OUTI
site 0089E   ; OUTI
site 008A0   ; OUTI
site 008A2   ; OUTI
site 008A4   ; OUTI
site 008A6   ; OUTI
site 008A8   ; OUTI
site 008AA   ; OUTI
site 008AC   ; OUTI
site 008AE   ; OUTI
site 008B0   ; OUTI
site 008B2   ; OUTI
site 008B4   ; OUTI
site 008B6   ; OUTI
site 008B8   ; OUTI
site 008BA   ; OUTI
site 008BC   ; OUTI
site 008BE   ; OUTI
site 008C0   ; OUTI
site 008C2   ; OUTI
site 008C4   ; OUTI
site 008C6   ; OUTI
site 008C8   ; OUTI
site 008CA   ; OUTI
site 008CC   ; OUTI
site 008CE   ; OUTI
site 008D0   ; OUTI
site 008D2   ; OUTI
site 008D4   ; OUTI
site 008D6   ; OUTI
site 008D8   ; OUTI
site 008DA   ; OUTI
site 008DC   ; OUTI
site 008DE   ; OUTI
site 008E0   ; OUTI
site 008E2   ; OUTI
site 008E4   ; OUTI
site 008E6   ; OUTI
site 008E8   ; OUTI
site 008EA   ; OUTI
site 008EC   ; OUTI
site 008EE   ; OUTI
site 008F0   ; OUTI
site 008F2   ; OUTI
site 008F4   ; OUTI
site 008F6   ; OUTI
site 008F8   ; OUTI
site 008FA   ; OUTI
site 008FC   ; OUTI
site 008FE   ; OUTI
site 00900   ; OUTI
site 00902   ; OUTI
site 00904   ; OUTI
site 00906   ; OUTI
site 00908   ; OUTI
site 0090A   ; OUTI
site 0090C   ; OUTI
site 0090E   ; OUTI
site 00910   ; OUTI
site 00912   ; OUTI
site 00914   ; OUTI
site 00916   ; OUTI
site 00918   ; OUTI
site 0091A   ; OUTI
site 0091C   ; OUTI
site 0091E   ; OUTI
site 00920   ; OUTI
site 00922   ; OUTI
site 00924   ; OUTI
site 00926   ; OUTI
site 00928   ; OUTI
site 0092A   ; OUTI
site 0092C   ; OUTI
site 0092E   ; OUTI
site 00930   ; OUTI
site 00932   ; OUTI
site 00934   ; OUTI
site 00936   ; OUTI
site 00938   ; OUTI
site 0093A   ; OUTI
site 0093C   ; OUTI
site 0093E   ; OUTI
site 00940   ; OUTI
site 00942   ; OUTI
site 00944   ; OUTI
site 00946   ; OUTI
site 00948   ; OUTI
site 0094A   ; OUTI
site 0094C   ; OUTI
site 0094E   ; OUTI
site 00950   ; OUTI
site 00952   ; OUTI
site 00954   ; OUTI
site 00956   ; OUTI
site 00958   ; OUTI
site 0095A   ; OUTI
site 0095C   ; OUTI
site 0095E   ; OUTI
site 00960   ; OUTI
site 00962   ; OUTI
site 00964   ; OUTI
site 00966   ; OUTI
site 00968   ; OUTI
site 0096A   ; OUTI
site 0096C   ; OUTI
site 0096E   ; OUTI
site 00970   ; OUTI
site 00972   ; OUTI
site 00974   ; OUTI
site 00976   ; OUTI
site 00978   ; OUTI
site 0097A   ; OUTI
site 0097C   ; OUTI
site 0097E   ; OUTI
site 00980   ; OUTI
site 00982   ; OUTI
site 00984   ; OUTI
site 00986   ; OUTI
site 00988   ; OUTI
site 0098A   ; OUTI
site 0098C   ; OUTI
site 0098E   ; OUTI
site 00990   ; OUTI
site 00992   ; OUTI
site 00994   ; OUTI
site 00996   ; OUTI
site 00998   ; OUTI
site 0099A   ; OUTI
site 0099C   ; OUTI
site 0099E   ; OUTI
site 009A0   ; OUTI
site 009A2   ; OUTI
site 009A4   ; OUTI
site 009A6   ; OUTI
site 009A8   ; OUTI
site 009AA   ; OUTI
site 009AC   ; OUTI
site 009AE   ; OUTI
site 009B0   ; OUTI
site 009B2   ; OUTI
site 009B4   ; OUTI
site 009B6   ; OUTI
site 009B8   ; OUTI
site 009BA   ; OUTI
site 009BC   ; OUTI
site 009BE   ; OUTI
site 009C0   ; OUTI
site 009C2   ; OUTI
site 009C4   ; OUTI
site 009C6   ; OUTI
site 009C8   ; OUTI
site 009CA   ; OUTI
site 009CC   ; OUTI
site 009CE   ; OUTI
site 009D0   ; OUTI
site 009D2   ; OUTI
site 009D4   ; OUTI
site 009D6   ; OUTI
site 009D8   ; OUTI
site 009DA   ; OUTI
site 009DC   ; OUTI
site 009DE   ; OUTI
site 009E0   ; OUTI
site 009E2   ; OUTI
site 009E4   ; OUTI
site 009E6   ; OUTI
site 009E8   ; OUTI
site 009EA   ; OUTI
site 009EC   ; OUTI
site 009EE   ; OUTI
site 009F0   ; OUTI
site 009F2   ; OUTI
site 009F4   ; OUTI
site 009F6   ; OUTI
site 009F8   ; OUTI
site 009FA   ; OUTI
site 009FC   ; OUTI
site 009FE   ; OUTI
site 00A00   ; OUTI
site 00A02   ; OUTI
site 00A04   ; OUTI
site 00A06   ; OUTI
site 00A08   ; OUTI
site 00A0A   ; OUTI
site 00A0C   ; OUTI
site 00A0E   ; OUTI
site 00A10   ; OUTI
site 00A12   ; OUTI
site 00A14   ; OUTI
site 00A16   ; OUTI
site 00A18   ; OUTI
site 00A1A   ; OUTI
site 00A1C   ; OUTI
site 00A1E   ; OUTI
site 00A20   ; OUTI
site 00A22   ; OUTI
site 00A24   ; OUTI
site 00A26   ; OUTI
site 00A28   ; OUTI
site 00A2A   ; OUTI
site 00A2C   ; OUTI
site 00A2E   ; OUTI
site 00A30   ; OUTI
site 00A32   ; OUTI
site 00A34   ; OUTI
site 00A36   ; OUTI
site 00A38   ; OUTI
site 00A3A   ; OUTI
site 00A3C   ; OUTI
site 00A3E   ; OUTI
site 00A40   ; OUTI
site 00A42   ; OUTI
site 00A44   ; OUTI
site 00A46   ; OUTI
site 00A48   ; OUTI
site 00A4A   ; OUTI
site 00A4C   ; OUTI
site 00A4E   ; OUTI
site 00A50   ; OUTI
site 00A52   ; OUTI
site 00A54   ; OUTI
site 00A56   ; OUTI
site 00A58   ; OUTI
site 00A5A   ; OUTI
site 00A5C   ; OUTI
site 00A5E   ; OUTI
site 00A60   ; OUTI
site 00A62   ; OUTI
site 00A64   ; OUTI
site 00A66   ; OUTI
site 00A68   ; OUTI
site 00A6A   ; OUTI
site 00A6C   ; OUTI
site 00A6E   ; OUTI
site 00A70   ; OUTI
site 00A72   ; OUTI
site 00A74   ; OUTI
site 00A76   ; OUTI
site 00A78   ; OUTI
site 00A7A   ; OUTI
site 00A7C   ; OUTI
site 00A7E   ; OUTI
site 00A80   ; OUTI
site 00A82   ; OUTI
site 00A84   ; OUTI
site 00A86   ; OUTI
site 00A88   ; OUTI
site 00A8A   ; OUTI
site 00A8C   ; OUTI
site 00A8E   ; OUTI
site 00A90   ; OUTI
site 00A92   ; OUTI
site 00A94   ; OUTI
site 00A96   ; OUTI
site 00A98   ; OUTI
site 00A9A   ; OUTI
site 00A9C   ; OUTI
site 00A9E   ; OUTI
site 00AA0   ; OUTI
site 00AA2   ; OUTI
site 00AA4   ; OUTI
site 00AA6   ; OUTI
site 00AA8   ; OUTI
site 00AAA   ; OUTI
site 00AAC   ; OUTI
site 00AAE   ; OUTI
site 00AB0   ; OUTI
site 00AB2   ; OUTI
site 00AB4   ; OUTI
site 00AB6   ; OUTI
site 00AB8   ; OUTI
site 00ABA   ; OUTI
site 00ABC   ; OUTI
site 00ABE   ; OUTI
site 00AC0   ; OUTI
site 00AC2   ; OUTI
site 00AC4   ; OUTI
site 00AC6   ; OUTI
site 00AC8   ; OUTI
site 00ACA   ; OUTI
site 00ACC   ; OUTI
site 00ACE   ; OUTI
site 00AD0   ; OUTI
site 00AD2   ; OUTI
site 00AD4   ; OUTI
site 00AD6   ; OUTI
site 00AD8   ; OUTI
site 00ADA   ; OUTI
site 00ADC   ; OUTI
site 00ADE   ; OUTI
site 00AE0   ; OUTI
site 00AE2   ; OUTI
site 00AE4   ; OUTI
site 00AE6   ; OUTI
site 00AE8   ; OUTI
site 00AEA   ; OUTI
site 00AEC   ; OUTI
site 00AEE   ; OUTI
site 00AF0   ; OUTI
site 00AF2   ; OUTI
site 00AF4   ; OUTI
site 00AF6   ; OUTI
site 00AF8   ; OUTI
site 00AFA   ; OUTI
site 00AFC   ; OUTI
site 00AFE   ; OUTI
site 00B00   ; OUTI
site 00B02   ; OUTI
site 00B04   ; OUTI
site 00B06   ; OUTI
site 00B08   ; OUTI
site 00B0A   ; OUTI
site 00B0C   ; OUTI
site 00B0E   ; OUTI
site 00B10   ; OUTI
site 00B12   ; OUTI
site 00B14   ; OUTI
site 00B16   ; OUTI
site 00B18   ; OUTI
site 00B1A   ; OUTI
site 00B1C   ; OUTI
site 00B1E   ; OUTI
site 00B20   ; OUTI
site 00B22   ; OUTI
site 00B24   ; OUTI
site 00B26   ; OUTI
site 00B28   ; OUTI
site 00B2A   ; OUTI
site 00B2C   ; OUTI
site 00B2E   ; OUTI
site 00B30   ; OUTI
site 00B32   ; OUTI
site 00B34   ; OUTI
site 00B36   ; OUTI
site 00B38   ; OUTI
site 00B3A   ; OUTI
site 00B3C   ; OUTI
site 00B3E   ; OUTI
site 00B40   ; OUTI
site 00B42   ; OUTI
site 00B44   ; OUTI
site 00B46   ; OUTI
site 00B48   ; OUTI
site 00B4A   ; OUTI
site 00B4C   ; OUTI
site 00B4E   ; OUTI
site 00B50   ; OUTI
site 00B52   ; OUTI
site 00B54   ; OUTI
site 00B56   ; OUTI
site 00B58   ; OUTI
site 00B5A   ; OUTI
site 00B5C   ; OUTI
site 00B5E   ; OUTI
site 00B60   ; OUTI
site 00B62   ; OUTI
site 00B64   ; OUTI
site 00B66   ; OUTI
site 00B68   ; OUTI
site 00B6A   ; OUTI
site 00B6C   ; OUTI
site 00B6E   ; OUTI
site 00B70   ; OUTI
site 00B72   ; OUTI
site 00B74   ; OUTI
site 00B76   ; OUTI
site 00B78   ; OUTI
site 00B7A   ; OUTI
site 00B7C   ; OUTI
site 00B7E   ; OUTI
site 00B80   ; OUTI
site 00B82   ; OUTI
site 00B84   ; OUTI
site 00B86   ; OUTI
site 00B88   ; OUTI
site 00B8A   ; OUTI
site 00B8C   ; OUTI
site 00B8E   ; OUTI
site 00B90   ; OUTI
site 00B92   ; OUTI
site 00B94   ; OUTI
site 00B96   ; OUTI
site 00B98   ; OUTI
site 00B9A   ; OUTI
site 00B9C   ; OUTI
site 00B9E   ; OUTI
site 00BA0   ; OUTI
site 00BED   ; OUT ($DF),A
site 00BF5   ; OUT ($DE),A
site 00BF7   ; IN A,($DE)
site 00C01   ; OUT ($3F),A
site 00C03   ; IN A,($DD)
site 00C0D   ; OUT ($3F),A
site 00C0F   ; IN A,($DD)
site 00C18   ; OUT ($3F),A
site 00C2D   ; IN A,($DC)
site 00C5B   ; OUT ($3E),A
site 00C63   ; OUT ($F2),A
site 00C66   ; IN A,($F2)
site 00C78   ; OUT ($F2),A
site 00C80   ; OUT ($3E),A
site 00CAA   ; IN A,($DD)
site 00CC1   ; IN A,($DC)
site 00CFF   ; IN A,($DC)
site 00D05   ; IN A,($DD)
site 00D0E   ; IN A,($DC)
site 00D21   ; OUT ($3F),A
site 00D27   ; IN A,($DC)
site 00D2E   ; OUT ($3F),A
site 00D34   ; IN A,($DC)
site 00D3B   ; IN A,($DC)
site 00D46   ; IN A,($DC)
site 013E6   ; IN A,($BF)
site 01D61   ; IN A,($BE)
site 01D63   ; IN A,($BE)
site 01D83   ; OUT (C),E
site 01D85   ; OUT (C),D
site 01DA8   ; OUT (C),L
site 01DAB   ; OUT (C),H
site 01DAE   ; OUT (C),B
site 01DB1   ; OUT (C),H
site 01DB4   ; OUT (C),E
site 01DB7   ; OUT (C),H
site 024DE   ; OUT (C),B
site 024ED   ; OUT (C),A
site 02D81   ; OUT ($BE),A
site 02DA5   ; OUT (C),B
site 02DAB   ; OUT (C),B
site 02DAE   ; IN A,(C)
site 02DC9   ; OUT ($BE),A
site 0327B   ; OUT ($BE),A
site 032A3   ; OUT ($BE),A
site 032A7   ; OUT ($BE),A
site 0336F   ; OUT ($BE),A
site 033F4   ; OUT ($BE),A
site 03657   ; OUT ($BE),A
site 038D8   ; OUT ($BF),A
site 038DC   ; OUT ($BF),A
site 038E1   ; OUT ($BF),A
site 038E5   ; OUT ($BF),A
site 0393F   ; OUT (C),E
site 03941   ; OUT (C),D
site 0394C   ; OUT ($BE),A
site 03958   ; OUT ($BE),A
site 03A02   ; OUT ($BE),A
site 03A11   ; OUT ($BE),A
site 03BF9   ; OUTI
site 03BFC   ; OUTI
site 03CA3   ; OUTI
site 0419A   ; OUT ($BF),A
site 0419E   ; OUT ($BF),A
site 041A7   ; OUT ($BE),A
site 041AB   ; OUT ($BE),A
site 080D1   ; OUT ($7F),A
site 080D5   ; OUT ($7F),A
site 080E7   ; OUT (C),B
site 080EC   ; OUT ($F1),A
site 080F2   ; OUT (C),B
site 080F7   ; OUT ($F1),A
site 08226   ; OUT ($F0),A
site 0822F   ; OUT ($F1),A
site 08247   ; OUT ($7F),A
site 08257   ; OUT (C),D
site 0825D   ; OUT ($F1),A
site 0828A   ; OUT ($7F),A
site 0828E   ; OUT ($7F),A
site 08296   ; OUT ($F0),A
site 082A4   ; OUT ($F1),A
site 082D6   ; OTIR
site 082E4   ; OTIR
site 082EE   ; OUT ($F0),A
site 082F4   ; OUT ($F1),A
site 08300   ; OUTI
site 08306   ; OUTI
site 08498   ; OUT ($7F),A
site 0849C   ; OUT ($7F),A
site 0852C   ; OUT ($7F),A
site 08530   ; OUT ($7F),A
site 08558   ; OUT ($7F),A
site 0855C   ; OUT ($7F),A
site 08560   ; OUT ($7F),A
site 08564   ; OUT ($7F),A
site 08567   ; OUT ($7F),A
site 085CD   ; OUT ($F0),A
site 085D4   ; OUT ($F1),A
site 085DC   ; OUT ($F0),A
site 085E2   ; OUT ($F1),A
site 086D5   ; OUT ($F0),A
site 086DF   ; OUT (C),L
site 086E8   ; OUT ($F0),A
site 08703   ; OUT (C),H
site 0870B   ; OUT ($F0),A
site 08719   ; OUT ($F1),A
site 08725   ; OUT ($F0),A
site 0872E   ; OUT ($F1),A
site 08930   ; OUT ($F0),A
site 08938   ; OUT (C),A
site 0893D   ; OUT ($F0),A
site 08943   ; OUTI
site 08991   ; OUT ($7F),A
site 08A3C   ; OUT ($7F),A
site 08A63   ; OUT ($7F),A
site 08A68   ; OUT ($7F),A
site 08AAF   ; OUT ($F0),A
site 08ABA   ; OUT ($F1),A
site 08AC8   ; OUT ($F0),A
site 08ADC   ; OUT ($F0),A
site 08BA5   ; OUTI
site 08BA7   ; OUTI
site 08BA9   ; OUTI
site 08BAB   ; OUTI
site 08BAD   ; OUTI
site 08BAF   ; OUTI
site 08BB1   ; OUTI
site 08BB3   ; OUTI
site 08BB5   ; OUTI
site 08BB7   ; OUTI
site 08BB9   ; OUTI
site 08BC3   ; OUT (C),D
site 08BC9   ; OUT ($F1),A
site 08C08   ; OUT ($7F),A
site 08C5E   ; OUT ($7F),A
site 08C9D   ; OUT ($7F),A
site 08CF1   ; OUT ($7F),A
site 08D11   ; OUT ($7F),A
site 08D5D   ; OUT ($7F),A
site 08D67   ; OUT ($7F),A
site 08DAF   ; OUT ($7F),A
site 0020D   ; OUT ($BF),A
site 00210   ; OUT ($BF),A
site 00214   ; IN A,($BE)
site 00255   ; OUT ($BF),A
site 00258   ; OUT ($BF),A
site 0025B   ; IN A,($BE)
site 00269   ; IN A,($BE)
site 002E5   ; OUT (C),D

# Sprite table and scroll before the sprite tiles. The frame handler calls $0473, the sprite
# tile upload (($C144) tiles of 32 bytes from ($C140), bank ($C145), to VRAM ($C142), through the
# unrolled OUTI run $04E2-$0BA1), then $03AE, the sprite table, then $38CC, which writes the
# scroll (registers 8 and 9 from $C2DA and $C2D3, when bit 0 of $C2D0 is set and bit 1 clear)
# and the name table cells at the edges. $0473 and $03AE run only when $C112 is set; $03AE
# clears it. A big upload (the car's new pose) takes about 63 lines on the Next and ends past
# the ULA interrupt's line; the runtime then runs the once-a-frame work at the trap's exit,
# before the sprite table, and the car showed its new tiles in its old sprite layout for one
# frame; the scroll came 30 to 70 lines into the picture, and the lines above it kept the old
# scroll. The cave far-calls pre, which writes the sprite table and the scroll first, so the
# work sees all three, and the scroll is set before the picture. $38CC writes the same scroll
# values again after the upload.
asm 00476 5   ; LD A,($C112) : OR A : RET Z
    rst $28
    db far_io, pg_pre, ent_pre
    ret z
endasm

page 0 pre
; pre: Z when $C112 is clear (A = 0, the game's RET Z returns from $0473). Else the sprite
; table ($03AE), the scroll as $38D5-$38E5 writes it, and NZ, so the upload goes on.
pre:
    ld a,($C112)
    or a
    ret z
    call $03AE          ; the sprite table; clears $C112
    ld a,($C2D0)
    rrca
    jr nc,pre_nz
    rrca
    jr c,pre_nz
    ld a,($C2DA)
    ld e,a
    ld d,$88
    call $0008          ; the game's register write (LD A,E : OUT ($BF),A : LD A,D : OUT ($BF),A)
    ld a,($C2D3)
    ld e,a
    ld d,$89
    call $0008
pre_nz:
    or 1
    ret
endpage
