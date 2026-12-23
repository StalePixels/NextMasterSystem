# Sonic Blast (Brazil) (En), CRC32 96B3F29E, 1 MB, Sega mapper.
# Drafted by tools/mkspec.py from the sitescan output with the 600 s reference log and the
# entry points below, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the vector, the game starts at $0003.
#   The game uses no RST $00. Its one RST ($18 at $0005) runs the V counter wait at $0018.
# - The interrupt routine at $0038 jumps through the word at $D139 (frame) or $D137 (line).
#   The installers at $0C1E-$0DF4 (jump table $0C4A, and the bank 0 jump vectors at
#   $0340-$0436) store each handler pair; every installer and vector is a scan entry.
# - Slot 1 holds bank 1, except in the sound calls ($0AD3-$0AEB at power-on and
#   $0BAA-$0BB8 in the frame handler), which map bank 2 there: the slot 1 targets of the
#   vectors and of the bank 0 calls are bank 1 entries, $4C4C a bank 2 entry.
# - Unreferenced bank 0 code, patched as the code it is: the second reset path at $0AB2,
#   the CRAM writes at $0BF3 and $0C0A, the register 0 write at $0C2B, the handlers at $0E00
#   and $0E26, the VDP library routines at $1A7E-$1B1B, the dead writes at $0B4A-$0B52
#   (jumped over by $0B47) and the 64 OUTDs at $3215-$3294.
# - No HALT on any code path.
name Sonic Blast
cart 96B3F29E
hz 60		; No-Intro region Brazil
vector 00 io
start 0003
asm 00AB3 2   ; IM 1 -> IM 2 (the second reset path)
    im 2
endasm
site 00018   ; IN A,($7E)
site 0003A   ; IN A,($BF)
site 00B41   ; OUT ($BF),A
site 00B45   ; OUT ($BF),A
site 00B4D   ; OUT ($BF),A
site 00B51   ; OUT ($BF),A
site 00B56   ; OUT ($BF),A
site 00B5A   ; OUT ($BF),A
site 00BF5   ; OUT ($BF),A
site 00BFB   ; OUT ($BF),A
site 00BFF   ; OUT ($BE),A
site 00C0C   ; OUT ($BF),A
site 00C12   ; OUT ($BF),A
site 00C16   ; OUT ($BE),A
site 00C33   ; OUT ($BF),A
site 00C37   ; OUT ($BF),A
site 00D7D   ; OUT ($BF),A
site 00D81   ; OUT ($BF),A
site 00D8B   ; OUT ($BF),A
site 00D8F   ; OUT ($BF),A
site 00D99   ; OUT ($BF),A
site 00D9D   ; OUT ($BF),A
site 00E0B   ; OUT ($BF),A
site 00E0F   ; OUT ($BF),A
site 00E19   ; OUT ($BF),A
site 00E1D   ; OUT ($BF),A
site 00E28   ; IN A,($BF)
site 00E53   ; OUT ($BF),A
site 00E57   ; OUT ($BF),A
site 00E65   ; OUT ($BF),A
site 00E69   ; OUT ($BF),A
site 00E77   ; OUT ($BF),A
site 00E7B   ; OUT ($BF),A
site 00EB3   ; OUT ($BF),A
site 00EB7   ; OUT ($BF),A
site 00EC1   ; OUT ($BF),A
site 00EC5   ; OUT ($BF),A
site 00ED2   ; OUT ($BF),A
site 00ED6   ; OUT ($BF),A
site 00EDA   ; OUT ($BF),A
site 00EDE   ; OUT ($BF),A
site 00EEB   ; OUT ($BF),A
site 00EEF   ; OUT ($BF),A
site 00F03   ; OUT ($BF),A
site 00F07   ; OUT ($BF),A
site 00F0B   ; OUT ($BF),A
site 00F0F   ; OUT ($BF),A
site 00F1C   ; OUT ($BF),A
site 00F20   ; OUT ($BF),A
site 00F31   ; OUT ($BF),A
site 00F35   ; OUT ($BF),A
site 00F39   ; OUT ($BF),A
site 00F3D   ; OUT ($BF),A
site 00F4A   ; OUT ($BF),A
site 00F4E   ; OUT ($BF),A
site 00FD3   ; OUT ($BF),A
site 00FD7   ; OUT ($BF),A
site 00FE3   ; OUT ($BF),A
site 00FE7   ; OUT ($BF),A
site 00FF3   ; OUT ($BF),A
site 00FF7   ; OUT ($BF),A
site 01001   ; OUT ($BF),A
site 01005   ; OUT ($BF),A
site 01016   ; OUT ($BF),A
site 0101A   ; OUT ($BF),A
site 01021   ; OUT ($BF),A
site 01025   ; OUT ($BF),A
site 01029   ; OUT ($BF),A
site 0102D   ; OUT ($BF),A
site 01052   ; OUT ($BF),A
site 01056   ; OUT ($BF),A
site 01060   ; OUT ($BF),A
site 01064   ; OUT ($BF),A
site 0106F   ; IN A,($BF)
site 0109A   ; OUT ($BF),A
site 0109E   ; OUT ($BF),A
site 010AC   ; OUT ($BF),A
site 010B0   ; OUT ($BF),A
site 010C0   ; OUT ($BF),A
site 010C4   ; OUT ($BF),A
site 010E3   ; OUT ($BF),A
site 010E7   ; OUT ($BF),A
site 010EB   ; OUT ($BF),A
site 010EF   ; OUT ($BF),A
site 01116   ; OUT ($BF),A
site 0111A   ; OUT ($BF),A
site 01124   ; OUT ($BF),A
site 01128   ; OUT ($BF),A
site 01135   ; OUT ($BF),A
site 01139   ; OUT ($BF),A
site 0113D   ; OUT ($BF),A
site 01141   ; OUT ($BF),A
site 01152   ; OUT ($BF),A
site 01156   ; OUT ($BF),A
site 0115A   ; OUT ($BF),A
site 0115E   ; OUT ($BF),A
site 01177   ; OUT ($BF),A
site 0117B   ; OUT ($BF),A
site 0117F   ; OUT ($BF),A
site 01183   ; OUT ($BF),A
site 011CA   ; OUT ($BF),A
site 011CE   ; OUT ($BF),A
site 011DA   ; OUT ($BF),A
site 011DE   ; OUT ($BF),A
site 011EA   ; OUT ($BF),A
site 011EE   ; OUT ($BF),A
site 011F8   ; OUT ($BF),A
site 011FC   ; OUT ($BF),A
site 0120D   ; OUT ($BF),A
site 01211   ; OUT ($BF),A
site 01218   ; OUT ($BF),A
site 0121C   ; OUT ($BF),A
site 01220   ; OUT ($BF),A
site 01224   ; OUT ($BF),A
site 012C4   ; OUT ($BF),A
site 012C8   ; OUT ($BF),A
site 012D2   ; OUT ($BF),A
site 012D6   ; OUT ($BF),A
site 012E3   ; OUT ($BF),A
site 012E7   ; OUT ($BF),A
site 012EB   ; OUT ($BF),A
site 012EF   ; OUT ($BF),A
site 012FB   ; OUT ($BF),A
site 01301   ; OUT ($BF),A
site 01314   ; OUT ($BF),A
site 01318   ; OUT ($BF),A
site 0131C   ; OUT ($BF),A
site 01320   ; OUT ($BF),A
site 0132C   ; OUT ($BF),A
site 01330   ; OUT ($BF),A
site 01344   ; OUT ($BF),A
site 01348   ; OUT ($BF),A
site 0134C   ; OUT ($BF),A
site 01350   ; OUT ($BF),A
site 0135C   ; OUT ($BF),A
site 01360   ; OUT ($BF),A
site 0138B   ; OUT ($BF),A
site 0138F   ; OUT ($BF),A
site 01399   ; OUT ($BF),A
site 0139D   ; OUT ($BF),A
site 013AA   ; OUT ($BF),A
site 013AE   ; OUT ($BF),A
site 013B2   ; OUT ($BF),A
site 013B6   ; OUT ($BF),A
site 013BF   ; OUT ($BF),A
site 013C3   ; OUT ($BF),A
site 013D3   ; OUT ($BF),A
site 013D7   ; OUT ($BF),A
site 013DB   ; OUT ($BF),A
site 013DF   ; OUT ($BF),A
site 013EB   ; OUT ($BF),A
site 013EF   ; OUT ($BF),A
site 013FC   ; OUT ($BF),A
site 01400   ; OUT ($BF),A
site 0140A   ; OUT ($BF),A
site 0140E   ; OUT ($BF),A
site 0144E   ; OUT ($BF),A
site 01452   ; OUT ($BF),A
site 0145E   ; OUT ($BF),A
site 01462   ; OUT ($BF),A
site 01471   ; OUT ($BF),A
site 01475   ; OUT ($BF),A
site 0147F   ; OUT ($BF),A
site 01483   ; OUT ($BF),A
site 01487   ; OUT ($BF),A
site 0148B   ; OUT ($BF),A
site 014BB   ; OUT ($BF),A
site 014BF   ; OUT ($BF),A
site 014C6   ; OUT ($BF),A
site 014CA   ; OUT ($BF),A
site 014D4   ; OUT ($BF),A
site 014D8   ; OUT ($BF),A
site 014F9   ; OUT ($BF),A
site 014FD   ; OUT ($BF),A
site 01507   ; OUT ($BF),A
site 0150B   ; OUT ($BF),A
site 01533   ; OUT ($BF),A
site 01537   ; OUT ($BF),A
site 0154F   ; OUT ($BF),A
site 01553   ; OUT ($BF),A
site 015CF   ; IN A,($BF)
site 015D9   ; OUT ($BF),A
site 015DD   ; OUT ($BF),A
site 015E7   ; OUT ($BF),A
site 015EB   ; OUT ($BF),A
site 015EF   ; OUT ($BF),A
site 015F3   ; OUT ($BF),A
site 015FF   ; OUT ($BF),A
site 01603   ; OUT ($BF),A
site 0162B   ; OUT ($BF),A
site 0162F   ; OUT ($BF),A
site 01639   ; OUT ($BF),A
site 0163D   ; OUT ($BF),A
site 0164C   ; OUT ($BF),A
site 01650   ; OUT ($BF),A
site 0165A   ; OUT ($BF),A
site 0165E   ; OUT ($BF),A
site 01662   ; OUT ($BF),A
site 01666   ; OUT ($BF),A
site 01688   ; OUT ($BF),A
site 0168C   ; OUT ($BF),A
site 01690   ; OUT ($BF),A
site 01694   ; OUT ($BF),A
site 016AE   ; IN A,($BF)
site 016B8   ; OUT ($BF),A
site 016BC   ; OUT ($BF),A
site 016C6   ; OUT ($BF),A
site 016CA   ; OUT ($BF),A
site 016CE   ; OUT ($BF),A
site 016D2   ; OUT ($BF),A
site 016DE   ; OUT ($BF),A
site 016E2   ; OUT ($BF),A
site 01704   ; OUT ($BF),A
site 01708   ; OUT ($BF),A
site 01712   ; OUT ($BF),A
site 01716   ; OUT ($BF),A
site 01725   ; OUT ($BF),A
site 01729   ; OUT ($BF),A
site 01733   ; OUT ($BF),A
site 01737   ; OUT ($BF),A
site 0173B   ; OUT ($BF),A
site 0173F   ; OUT ($BF),A
site 01756   ; OUT ($BF),A
site 0175A   ; OUT ($BF),A
site 01764   ; OUT ($BF),A
site 01768   ; OUT ($BF),A
site 0176C   ; OUT ($BF),A
site 01770   ; OUT ($BF),A
site 01787   ; OUT ($BF),A
site 0178B   ; OUT ($BF),A
site 0178F   ; OUT ($BF),A
site 01793   ; OUT ($BF),A
site 017A8   ; OUT ($BF),A
site 017AC   ; OUT ($BF),A
site 017B6   ; OUT ($BF),A
site 017BA   ; OUT ($BF),A
site 017E9   ; OUT ($BF),A
site 017ED   ; OUT ($BF),A
site 017F7   ; OUT ($BF),A
site 017FB   ; OUT ($BF),A
site 01803   ; OUT ($BF),A
site 01807   ; OUT ($BF),A
site 01811   ; OUT ($BF),A
site 01815   ; OUT ($BF),A
site 0181A   ; OUT ($BF),A
site 0181E   ; OUT ($BF),A
site 0182C   ; OUT ($BF),A
site 01830   ; OUT ($BF),A
site 01834   ; OUT ($BF),A
site 01838   ; OUT ($BF),A
site 0183E   ; IN A,($BF)
site 01846   ; OUT ($BF),A
site 0184A   ; OUT ($BF),A
site 01854   ; OUT ($BF),A
site 01858   ; OUT ($BF),A
site 01862   ; OUT ($BF),A
site 01866   ; OUT ($BF),A
site 018B7   ; OUT ($BF),A
site 018BB   ; OUT ($BF),A
site 018C4   ; OUT ($BF),A
site 018C8   ; OUT ($BF),A
site 018D2   ; OUT ($BF),A
site 018D6   ; OUT ($BF),A
site 018DD   ; OUT ($BF),A
site 018E1   ; OUT ($BF),A
site 018EB   ; OUT ($BF),A
site 018EF   ; OUT ($BF),A
site 01902   ; OUT ($BF),A
site 01906   ; OUT ($BF),A
site 0190B   ; OUT ($BF),A
site 0190F   ; OUT ($BF),A
site 0191C   ; OUT ($BF),A
site 01920   ; OUT ($BF),A
site 01936   ; OUT ($BF),A
site 0193A   ; OUT ($BF),A
site 01944   ; OUT ($BF),A
site 01948   ; OUT ($BF),A
site 01955   ; OUT ($BF),A
site 01959   ; OUT ($BF),A
site 01991   ; OUT ($BF),A
site 01995   ; OUT ($BF),A
site 0199C   ; OUT ($BF),A
site 019A0   ; OUT ($BF),A
site 019C0   ; OUT ($BF),A
site 019C4   ; OUT ($BF),A
site 019CE   ; OUT ($BF),A
site 019D2   ; OUT ($BF),A
site 019D9   ; OUT ($BF),A
site 019DD   ; OUT ($BF),A
site 019EF   ; OUT ($BF),A
site 019F3   ; OUT ($BF),A
site 01A0A   ; OUT ($BF),A
site 01A0E   ; OUT ($BF),A
site 01A15   ; OUT ($BF),A
site 01A19   ; OUT ($BF),A
site 01A4C   ; IN A,($BF)
site 01A59   ; OUT ($BF),A
site 01A5D   ; OUT ($BF),A
site 01A77   ; OUT ($BF),A
site 01A7B   ; OUT ($BF),A
site 01A84   ; OUT ($BF),A
site 01A88   ; OUT ($BF),A
site 01A92   ; OUT ($BF),A
site 01A96   ; OUT ($BF),A
site 01A9F   ; OUT ($BF),A
site 01AA3   ; OUT ($BF),A
site 01AAD   ; OUT ($BF),A
site 01AB1   ; OUT ($BF),A
site 01ABB   ; OUT ($BF),A
site 01ABF   ; OUT ($BF),A
site 01AD1   ; OUT ($BF),A
site 01AD6   ; OUT ($BF),A
site 01ADC   ; OUT ($BF),A
site 01AE9   ; OUT ($BF),A
site 01AEE   ; OUT ($BF),A
site 01AF3   ; OUT ($BF),A
site 01AFD   ; OUT ($BE),A
site 01B03   ; IN A,($BE)
site 01B0E   ; OUT ($BE),A
site 01B12   ; IN A,($BE)
site 01B20   ; OUT ($BE),A
site 01B25   ; OUT ($BE),A
site 01B33   ; OUT ($BE),A
site 01B51   ; OUT ($BE),A
site 01B56   ; OUT ($BE),A
site 01B85   ; OUT ($BE),A
site 01B8C   ; OUT ($BE),A
site 01BBF   ; IN A,($DC)
site 01BD6   ; IN A,($DC)
site 01C04   ; IN A,($DC)
site 01D99   ; OUT ($BE),A
site 01DAA   ; OUT ($BE),A
site 030D7   ; OUT ($BF),A
site 030DC   ; OUT ($BF),A
site 030DF   ; OUTI
site 030E1   ; OUTI
site 030E3   ; OUTI
site 030E5   ; OUTI
site 030E7   ; OUTI
site 030E9   ; OUTI
site 030EB   ; OUTI
site 030ED   ; OUTI
site 030EF   ; OUTI
site 030F1   ; OUTI
site 030F3   ; OUTI
site 030F5   ; OUTI
site 030F7   ; OUTI
site 030F9   ; OUTI
site 030FB   ; OUTI
site 030FD   ; OUTI
site 030FF   ; OUTI
site 03101   ; OUTI
site 03103   ; OUTI
site 03105   ; OUTI
site 03107   ; OUTI
site 03109   ; OUTI
site 0310B   ; OUTI
site 0310D   ; OUTI
site 0310F   ; OUTI
site 03111   ; OUTI
site 03113   ; OUTI
site 03115   ; OUTI
site 03117   ; OUTI
site 03119   ; OUTI
site 0311B   ; OUTI
site 0311D   ; OUTI
site 0312E   ; OUT ($BF),A
site 03134   ; OUT ($BF),A
site 03140   ; OUT ($BF),A
site 03146   ; OUT ($BF),A
site 0315B   ; OUT ($BF),A
site 03161   ; OUT ($BF),A
site 0318E   ; OUT ($BE),A
site 03194   ; OUTI
site 03196   ; OUTI
site 03198   ; OUTI
site 0319A   ; OUTI
site 0319C   ; OUTI
site 0319E   ; OUTI
site 031A0   ; OUTI
site 031A2   ; OUTI
site 031A4   ; OUTI
site 031A6   ; OUTI
site 031A8   ; OUTI
site 031AA   ; OUTI
site 031AC   ; OUTI
site 031AE   ; OUTI
site 031B0   ; OUTI
site 031B2   ; OUTI
site 031B4   ; OUTI
site 031B6   ; OUTI
site 031B8   ; OUTI
site 031BA   ; OUTI
site 031BC   ; OUTI
site 031BE   ; OUTI
site 031C0   ; OUTI
site 031C2   ; OUTI
site 031C4   ; OUTI
site 031C6   ; OUTI
site 031C8   ; OUTI
site 031CA   ; OUTI
site 031CC   ; OUTI
site 031CE   ; OUTI
site 031D0   ; OUTI
site 031D2   ; OUTI
site 031D4   ; OUTI
site 031D6   ; OUTI
site 031D8   ; OUTI
site 031DA   ; OUTI
site 031DC   ; OUTI
site 031DE   ; OUTI
site 031E0   ; OUTI
site 031E2   ; OUTI
site 031E4   ; OUTI
site 031E6   ; OUTI
site 031E8   ; OUTI
site 031EA   ; OUTI
site 031EC   ; OUTI
site 031EE   ; OUTI
site 031F0   ; OUTI
site 031F2   ; OUTI
site 031F4   ; OUTI
site 031F6   ; OUTI
site 031F8   ; OUTI
site 031FA   ; OUTI
site 031FC   ; OUTI
site 031FE   ; OUTI
site 03200   ; OUTI
site 03202   ; OUTI
site 03204   ; OUTI
site 03206   ; OUTI
site 03208   ; OUTI
site 0320A   ; OUTI
site 0320C   ; OUTI
site 0320E   ; OUTI
site 03210   ; OUTI
site 03212   ; OUTI
site 03215   ; OUTD
site 03217   ; OUTD
site 03219   ; OUTD
site 0321B   ; OUTD
site 0321D   ; OUTD
site 0321F   ; OUTD
site 03221   ; OUTD
site 03223   ; OUTD
site 03225   ; OUTD
site 03227   ; OUTD
site 03229   ; OUTD
site 0322B   ; OUTD
site 0322D   ; OUTD
site 0322F   ; OUTD
site 03231   ; OUTD
site 03233   ; OUTD
site 03235   ; OUTD
site 03237   ; OUTD
site 03239   ; OUTD
site 0323B   ; OUTD
site 0323D   ; OUTD
site 0323F   ; OUTD
site 03241   ; OUTD
site 03243   ; OUTD
site 03245   ; OUTD
site 03247   ; OUTD
site 03249   ; OUTD
site 0324B   ; OUTD
site 0324D   ; OUTD
site 0324F   ; OUTD
site 03251   ; OUTD
site 03253   ; OUTD
site 03255   ; OUTD
site 03257   ; OUTD
site 03259   ; OUTD
site 0325B   ; OUTD
site 0325D   ; OUTD
site 0325F   ; OUTD
site 03261   ; OUTD
site 03263   ; OUTD
site 03265   ; OUTD
site 03267   ; OUTD
site 03269   ; OUTD
site 0326B   ; OUTD
site 0326D   ; OUTD
site 0326F   ; OUTD
site 03271   ; OUTD
site 03273   ; OUTD
site 03275   ; OUTD
site 03277   ; OUTD
site 03279   ; OUTD
site 0327B   ; OUTD
site 0327D   ; OUTD
site 0327F   ; OUTD
site 03281   ; OUTD
site 03283   ; OUTD
site 03285   ; OUTD
site 03287   ; OUTD
site 03289   ; OUTD
site 0328B   ; OUTD
site 0328D   ; OUTD
site 0328F   ; OUTD
site 03291   ; OUTD
site 03293   ; OUTD
site 04A1E   ; OUT ($BF),A
site 04A23   ; OUT ($BF),A
site 04A40   ; OUT ($BE),A
site 04A44   ; OUT ($BE),A
site 04A57   ; OUT ($BF),A
site 04A5C   ; OUT ($BF),A
site 04A7B   ; OUT ($BF),A
site 04A80   ; OUT ($BF),A
site 04A8E   ; OUT ($BE),A
site 04A92   ; OUT ($BE),A
site 04A9E   ; OUT ($BF),A
site 04AA3   ; OUT ($BF),A
site 04ABF   ; OUT ($BF),A
site 04AC4   ; OUT ($BF),A
site 04AD2   ; OUT ($BE),A
site 04AD6   ; OUT ($BE),A
site 04AE2   ; OUT ($BF),A
site 04AE7   ; OUT ($BF),A
site 04B07   ; OUT ($BF),A
site 04B0C   ; OUT ($BF),A
site 04B14   ; OUT ($BE),A
site 04B18   ; OUT ($BE),A
site 04B1C   ; OUT ($BE),A
site 04B20   ; OUT ($BE),A
site 04B2C   ; OUT ($BF),A
site 04B31   ; OUT ($BF),A
site 04B35   ; OUT ($BE),A
site 04B39   ; OUT ($BE),A
site 04B3D   ; OUT ($BE),A
site 04B40   ; OUT ($BE),A
site 04B55   ; OUT ($BF),A
site 04B5A   ; OUT ($BF),A
site 04B62   ; OUT ($BE),A
site 04B66   ; OUT ($BE),A
site 04B6A   ; OUT ($BE),A
site 04B6E   ; OUT ($BE),A
site 04B7A   ; OUT ($BF),A
site 04B7F   ; OUT ($BF),A
site 04B83   ; OUT ($BE),A
site 04B87   ; OUT ($BE),A
site 04B8B   ; OUT ($BE),A
site 04B8E   ; OUT ($BE),A
site 08D0F   ; OUT ($7F),A
site 08D1B   ; OUT ($7F),A
site 08D26   ; OUT ($7F),A
site 08E69   ; OUT ($7F),A
site 090A8   ; OTIR
site 0923B   ; OUT ($7F),A
site 09245   ; OUT ($7F),A
site 09262   ; OUT ($7F),A
site 092DB   ; OUT ($7F),A
site 09364   ; OUT ($7F),A
site 0943E   ; OUT ($7F),A
site 09447   ; OUT ($7F),A
site 09457   ; OUT ($7F),A
site 094BD   ; OUT ($7F),A
site 094DA   ; OUT ($7F),A
site 31585   ; OUT ($BF),A
site 3158A   ; OUT ($BF),A
site 3158F   ; OUT ($BE),A
site 6C010   ; OUT ($7F),A
site 6C014   ; OUT ($7F),A
site 6C018   ; OUT ($7F),A
site 6C01C   ; OUT ($7F),A
site 6C020   ; OUT ($7F),A
site 6C024   ; OUT ($7F),A
site 6C034   ; OUT ($7F),A
site 6C038   ; OUT ($7F),A
site 6C03C   ; OUT ($7F),A
site 6C047   ; OUT ($7F),A
site 6C04B   ; OUT ($7F),A
site 6C04F   ; OUT ($7F),A
mapst 00008   ; LD ($FFFC),A
mapst 0000D   ; LD ($FFFD),A
mapst 00011   ; LD ($FFFE),A
mapst 00015   ; LD ($FFFF),A
mapst 00ABD   ; LD ($FFFC),A
mapst 00AC2   ; LD ($FFFD),A
mapst 00AC6   ; LD ($FFFE),A
mapst 00ACA   ; LD ($FFFF),A
mapst 00AD8   ; LD ($FFFE),A
mapst 00AE0   ; LD ($FFFF),A
mapst 00AEB   ; LD ($FFFE),A
mapst 00BAA   ; LD ($FFFE),A
mapst 00BAF   ; LD ($FFFF),A
mapst 00BB8   ; LD ($FFFE),A
mapst 00BC3   ; LD ($FFFE),A
mapst 00BC9   ; LD ($FFFF),A
mapst 00F9D   ; LD ($FFFF),A
mapst 00FBB   ; LD ($FFFF),A
mapst 011B2   ; LD ($FFFF),A
mapst 01249   ; LD ($FFFF),A
mapst 01267   ; LD ($FFFF),A
mapst 01296   ; LD ($FFFF),A
mapst 0141D   ; LD ($FFFF),A
mapst 0143B   ; LD ($FFFF),A
mapst 014E5   ; LD ($FFFF),A
mapst 0151C   ; LD ($FFFF),A
mapst 0157A   ; LD ($FFFF),A
mapst 01594   ; LD ($FFFF),A
mapst 015B3   ; LD ($FFFF),A
mapst 017C7   ; LD ($FFFF),A
mapst 01887   ; LD ($FFFF),A
mapst 01977   ; LD ($FFFF),A
mapst 01BF3   ; LD ($FFFF),A
mapst 01DB5   ; LD ($FFFF),A
mapst 030AC   ; LD ($FFFF),A
mapst 030C4   ; LD ($FFFF),A
mapst 04AF9   ; LD ($FFFF),A
mapst 04B47   ; LD ($FFFF),A
mapst 05A6B   ; LD ($FFFF),A
mapst 05A91   ; LD ($FFFF),A
