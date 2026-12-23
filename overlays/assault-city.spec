# Assault City (Europe) (Joypad), CRC32 0BD8DA96, 256K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output, then decided by hand.
#
# Decisions:
# - $0010-$0037 are unused zero bytes and the game uses only RST $08, so $10 is the io
#   vector. The game has no RST $00 and no HALT.
# - The sites in bank 1 ($4D88, $4F1E-$4F2B) and bank 2 ($8086, $80DF, $81AC) come from a
#   reference I/O log; the scanner reaches them with the log.
# - The game's jump vectors at $0080-$0130 (JP to library routines) are entry points for
#   the scanner: they reach the sites at $0753, $0758 and $08C6 and the mapper stores at
#   $0609 and $0610.
name Assault City
cart 0BD8DA96
hz 50		; No-Intro region Europe
vector 10 io
asm 00001 2   ; IM 1 -> IM 2
    im 2
endasm
site 0003A   ; IN A,($BF)
site 00206   ; OUT ($BF),A
site 0020B   ; OUT ($BF),A
site 0021B   ; OUT ($BF),A
site 00220   ; OUT ($BF),A
site 00233   ; OUT ($BF),A
site 00238   ; OUT ($BF),A
site 0023E   ; OUTD
site 00249   ; OUT ($BF),A
site 0024E   ; OUT ($BF),A
site 00254   ; OUTI
site 00256   ; OUTD
site 0025D   ; OUTI
site 0025F   ; OUTI
site 00261   ; OUTI
site 00263   ; OUTI
site 00265   ; OUTI
site 00267   ; OUTI
site 00269   ; OUTI
site 0026B   ; OUTI
site 0026D   ; OUTI
site 0026F   ; OUTI
site 00271   ; OUTI
site 00273   ; OUTI
site 00275   ; OUTI
site 00277   ; OUTI
site 00279   ; OUTI
site 0027B   ; OUTI
site 0027D   ; OUTI
site 0027F   ; OUTI
site 00281   ; OUTI
site 00283   ; OUTI
site 00285   ; OUTI
site 00287   ; OUTI
site 00289   ; OUTI
site 0028B   ; OUTI
site 0028D   ; OUTI
site 0028F   ; OUTI
site 00291   ; OUTI
site 00293   ; OUTI
site 00295   ; OUTI
site 00297   ; OUTI
site 00299   ; OUTI
site 0029B   ; OUTI
site 0029D   ; OUTI
site 0029F   ; OUTI
site 002A1   ; OUTI
site 002A3   ; OUTI
site 002A5   ; OUTI
site 002A7   ; OUTI
site 002A9   ; OUTI
site 002AB   ; OUTI
site 002AD   ; OUTI
site 002AF   ; OUTI
site 002B1   ; OUTI
site 002B3   ; OUTI
site 002B5   ; OUTI
site 002B7   ; OUTI
site 002B9   ; OUTI
site 002BB   ; OUTI
site 002BD   ; OUTI
site 002BF   ; OUTI
site 002C1   ; OUTI
site 002C3   ; OUTI
site 002C5   ; OUTI
site 002C7   ; OUTI
site 002C9   ; OUTI
site 002CB   ; OUTI
site 002CD   ; OUTI
site 002CF   ; OUTI
site 002D1   ; OUTI
site 002D3   ; OUTI
site 002D5   ; OUTI
site 002D7   ; OUTI
site 002D9   ; OUTI
site 002DB   ; OUTI
site 002E5   ; OUT ($BF),A
site 002EA   ; OUT ($BF),A
otir 002F5   ; OUTI
site 00300   ; IN A,($DD)
site 0032A   ; IN A,($BF)
site 00351   ; OUT ($BF),A
site 00355   ; OUT ($BF),A
site 0035A   ; OUT ($BF),A
site 0035E   ; OUT ($BF),A
site 00361   ; IN A,($DC)
site 00387   ; OUT ($BF),A
site 0038C   ; OUT ($BF),A
site 0047B   ; IN A,($BF)
otir 00484   ; OUTI
site 00489   ; OUT ($BE),A
site 004A6   ; OUT ($3E),A
site 004A9   ; OUT ($F2),A
site 004B1   ; OUT ($3E),A
site 004B5   ; OUT ($3F),A
site 004BE   ; IN A,($BF)
site 004C0   ; IN A,($BF)
site 004CC   ; IN A,($BF)
site 006CD   ; OUT ($BF),A
site 006D0   ; OUT ($BF),A
site 006D4   ; OUT ($BF),A
site 006D9   ; OUT ($BF),A
site 006E1   ; OUT ($BE),A
site 006E6   ; OUT ($BE),A
site 006FC   ; OUTI
site 00700   ; OUT (C),A
site 00753   ; OUT ($BE),A
site 00758   ; OUT ($BE),A
site 007AE   ; OUT ($BE),A
site 007B5   ; OUT ($BE),A
otir 008AC   ; OUTI
site 008C6   ; OUT ($BE),A
site 008F4   ; OUT ($BF),A
site 008F9   ; OUT ($BF),A
site 008FC   ; OUT ($BE),A
site 00902   ; OUT ($BE),A
site 0090F   ; OUT ($BF),A
site 00914   ; OUT ($BF),A
site 00948   ; OUT ($BF),A
site 00951   ; OUT ($BF),A
site 00959   ; IN A,($BE)
site 00964   ; IN A,($BE)
site 00A1D   ; OUT ($BF),A
site 00A22   ; OUT ($BF),A
site 00A25   ; OUT ($BE),A
site 00A29   ; OUT ($BE),A
site 00C5A   ; OUT ($3F),A
site 012FA   ; IN A,($BF)
otir 01300   ; OUTI
site 01305   ; OUT ($BE),A
site 02049   ; IN A,($DC)
site 020D6   ; IN A,($DC)
site 020F9   ; IN A,($DC)
site 04D88   ; IN A,($DC)
site 04F1E   ; OUT ($BF),A
site 04F26   ; OUT ($BF),A
site 04F2B   ; IN A,($BE)
site 08086   ; IN A,($DC)
site 080DF   ; IN A,($DC)
site 081AC   ; IN A,($DC)
site 1C147   ; OUT ($F0),A
site 1C150   ; OUT ($F1),A
site 1C168   ; OUT ($7F),A
site 1C178   ; OUT (C),D
site 1C17E   ; OUT ($F1),A
site 1C19C   ; OUT ($F0),A
site 1C1AA   ; OUT ($F1),A
site 1C1D4   ; OTIR
site 1C1E2   ; OTIR
site 1C1EC   ; OUT ($F0),A
site 1C1F2   ; OUT ($F1),A
site 1C1FE   ; OUTI
site 1C204   ; OUTI
site 1C25E   ; OUT ($7F),A
site 1C262   ; OUT ($7F),A
site 1C2F7   ; OUT ($7F),A
site 1C2FB   ; OUT ($7F),A
site 1C323   ; OUT ($7F),A
site 1C327   ; OUT ($7F),A
site 1C32A   ; OUT ($7F),A
site 1C390   ; OUT ($F0),A
site 1C397   ; OUT ($F1),A
site 1C39F   ; OUT ($F0),A
site 1C3A5   ; OUT ($F1),A
site 1C48C   ; OUT ($F0),A
site 1C496   ; OUT (C),L
site 1C49F   ; OUT ($F0),A
site 1C4BA   ; OUT (C),H
site 1C4C2   ; OUT ($F0),A
site 1C4D0   ; OUT ($F1),A
site 1C4DC   ; OUT ($F0),A
site 1C4E5   ; OUT ($F1),A
site 1C6CA   ; OUT ($7F),A
site 1C71A   ; OUT ($7F),A
site 1C741   ; OUT ($7F),A
site 1C746   ; OUT ($7F),A
site 1C772   ; OUT ($F0),A
site 1C780   ; OUT ($F1),A
site 1C78E   ; OUT ($F0),A
site 1C7A2   ; OUT ($F0),A
site 1C836   ; OUTI
site 1C838   ; OUTI
site 1C83A   ; OUTI
site 1C83C   ; OUTI
site 1C83E   ; OUTI
site 1C840   ; OUTI
site 1C842   ; OUTI
site 1C844   ; OUTI
site 1C846   ; OUTI
site 1C848   ; OUTI
site 1C84A   ; OUTI
site 1C854   ; OUT (C),D
site 1C85A   ; OUT ($F1),A
site 1C899   ; OUT ($7F),A
site 1C8EF   ; OUT ($7F),A
site 1C92E   ; OUT ($7F),A
site 1C981   ; OUT ($7F),A
site 1C9A1   ; OUT ($7F),A
site 1C9ED   ; OUT ($7F),A
site 1C9F7   ; OUT ($7F),A
site 1CA3F   ; OUT ($7F),A
mapst 00342   ; LD ($FFFF),A
mapst 003AC   ; LD ($FFFF),A
mapst 003B3   ; LD ($FFFF),A
mapst 003CD   ; LD ($FFFF),A
mapst 003D4   ; LD ($FFFF),A
mapldk 003F6   # LD HL,$FFFC; LD (HL),$00
maphl 003FC   # LD (HL),$00, HL = $FFFD
maphl 003FF   # LD (HL),$01, HL = $FFFE
maphl 00402   # LD (HL),$02, HL = $FFFF
mapst 0049E   ; LD ($FFFF),A
mapst 005E1   ; LD ($FFFF),A
mapst 005E8   ; LD ($FFFF),A
mapst 00609   ; LD ($FFFF),A
mapst 00610   ; LD ($FFFF),A
mapst 00631   ; LD ($FFFF),A
mapst 00638   ; LD ($FFFF),A
mapst 00855   ; LD ($FFFF),A
mapst 0085C   ; LD ($FFFF),A
mapst 00CED   ; LD ($FFFF),A
mapst 00CF4   ; LD ($FFFF),A
mapst 00D0F   ; LD ($FFFF),A
mapst 00D16   ; LD ($FFFF),A
mapst 00D4E   ; LD ($FFFF),A
mapst 00D55   ; LD ($FFFF),A
mapst 00D6E   ; LD ($FFFF),A
mapst 00D75   ; LD ($FFFF),A
mapst 00E88   ; LD ($FFFF),A
mapst 00E8F   ; LD ($FFFF),A
mapst 010D7   ; LD ($FFFF),A
mapst 010DE   ; LD ($FFFF),A
mapst 0119A   ; LD ($FFFF),A
mapst 011A1   ; LD ($FFFF),A
mapst 013AA   ; LD ($FFFF),A
mapst 013B1   ; LD ($FFFF),A
mapst 013BC   ; LD ($FFFF),A
mapst 013C3   ; LD ($FFFF),A
mapst 013CE   ; LD ($FFFF),A
mapst 013D5   ; LD ($FFFF),A
mapst 013E0   ; LD ($FFFF),A
mapst 013E7   ; LD ($FFFF),A
mapst 01412   ; LD ($FFFF),A
mapst 01419   ; LD ($FFFF),A
mapst 01424   ; LD ($FFFF),A
mapst 0142B   ; LD ($FFFF),A
mapst 01436   ; LD ($FFFF),A
mapst 0143D   ; LD ($FFFF),A
mapst 01448   ; LD ($FFFF),A
mapst 0144F   ; LD ($FFFF),A
mapst 01463   ; LD ($FFFF),A
mapst 0146A   ; LD ($FFFF),A
mapst 01474   ; LD ($FFFF),A
mapst 0147B   ; LD ($FFFF),A
mapst 01485   ; LD ($FFFF),A
mapst 0148C   ; LD ($FFFF),A
mapst 01496   ; LD ($FFFF),A
mapst 0149D   ; LD ($FFFF),A

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Assault City (Joypad) (Europe).cht, "Infinite Energy [Switch Off A The End of The Level]"
# (also in the Light Phaser file): RAM $C0D9 is the life, 10 at full; held at 10 a hit costs
# nothing
poke "Infinite energy"
ar 00C0-D90A
endpoke
