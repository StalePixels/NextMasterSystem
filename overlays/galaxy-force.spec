# Galaxy Force (USA), CRC32 6C827520, 512K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
# Drafted by tools/mkspec.py from sitescan output with a reference I/O log.
# Decisions:
# - $2B62 (the frame's VDP work in play) writes the sprite table through the OUTI chain
#   $1F5E-$265E, then sets the VDP address to $2D80, maps bank 9 into slot 2 and jumps
#   with JP (IX) into the unrolled run $265F-$2A5F (three OUTI and OUT (C),A with A = 0, 128
#   times, ending in RET). IX ($C029) is the start of the last N tiles of the run, a multiple
#   of 64 bytes before $2A5F, and HL ($C027) the source. The jump is replaced with a far call
#   to page 0, which expands the 3-plane rows and writes them with one jt_vwrite. The run is
#   entered nowhere else, so it has no site lines (verdict known).
# - The cave at $0040 (unused $FF bytes) wraps the frame handler's CALL $01C1 ($015F).
# - The game's VDP library routines at $1E23, $1E2F, $1E5C, $1E9F, $1EC1 and $1F0E are
#   reached by no scanned path; their I/O sites are patched all the same.
# - The byte scan rows in banks 3, 5, 7, 8, 13, 16 and 21 are data: the game runs code only
#   in banks 0-2, and every jump or call into slot 2 maps bank 2 (verdict false).
# - Step rate: page 0 holds play steps at the Master System's rate (gf_start, gf_ready),
#   with the logic's waits for frame state 7 at $2F13 left out of its time (cave at $004C).
# - The frame handler's tile uploads ($2CD0, $2CE5, $2D0A) and the name table write ($31A2)
#   are page entries that write only what differs from the VRAM copy, each tile run in one
#   jt_vwrite, so states 5 to 7 end within their frames and the once-a-frame work never
#   shows half of a write. The name table comes from a copy made at $1040, where the step's
#   frame states start: late in its next step the logic writes into the table shown.
# - State 5's sprite table, ship tiles and palette ($0FC7: CALL $2B62, CALL $31BD) are page
#   entry s5. On the Next the palette shows at once and the sprites only in the once-a-frame
#   work, which converts tiles and draws the sprites in up to 50 lines from line 224, so the
#   game's own order showed the ship half in its old pose and split the hit flashes in the
#   top lines of the next picture. $1040 copies the sprite table and the palette and writes
#   and converts the ship's tiles; s5 writes the palette entries that changed and the
#   sprite table, and runs the work at once with a V counter read in the blank.
name Galaxy Force
cart 6C827520
vector 18 io
asm 00001 2   ; IM 1 -> IM 2
    im 2
endasm
hz 60		; No-Intro region USA
asm 02B8C 10         ; LD HL,($C027) : LD IX,($C029) : XOR A : JP (IX): N tiles into the run to $2A5F
    rst $18
    db far_io, pg_ship, ent_ship
    ret
endasm
asm 0015F 3          ; CALL $01C1: the frame handler's state routine, timed through the cave
    call $0040
endasm
asm 00040 12         ; unused $FF bytes: the logic's time stops, CALL $01C1, the time goes on
    rst $18
    db far_io, pg_gf_in, ent_gf_in
    call $01C1
    rst $18
    db far_io, pg_gf_irq, ent_gf_irq
    ret
endasm
asm 01013 6          ; LD A,($C017) : LD HL,$10BF: a play step's logic starts
    rst $18
    db far_io, pg_gf_start, ent_gf_start
    nop
    nop
endasm
asm 01040 5          ; LD A,$05 : LD ($C002),A: the step's frame states start
    rst $18
    db far_io, pg_ntcp, ent_ntcp
    nop
endasm
asm 00FC7 6          ; CALL $2B62 : CALL $31BD: state 5's sprite table, ship tiles and palette
    rst $18
    db far_io, pg_s5, ent_s5
    nop
    nop
endasm
asm 031A2 27         ; LD C,$BE, the VDP address $3800 and the OUTI chain and loops to $31BC: 1536 name table bytes
    rst $18
    db far_io, pg_nt, ent_nt
    ret
endasm
asm 02CD0 21         ; LD HL,$D100 : LD BC,$80BE and the OUTI loops to $2CE4: 1664 tile bytes
    rst $18
    db far_io, pg_tl1, ent_tl1
    ret
endasm
asm 02CE5 5          ; OUTI : JP NZ,$2CE5, entered by $2D12 with B = 0: 1024 tile bytes from HL
    rst $18
    db far_io, pg_tl2, ent_tl2
    ret
endasm
asm 02D0A 8          ; LD HL,$D780 : LD C,$BE : JP $205E: 768 tile bytes through the OUTI chain
    rst $18
    db far_io, pg_tl3, ent_tl3
    ret
endasm
asm 02F13 10         ; LD A,($C002) : CP 9 : RET Z : CP 7 : JR C,$2F13: the logic waits for state 7
    jp $004C
endasm
asm 0004C 25         ; unused $FF bytes: the wait for state 7, outside the logic's time
    rst $18
    db far_io, pg_gf_ws, ent_gf_ws
1:  ld a,($C002)
    cp 9
    jr z,2f
    cp 7
    jr c,1b
2:  rst $18
    db far_io, pg_gf_we, ent_gf_we
    cp 9                  ; state 9: the game's RET Z
    ret z
    jp $2F1D
endasm
asm 0101C 10         ; the wait for state 8 ($C002), also held at the Master System's rate
    rst $18
    db far_io, pg_gf_ready, ent_gf_ready
    ret c                 ; state 9, as the game's RET Z
    jr nz,$101C
    nop
    nop
    nop
endasm
site 00011   ; OUT ($BF),A
site 00014   ; OUT ($BF),A
site 00150   ; IN A,($BF)
site 00152   ; IN A,($DD)
site 00550   ; OTIR
site 006D3   ; OUT ($BF),A
site 006D7   ; OUT ($BF),A
site 006E3   ; OUT ($BF),A
site 006E7   ; OUT ($BF),A
site 00B04   ; OUT ($BF),A
site 00B08   ; OUT ($BF),A
site 00E1B   ; OUT ($BE),A
site 00E34   ; OUT (C),B
site 00E36   ; OUT (C),A
site 00E38   ; OUT (C),D
site 00E3A   ; OUT (C),A
site 00E3C   ; OUT (C),E
site 00E3E   ; OUT (C),A
site 00EBC   ; OUT ($BE),A
site 00EC0   ; OUT ($BE),A
site 0137D   ; OUT ($BE),A
site 01380   ; OUT ($BE),A
site 01427   ; OUT ($BE),A
site 0142A   ; OUT ($BE),A
site 01430   ; OUT ($BE),A
site 01433   ; OUT ($BE),A
site 01437   ; OUT ($BE),A
site 0143A   ; OUT ($BE),A
site 014DC   ; OUT ($BE),A
site 014E0   ; OUT ($BE),A
site 014E9   ; OUT ($BE),A
site 014EB   ; OUT ($BE),A
site 01521   ; OUT ($BE),A
site 01524   ; OUT ($BE),A
site 01531   ; OUT ($BE),A
site 01534   ; OUT ($BE),A
site 01539   ; OUT ($BE),A
site 0153C   ; OUT ($BE),A
site 0154F   ; OUT ($BE),A
site 0182F   ; OUT ($BF),A
site 01833   ; OUT ($BF),A
site 0183F   ; OUT ($BF),A
site 01843   ; OUT ($BF),A
site 01A59   ; OUT ($BF),A
site 01A5D   ; OUT ($BF),A
site 01A69   ; OUT ($BF),A
site 01A6D   ; OUT ($BF),A
site 01CF1   ; OUT ($3F),A
site 01CF3   ; IN A,($DD)
site 01CFD   ; OUT ($3F),A
site 01CFF   ; IN A,($DD)
site 01D08   ; OUT ($3F),A
site 01D37   ; OUT ($3E),A
site 01D3F   ; OUT ($F2),A
site 01D42   ; IN A,($F2)
site 01D54   ; OUT ($F2),A
site 01D5C   ; OUT ($3E),A
site 01D6F   ; IN A,($DC)
site 01DD1   ; OTIR
site 01E16   ; OUT ($BE),A
site 01E1B   ; OUT ($BE),A
site 01E26   ; IN A,($BE)    VDP library: read a word ($1E23)
site 01E2B   ; IN A,($BE)
site 01E32   ; OUT ($BE),A   write a word ($1E2F)
site 01E39   ; OUT ($BE),A
site 01E5D   ; IN A,($BE)    read a block ($1E5C)
site 01EB2   ; OUT (C),D     expand a 1-bit tile ($1E9F)
site 01ECC   ; OUT ($BE),A   fill a tile ($1EC1)
site 01F1D   ; OUT ($BE),A   planar RLE, second form ($1F0E)
site 01E3E   ; OUT ($BE),A
site 01E49   ; OUT ($BE),A
site 01E50   ; OUT ($BE),A
site 01E6E   ; OUTI
site 01E75   ; OUT (C),A
site 01E8B   ; OUTI
site 01EEE   ; OUT ($BE),A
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
site 01FC4   ; OUTI
site 01FC6   ; OUTI
site 01FC8   ; OUTI
site 01FCA   ; OUTI
site 01FCC   ; OUTI
site 01FCE   ; OUTI
site 01FD0   ; OUTI
site 01FD2   ; OUTI
site 01FD4   ; OUTI
site 01FD6   ; OUTI
site 01FD8   ; OUTI
site 01FDA   ; OUTI
site 01FDC   ; OUTI
site 01FDE   ; OUTI
site 01FE0   ; OUTI
site 01FE2   ; OUTI
site 01FE4   ; OUTI
site 01FE6   ; OUTI
site 01FE8   ; OUTI
site 01FEA   ; OUTI
site 01FEC   ; OUTI
site 01FEE   ; OUTI
site 01FF0   ; OUTI
site 01FF2   ; OUTI
site 01FF4   ; OUTI
site 01FF6   ; OUTI
site 01FF8   ; OUTI
site 01FFA   ; OUTI
site 01FFC   ; OUTI
site 01FFE   ; OUTI
site 02000   ; OUTI
site 02002   ; OUTI
site 02004   ; OUTI
site 02006   ; OUTI
site 02008   ; OUTI
site 0200A   ; OUTI
site 0200C   ; OUTI
site 0200E   ; OUTI
site 02010   ; OUTI
site 02012   ; OUTI
site 02014   ; OUTI
site 02016   ; OUTI
site 02018   ; OUTI
site 0201A   ; OUTI
site 0201C   ; OUTI
site 0201E   ; OUTI
site 02020   ; OUTI
site 02022   ; OUTI
site 02024   ; OUTI
site 02026   ; OUTI
site 02028   ; OUTI
site 0202A   ; OUTI
site 0202C   ; OUTI
site 0202E   ; OUTI
site 02030   ; OUTI
site 02032   ; OUTI
site 02034   ; OUTI
site 02036   ; OUTI
site 02038   ; OUTI
site 0203A   ; OUTI
site 0203C   ; OUTI
site 0203E   ; OUTI
site 02040   ; OUTI
site 02042   ; OUTI
site 02044   ; OUTI
site 02046   ; OUTI
site 02048   ; OUTI
site 0204A   ; OUTI
site 0204C   ; OUTI
site 0204E   ; OUTI
site 02050   ; OUTI
site 02052   ; OUTI
site 02054   ; OUTI
site 02056   ; OUTI
site 02058   ; OUTI
site 0205A   ; OUTI
site 0205C   ; OUTI
site 0205E   ; OUTI
site 02060   ; OUTI
site 02062   ; OUTI
site 02064   ; OUTI
site 02066   ; OUTI
site 02068   ; OUTI
site 0206A   ; OUTI
site 0206C   ; OUTI
site 0206E   ; OUTI
site 02070   ; OUTI
site 02072   ; OUTI
site 02074   ; OUTI
site 02076   ; OUTI
site 02078   ; OUTI
site 0207A   ; OUTI
site 0207C   ; OUTI
site 0207E   ; OUTI
site 02080   ; OUTI
site 02082   ; OUTI
site 02084   ; OUTI
site 02086   ; OUTI
site 02088   ; OUTI
site 0208A   ; OUTI
site 0208C   ; OUTI
site 0208E   ; OUTI
site 02090   ; OUTI
site 02092   ; OUTI
site 02094   ; OUTI
site 02096   ; OUTI
site 02098   ; OUTI
site 0209A   ; OUTI
site 0209C   ; OUTI
site 0209E   ; OUTI
site 020A0   ; OUTI
site 020A2   ; OUTI
site 020A4   ; OUTI
site 020A6   ; OUTI
site 020A8   ; OUTI
site 020AA   ; OUTI
site 020AC   ; OUTI
site 020AE   ; OUTI
site 020B0   ; OUTI
site 020B2   ; OUTI
site 020B4   ; OUTI
site 020B6   ; OUTI
site 020B8   ; OUTI
site 020BA   ; OUTI
site 020BC   ; OUTI
site 020BE   ; OUTI
site 020C0   ; OUTI
site 020C2   ; OUTI
site 020C4   ; OUTI
site 020C6   ; OUTI
site 020C8   ; OUTI
site 020CA   ; OUTI
site 020CC   ; OUTI
site 020CE   ; OUTI
site 020D0   ; OUTI
site 020D2   ; OUTI
site 020D4   ; OUTI
site 020D6   ; OUTI
site 020D8   ; OUTI
site 020DA   ; OUTI
site 020DC   ; OUTI
site 020DE   ; OUTI
site 020E0   ; OUTI
site 020E2   ; OUTI
site 020E4   ; OUTI
site 020E6   ; OUTI
site 020E8   ; OUTI
site 020EA   ; OUTI
site 020EC   ; OUTI
site 020EE   ; OUTI
site 020F0   ; OUTI
site 020F2   ; OUTI
site 020F4   ; OUTI
site 020F6   ; OUTI
site 020F8   ; OUTI
site 020FA   ; OUTI
site 020FC   ; OUTI
site 020FE   ; OUTI
site 02100   ; OUTI
site 02102   ; OUTI
site 02104   ; OUTI
site 02106   ; OUTI
site 02108   ; OUTI
site 0210A   ; OUTI
site 0210C   ; OUTI
site 0210E   ; OUTI
site 02110   ; OUTI
site 02112   ; OUTI
site 02114   ; OUTI
site 02116   ; OUTI
site 02118   ; OUTI
site 0211A   ; OUTI
site 0211C   ; OUTI
site 0211E   ; OUTI
site 02120   ; OUTI
site 02122   ; OUTI
site 02124   ; OUTI
site 02126   ; OUTI
site 02128   ; OUTI
site 0212A   ; OUTI
site 0212C   ; OUTI
site 0212E   ; OUTI
site 02130   ; OUTI
site 02132   ; OUTI
site 02134   ; OUTI
site 02136   ; OUTI
site 02138   ; OUTI
site 0213A   ; OUTI
site 0213C   ; OUTI
site 0213E   ; OUTI
site 02140   ; OUTI
site 02142   ; OUTI
site 02144   ; OUTI
site 02146   ; OUTI
site 02148   ; OUTI
site 0214A   ; OUTI
site 0214C   ; OUTI
site 0214E   ; OUTI
site 02150   ; OUTI
site 02152   ; OUTI
site 02154   ; OUTI
site 02156   ; OUTI
site 02158   ; OUTI
site 0215A   ; OUTI
site 0215C   ; OUTI
site 0215E   ; OUTI
site 02160   ; OUTI
site 02162   ; OUTI
site 02164   ; OUTI
site 02166   ; OUTI
site 02168   ; OUTI
site 0216A   ; OUTI
site 0216C   ; OUTI
site 0216E   ; OUTI
site 02170   ; OUTI
site 02172   ; OUTI
site 02174   ; OUTI
site 02176   ; OUTI
site 02178   ; OUTI
site 0217A   ; OUTI
site 0217C   ; OUTI
site 0217E   ; OUTI
site 02180   ; OUTI
site 02182   ; OUTI
site 02184   ; OUTI
site 02186   ; OUTI
site 02188   ; OUTI
site 0218A   ; OUTI
site 0218C   ; OUTI
site 0218E   ; OUTI
site 02190   ; OUTI
site 02192   ; OUTI
site 02194   ; OUTI
site 02196   ; OUTI
site 02198   ; OUTI
site 0219A   ; OUTI
site 0219C   ; OUTI
site 0219E   ; OUTI
site 021A0   ; OUTI
site 021A2   ; OUTI
site 021A4   ; OUTI
site 021A6   ; OUTI
site 021A8   ; OUTI
site 021AA   ; OUTI
site 021AC   ; OUTI
site 021AE   ; OUTI
site 021B0   ; OUTI
site 021B2   ; OUTI
site 021B4   ; OUTI
site 021B6   ; OUTI
site 021B8   ; OUTI
site 021BA   ; OUTI
site 021BC   ; OUTI
site 021BE   ; OUTI
site 021C0   ; OUTI
site 021C2   ; OUTI
site 021C4   ; OUTI
site 021C6   ; OUTI
site 021C8   ; OUTI
site 021CA   ; OUTI
site 021CC   ; OUTI
site 021CE   ; OUTI
site 021D0   ; OUTI
site 021D2   ; OUTI
site 021D4   ; OUTI
site 021D6   ; OUTI
site 021D8   ; OUTI
site 021DA   ; OUTI
site 021DC   ; OUTI
site 021DE   ; OUTI
site 021E0   ; OUTI
site 021E2   ; OUTI
site 021E4   ; OUTI
site 021E6   ; OUTI
site 021E8   ; OUTI
site 021EA   ; OUTI
site 021EC   ; OUTI
site 021EE   ; OUTI
site 021F0   ; OUTI
site 021F2   ; OUTI
site 021F4   ; OUTI
site 021F6   ; OUTI
site 021F8   ; OUTI
site 021FA   ; OUTI
site 021FC   ; OUTI
site 021FE   ; OUTI
site 02200   ; OUTI
site 02202   ; OUTI
site 02204   ; OUTI
site 02206   ; OUTI
site 02208   ; OUTI
site 0220A   ; OUTI
site 0220C   ; OUTI
site 0220E   ; OUTI
site 02210   ; OUTI
site 02212   ; OUTI
site 02214   ; OUTI
site 02216   ; OUTI
site 02218   ; OUTI
site 0221A   ; OUTI
site 0221C   ; OUTI
site 0221E   ; OUTI
site 02220   ; OUTI
site 02222   ; OUTI
site 02224   ; OUTI
site 02226   ; OUTI
site 02228   ; OUTI
site 0222A   ; OUTI
site 0222C   ; OUTI
site 0222E   ; OUTI
site 02230   ; OUTI
site 02232   ; OUTI
site 02234   ; OUTI
site 02236   ; OUTI
site 02238   ; OUTI
site 0223A   ; OUTI
site 0223C   ; OUTI
site 0223E   ; OUTI
site 02240   ; OUTI
site 02242   ; OUTI
site 02244   ; OUTI
site 02246   ; OUTI
site 02248   ; OUTI
site 0224A   ; OUTI
site 0224C   ; OUTI
site 0224E   ; OUTI
site 02250   ; OUTI
site 02252   ; OUTI
site 02254   ; OUTI
site 02256   ; OUTI
site 02258   ; OUTI
site 0225A   ; OUTI
site 0225C   ; OUTI
site 0225E   ; OUTI
site 02260   ; OUTI
site 02262   ; OUTI
site 02264   ; OUTI
site 02266   ; OUTI
site 02268   ; OUTI
site 0226A   ; OUTI
site 0226C   ; OUTI
site 0226E   ; OUTI
site 02270   ; OUTI
site 02272   ; OUTI
site 02274   ; OUTI
site 02276   ; OUTI
site 02278   ; OUTI
site 0227A   ; OUTI
site 0227C   ; OUTI
site 0227E   ; OUTI
site 02280   ; OUTI
site 02282   ; OUTI
site 02284   ; OUTI
site 02286   ; OUTI
site 02288   ; OUTI
site 0228A   ; OUTI
site 0228C   ; OUTI
site 0228E   ; OUTI
site 02290   ; OUTI
site 02292   ; OUTI
site 02294   ; OUTI
site 02296   ; OUTI
site 02298   ; OUTI
site 0229A   ; OUTI
site 0229C   ; OUTI
site 0229E   ; OUTI
site 022A0   ; OUTI
site 022A2   ; OUTI
site 022A4   ; OUTI
site 022A6   ; OUTI
site 022A8   ; OUTI
site 022AA   ; OUTI
site 022AC   ; OUTI
site 022AE   ; OUTI
site 022B0   ; OUTI
site 022B2   ; OUTI
site 022B4   ; OUTI
site 022B6   ; OUTI
site 022B8   ; OUTI
site 022BA   ; OUTI
site 022BC   ; OUTI
site 022BE   ; OUTI
site 022C0   ; OUTI
site 022C2   ; OUTI
site 022C4   ; OUTI
site 022C6   ; OUTI
site 022C8   ; OUTI
site 022CA   ; OUTI
site 022CC   ; OUTI
site 022CE   ; OUTI
site 022D0   ; OUTI
site 022D2   ; OUTI
site 022D4   ; OUTI
site 022D6   ; OUTI
site 022D8   ; OUTI
site 022DA   ; OUTI
site 022DC   ; OUTI
site 022DE   ; OUTI
site 022E0   ; OUTI
site 022E2   ; OUTI
site 022E4   ; OUTI
site 022E6   ; OUTI
site 022E8   ; OUTI
site 022EA   ; OUTI
site 022EC   ; OUTI
site 022EE   ; OUTI
site 022F0   ; OUTI
site 022F2   ; OUTI
site 022F4   ; OUTI
site 022F6   ; OUTI
site 022F8   ; OUTI
site 022FA   ; OUTI
site 022FC   ; OUTI
site 022FE   ; OUTI
site 02300   ; OUTI
site 02302   ; OUTI
site 02304   ; OUTI
site 02306   ; OUTI
site 02308   ; OUTI
site 0230A   ; OUTI
site 0230C   ; OUTI
site 0230E   ; OUTI
site 02310   ; OUTI
site 02312   ; OUTI
site 02314   ; OUTI
site 02316   ; OUTI
site 02318   ; OUTI
site 0231A   ; OUTI
site 0231C   ; OUTI
site 0231E   ; OUTI
site 02320   ; OUTI
site 02322   ; OUTI
site 02324   ; OUTI
site 02326   ; OUTI
site 02328   ; OUTI
site 0232A   ; OUTI
site 0232C   ; OUTI
site 0232E   ; OUTI
site 02330   ; OUTI
site 02332   ; OUTI
site 02334   ; OUTI
site 02336   ; OUTI
site 02338   ; OUTI
site 0233A   ; OUTI
site 0233C   ; OUTI
site 0233E   ; OUTI
site 02340   ; OUTI
site 02342   ; OUTI
site 02344   ; OUTI
site 02346   ; OUTI
site 02348   ; OUTI
site 0234A   ; OUTI
site 0234C   ; OUTI
site 0234E   ; OUTI
site 02350   ; OUTI
site 02352   ; OUTI
site 02354   ; OUTI
site 02356   ; OUTI
site 02358   ; OUTI
site 0235A   ; OUTI
site 0235C   ; OUTI
site 0235E   ; OUTI
site 02360   ; OUTI
site 02362   ; OUTI
site 02364   ; OUTI
site 02366   ; OUTI
site 02368   ; OUTI
site 0236A   ; OUTI
site 0236C   ; OUTI
site 0236E   ; OUTI
site 02370   ; OUTI
site 02372   ; OUTI
site 02374   ; OUTI
site 02376   ; OUTI
site 02378   ; OUTI
site 0237A   ; OUTI
site 0237C   ; OUTI
site 0237E   ; OUTI
site 02380   ; OUTI
site 02382   ; OUTI
site 02384   ; OUTI
site 02386   ; OUTI
site 02388   ; OUTI
site 0238A   ; OUTI
site 0238C   ; OUTI
site 0238E   ; OUTI
site 02390   ; OUTI
site 02392   ; OUTI
site 02394   ; OUTI
site 02396   ; OUTI
site 02398   ; OUTI
site 0239A   ; OUTI
site 0239C   ; OUTI
site 0239E   ; OUTI
site 023A0   ; OUTI
site 023A2   ; OUTI
site 023A4   ; OUTI
site 023A6   ; OUTI
site 023A8   ; OUTI
site 023AA   ; OUTI
site 023AC   ; OUTI
site 023AE   ; OUTI
site 023B0   ; OUTI
site 023B2   ; OUTI
site 023B4   ; OUTI
site 023B6   ; OUTI
site 023B8   ; OUTI
site 023BA   ; OUTI
site 023BC   ; OUTI
site 023BE   ; OUTI
site 023C0   ; OUTI
site 023C2   ; OUTI
site 023C4   ; OUTI
site 023C6   ; OUTI
site 023C8   ; OUTI
site 023CA   ; OUTI
site 023CC   ; OUTI
site 023CE   ; OUTI
site 023D0   ; OUTI
site 023D2   ; OUTI
site 023D4   ; OUTI
site 023D6   ; OUTI
site 023D8   ; OUTI
site 023DA   ; OUTI
site 023DC   ; OUTI
site 023DE   ; OUTI
site 023E0   ; OUTI
site 023E2   ; OUTI
site 023E4   ; OUTI
site 023E6   ; OUTI
site 023E8   ; OUTI
site 023EA   ; OUTI
site 023EC   ; OUTI
site 023EE   ; OUTI
site 023F0   ; OUTI
site 023F2   ; OUTI
site 023F4   ; OUTI
site 023F6   ; OUTI
site 023F8   ; OUTI
site 023FA   ; OUTI
site 023FC   ; OUTI
site 023FE   ; OUTI
site 02400   ; OUTI
site 02402   ; OUTI
site 02404   ; OUTI
site 02406   ; OUTI
site 02408   ; OUTI
site 0240A   ; OUTI
site 0240C   ; OUTI
site 0240E   ; OUTI
site 02410   ; OUTI
site 02412   ; OUTI
site 02414   ; OUTI
site 02416   ; OUTI
site 02418   ; OUTI
site 0241A   ; OUTI
site 0241C   ; OUTI
site 0241E   ; OUTI
site 02420   ; OUTI
site 02422   ; OUTI
site 02424   ; OUTI
site 02426   ; OUTI
site 02428   ; OUTI
site 0242A   ; OUTI
site 0242C   ; OUTI
site 0242E   ; OUTI
site 02430   ; OUTI
site 02432   ; OUTI
site 02434   ; OUTI
site 02436   ; OUTI
site 02438   ; OUTI
site 0243A   ; OUTI
site 0243C   ; OUTI
site 0243E   ; OUTI
site 02440   ; OUTI
site 02442   ; OUTI
site 02444   ; OUTI
site 02446   ; OUTI
site 02448   ; OUTI
site 0244A   ; OUTI
site 0244C   ; OUTI
site 0244E   ; OUTI
site 02450   ; OUTI
site 02452   ; OUTI
site 02454   ; OUTI
site 02456   ; OUTI
site 02458   ; OUTI
site 0245A   ; OUTI
site 0245C   ; OUTI
site 0245E   ; OUTI
site 02460   ; OUTI
site 02462   ; OUTI
site 02464   ; OUTI
site 02466   ; OUTI
site 02468   ; OUTI
site 0246A   ; OUTI
site 0246C   ; OUTI
site 0246E   ; OUTI
site 02470   ; OUTI
site 02472   ; OUTI
site 02474   ; OUTI
site 02476   ; OUTI
site 02478   ; OUTI
site 0247A   ; OUTI
site 0247C   ; OUTI
site 0247E   ; OUTI
site 02480   ; OUTI
site 02482   ; OUTI
site 02484   ; OUTI
site 02486   ; OUTI
site 02488   ; OUTI
site 0248A   ; OUTI
site 0248C   ; OUTI
site 0248E   ; OUTI
site 02490   ; OUTI
site 02492   ; OUTI
site 02494   ; OUTI
site 02496   ; OUTI
site 02498   ; OUTI
site 0249A   ; OUTI
site 0249C   ; OUTI
site 0249E   ; OUTI
site 024A0   ; OUTI
site 024A2   ; OUTI
site 024A4   ; OUTI
site 024A6   ; OUTI
site 024A8   ; OUTI
site 024AA   ; OUTI
site 024AC   ; OUTI
site 024AE   ; OUTI
site 024B0   ; OUTI
site 024B2   ; OUTI
site 024B4   ; OUTI
site 024B6   ; OUTI
site 024B8   ; OUTI
site 024BA   ; OUTI
site 024BC   ; OUTI
site 024BE   ; OUTI
site 024C0   ; OUTI
site 024C2   ; OUTI
site 024C4   ; OUTI
site 024C6   ; OUTI
site 024C8   ; OUTI
site 024CA   ; OUTI
site 024CC   ; OUTI
site 024CE   ; OUTI
site 024D0   ; OUTI
site 024D2   ; OUTI
site 024D4   ; OUTI
site 024D6   ; OUTI
site 024D8   ; OUTI
site 024DA   ; OUTI
site 024DC   ; OUTI
site 024DE   ; OUTI
site 024E0   ; OUTI
site 024E2   ; OUTI
site 024E4   ; OUTI
site 024E6   ; OUTI
site 024E8   ; OUTI
site 024EA   ; OUTI
site 024EC   ; OUTI
site 024EE   ; OUTI
site 024F0   ; OUTI
site 024F2   ; OUTI
site 024F4   ; OUTI
site 024F6   ; OUTI
site 024F8   ; OUTI
site 024FA   ; OUTI
site 024FC   ; OUTI
site 024FE   ; OUTI
site 02500   ; OUTI
site 02502   ; OUTI
site 02504   ; OUTI
site 02506   ; OUTI
site 02508   ; OUTI
site 0250A   ; OUTI
site 0250C   ; OUTI
site 0250E   ; OUTI
site 02510   ; OUTI
site 02512   ; OUTI
site 02514   ; OUTI
site 02516   ; OUTI
site 02518   ; OUTI
site 0251A   ; OUTI
site 0251C   ; OUTI
site 0251E   ; OUTI
site 02520   ; OUTI
site 02522   ; OUTI
site 02524   ; OUTI
site 02526   ; OUTI
site 02528   ; OUTI
site 0252A   ; OUTI
site 0252C   ; OUTI
site 0252E   ; OUTI
site 02530   ; OUTI
site 02532   ; OUTI
site 02534   ; OUTI
site 02536   ; OUTI
site 02538   ; OUTI
site 0253A   ; OUTI
site 0253C   ; OUTI
site 0253E   ; OUTI
site 02540   ; OUTI
site 02542   ; OUTI
site 02544   ; OUTI
site 02546   ; OUTI
site 02548   ; OUTI
site 0254A   ; OUTI
site 0254C   ; OUTI
site 0254E   ; OUTI
site 02550   ; OUTI
site 02552   ; OUTI
site 02554   ; OUTI
site 02556   ; OUTI
site 02558   ; OUTI
site 0255A   ; OUTI
site 0255C   ; OUTI
site 0255E   ; OUTI
site 02560   ; OUTI
site 02562   ; OUTI
site 02564   ; OUTI
site 02566   ; OUTI
site 02568   ; OUTI
site 0256A   ; OUTI
site 0256C   ; OUTI
site 0256E   ; OUTI
site 02570   ; OUTI
site 02572   ; OUTI
site 02574   ; OUTI
site 02576   ; OUTI
site 02578   ; OUTI
site 0257A   ; OUTI
site 0257C   ; OUTI
site 0257E   ; OUTI
site 02580   ; OUTI
site 02582   ; OUTI
site 02584   ; OUTI
site 02586   ; OUTI
site 02588   ; OUTI
site 0258A   ; OUTI
site 0258C   ; OUTI
site 0258E   ; OUTI
site 02590   ; OUTI
site 02592   ; OUTI
site 02594   ; OUTI
site 02596   ; OUTI
site 02598   ; OUTI
site 0259A   ; OUTI
site 0259C   ; OUTI
site 0259E   ; OUTI
site 025A0   ; OUTI
site 025A2   ; OUTI
site 025A4   ; OUTI
site 025A6   ; OUTI
site 025A8   ; OUTI
site 025AA   ; OUTI
site 025AC   ; OUTI
site 025AE   ; OUTI
site 025B0   ; OUTI
site 025B2   ; OUTI
site 025B4   ; OUTI
site 025B6   ; OUTI
site 025B8   ; OUTI
site 025BA   ; OUTI
site 025BC   ; OUTI
site 025BE   ; OUTI
site 025C0   ; OUTI
site 025C2   ; OUTI
site 025C4   ; OUTI
site 025C6   ; OUTI
site 025C8   ; OUTI
site 025CA   ; OUTI
site 025CC   ; OUTI
site 025CE   ; OUTI
site 025D0   ; OUTI
site 025D2   ; OUTI
site 025D4   ; OUTI
site 025D6   ; OUTI
site 025D8   ; OUTI
site 025DA   ; OUTI
site 025DC   ; OUTI
site 025DE   ; OUTI
site 025E0   ; OUTI
site 025E2   ; OUTI
site 025E4   ; OUTI
site 025E6   ; OUTI
site 025E8   ; OUTI
site 025EA   ; OUTI
site 025EC   ; OUTI
site 025EE   ; OUTI
site 025F0   ; OUTI
site 025F2   ; OUTI
site 025F4   ; OUTI
site 025F6   ; OUTI
site 025F8   ; OUTI
site 025FA   ; OUTI
site 025FC   ; OUTI
site 025FE   ; OUTI
site 02600   ; OUTI
site 02602   ; OUTI
site 02604   ; OUTI
site 02606   ; OUTI
site 02608   ; OUTI
site 0260A   ; OUTI
site 0260C   ; OUTI
site 0260E   ; OUTI
site 02610   ; OUTI
site 02612   ; OUTI
site 02614   ; OUTI
site 02616   ; OUTI
site 02618   ; OUTI
site 0261A   ; OUTI
site 0261C   ; OUTI
site 0261E   ; OUTI
site 02620   ; OUTI
site 02622   ; OUTI
site 02624   ; OUTI
site 02626   ; OUTI
site 02628   ; OUTI
site 0262A   ; OUTI
site 0262C   ; OUTI
site 0262E   ; OUTI
site 02630   ; OUTI
site 02632   ; OUTI
site 02634   ; OUTI
site 02636   ; OUTI
site 02638   ; OUTI
site 0263A   ; OUTI
site 0263C   ; OUTI
site 0263E   ; OUTI
site 02640   ; OUTI
site 02642   ; OUTI
site 02644   ; OUTI
site 02646   ; OUTI
site 02648   ; OUTI
site 0264A   ; OUTI
site 0264C   ; OUTI
site 0264E   ; OUTI
site 02650   ; OUTI
site 02652   ; OUTI
site 02654   ; OUTI
site 02656   ; OUTI
site 02658   ; OUTI
site 0265A   ; OUTI
site 0265C   ; OUTI
site 02B63   ; OUT ($BF),A
site 02B67   ; OUT ($BF),A
site 02B73   ; OUT ($BF),A
site 02B77   ; OUT ($BF),A
site 02B81   ; OUT ($BF),A
site 02B85   ; OUT ($BF),A
site 02CC2   ; OUT ($BF),A
site 02CCE   ; OUT ($BF),A
otir 02CEA   ; OUTI
otir 02CEF   ; OUTI
otir 02CF4   ; OUTI
site 02CFC   ; OUT ($BF),A
site 02D08   ; OUT ($BF),A
site 02D14   ; OUT ($BF),A
site 02D20   ; OUT ($BF),A
site 031BE   ; OUT ($BF),A
site 031C2   ; OUT ($BF),A
site 031E5   ; OUT ($BE),A
site 031E7   ; OUT ($BE),A
site 031E9   ; OUT ($BE),A
site 031EB   ; OUT ($BE),A
site 031ED   ; OUT ($BE),A
site 031EF   ; OUT ($BE),A
site 031F1   ; OUT ($BE),A
site 031F3   ; OUT ($BE),A
site 031F5   ; OUT ($BE),A
site 031F7   ; OUT ($BE),A
site 031F9   ; OUT ($BE),A
site 031FB   ; OUT ($BE),A
site 031FD   ; OUT ($BE),A
site 031FF   ; OUT ($BE),A
site 03201   ; OUT ($BE),A
site 03203   ; OUT ($BE),A
site 03205   ; OUT ($BE),A
site 03207   ; OUT ($BE),A
site 03209   ; OUT ($BE),A
site 0320B   ; OUT ($BE),A
site 0320D   ; OUT ($BE),A
site 0320F   ; OUT ($BE),A
site 03211   ; OUT ($BE),A
site 03213   ; OUT ($BE),A
site 03215   ; OUT ($BE),A
site 03217   ; OUT ($BE),A
site 03219   ; OUT ($BE),A
site 0321B   ; OUT ($BE),A
site 0321D   ; OUT ($BE),A
site 0321F   ; OUT ($BE),A
site 03221   ; OUT ($BE),A
site 03223   ; OUT ($BE),A
site 07421   ; OUTI
site 0814D   ; OUT ($F0),A
site 08156   ; OUT ($F1),A
site 0816E   ; OUT ($7F),A
site 0817E   ; OUT (C),D
site 08184   ; OUT ($F1),A
site 081B7   ; OTIR
site 081C5   ; OTIR
site 081CF   ; OUT ($F0),A
site 081D5   ; OUT ($F1),A
site 081E1   ; OUTI
site 081E7   ; OUTI
site 082B8   ; OUT ($7F),A
site 082BC   ; OUT ($7F),A
site 082E4   ; OUT ($7F),A
site 082E8   ; OUT ($7F),A
site 082EB   ; OUT ($7F),A
site 08351   ; OUT ($F0),A
site 08358   ; OUT ($F1),A
site 08360   ; OUT ($F0),A
site 08366   ; OUT ($F1),A
site 0845B   ; OUT ($F0),A
site 08465   ; OUT (C),L
site 0846E   ; OUT ($F0),A
site 08489   ; OUT (C),H
site 08491   ; OUT ($F0),A
site 0849F   ; OUT ($F1),A
site 084AB   ; OUT ($F0),A
site 084B4   ; OUT ($F1),A
site 08680   ; OUT ($F0),A
site 08689   ; OUT (C),A
site 0868E   ; OUT ($F0),A
site 08694   ; OUTI
site 08705   ; OUT ($7F),A
site 087CD   ; OUT ($7F),A
site 087F4   ; OUT ($7F),A
site 087F9   ; OUT ($7F),A
site 08825   ; OUT ($F0),A
site 08833   ; OUT ($F1),A
site 088C7   ; OUTI
site 088C9   ; OUTI
site 088CB   ; OUTI
site 088CD   ; OUTI
site 088CF   ; OUTI
site 088D1   ; OUTI
site 088D3   ; OUTI
site 088D5   ; OUTI
site 088D7   ; OUTI
site 088D9   ; OUTI
site 088DB   ; OUTI
site 088E5   ; OUT (C),D
site 088EB   ; OUT ($F1),A
site 0892A   ; OUT ($7F),A
site 08980   ; OUT ($7F),A
site 089BF   ; OUT ($7F),A
site 08A21   ; OUT ($7F),A
site 08A41   ; OUT ($7F),A
site 08A8D   ; OUT ($7F),A
site 08A97   ; OUT ($7F),A
site 08ADF   ; OUT ($7F),A
mapst 000B5   ; LD ($FFFF),A
mapldk 000C7   # LD HL,$FFFC; LD (HL),$80
maphl 000CD   # LD (HL),$00, HL = $FFFD
maphl 000D0   # LD (HL),$01, HL = $FFFE
maphl 000D3   # LD (HL),$02, HL = $FFFF
mapst 00167   ; LD ($FFFF),A
mapst 00191   ; LD ($FFFF),A
mapst 00493   ; LD ($FFFF),A
mapst 004C8   ; LD ($FFFF),A
mapst 00505   ; LD ($FFFF),A
mapst 0052A   ; LD ($FFFF),A
mapst 00586   ; LD ($FFFF),A
mapst 005FF   ; LD ($FFFF),A
mapst 00607   ; LD ($FFFF),A
mapst 006A6   ; LD ($FFFF),A
mapst 006C7   ; LD ($FFFF),A
mapst 006F1   ; LD ($FFFF),A
mapst 0074B   ; LD ($FFFF),A
mapst 00870   ; LD ($FFFF),A
mapst 00A6C   ; LD ($FFFF),A
mapst 00AF0   ; LD ($FFFF),A
mapst 00B0D   ; LD ($FFFF),A
mapst 00CAA   ; LD ($FFFF),A
mapst 00CDA   ; LD ($FFFF),A
mapst 00CF7   ; LD ($FFFF),A
mapst 00D4D   ; LD ($FFFF),A
mapst 00D55   ; LD ($FFFF),A
mapst 00E4A   ; LD ($FFFF),A
mapst 00F79   ; LD ($FFFF),A
mapst 00F87   ; LD ($FFFF),A
mapst 00FD2   ; LD ($FFFF),A
mapst 00FE6   ; LD ($FFFF),A
mapst 00FF7   ; LD ($FFFF),A
mapst 0100D   ; LD ($FFFF),A
mapst 010EE   ; LD ($FFFF),A
mapst 01108   ; LD ($FFFF),A
mapst 0113A   ; LD ($FFFF),A
mapst 0116C   ; LD ($FFFF),A
mapst 0119C   ; LD ($FFFF),A
mapst 011CF   ; LD ($FFFF),A
mapst 011F5   ; LD ($FFFF),A
mapst 01209   ; LD ($FFFF),A
mapst 0122C   ; LD ($FFFF),A
mapst 01246   ; LD ($FFFF),A
mapst 0126C   ; LD ($FFFF),A
mapst 01286   ; LD ($FFFF),A
mapst 012B2   ; LD ($FFFF),A
mapst 012C9   ; LD ($FFFF),A
mapst 012F3   ; LD ($FFFF),A
mapst 01301   ; LD ($FFFF),A
mapst 0139F   ; LD ($FFFF),A
mapst 015B8   ; LD ($FFFF),A
mapst 015C6   ; LD ($FFFF),A
mapst 0163B   ; LD ($FFFF),A
mapst 0171C   ; LD ($FFFF),A
mapst 0172A   ; LD ($FFFF),A
mapst 0176F   ; LD ($FFFF),A
mapst 0196E   ; LD ($FFFF),A
mapst 01997   ; LD ($FFFF),A
mapst 019A6   ; LD ($FFFF),A
mapst 019B4   ; LD ($FFFF),A
mapst 019E9   ; LD ($FFFF),A
mapst 01A77   ; LD ($FFFF),A
mapst 01A95   ; LD ($FFFF),A
mapst 01DA8   ; LD ($FFFF),A
mapst 02B89   ; LD ($FFFF),A
mapst 02D6F   ; LD ($FFFF),A
mapst 02D8F   ; LD ($FFFF),A
mapst 02F0A   ; LD ($FFFF),A
mapst 030CB   ; LD ($FFFF),A
mapst 030D4   ; LD ($FFFF),A
mapst 03178   ; LD ($FFFF),A
mapst 066DE   ; LD ($FFFF),A
mapst 06D3D   ; LD ($FFFF),A
mapst 0739B   ; LD ($FFFF),A
mapst 073A9   ; LD ($FFFF),A
mapst 073D0   ; LD ($FFFF),A
mapst 073EB   ; LD ($FFFF),A
mapst 07580   ; LD ($FFFF),A
mapst 075AD   ; LD ($FFFF),A
# CHECK indirect_unresolved at 017C0 ($17C0 bank 0): E9  JP (HL) 
# CHECK indirect_unresolved at 02B94 ($2B94 bank 0): DD E9  JP (IX) 
# CHECK indirect_unresolved at 02E06 ($2E06 bank 0): E9  JP (HL) 
# CHECK indirect_unresolved at 03463 ($3463 bank 0): CD 5E 35  CALL $355E 
# CHECK indirect_unresolved at 034C0 ($34C0 bank 0): CD 5E 35  CALL $355E 
# CHECK indirect_unresolved at 034EE ($34EE bank 0): CD 5E 35  CALL $355E 
# CHECK indirect_unresolved at 03542 ($3542 bank 0): CD 5E 35  CALL $355E 
# CHECK indirect_unresolved at 03684 ($3684 bank 0): CD 5E 35  CALL $355E 
# CHECK indirect_unresolved at 0368F ($368F bank 0): CD 5E 35  CALL $355E 
# Mapper stores found by the byte scan in bytes no path reached:
# CHECK byte scan low: mapsthl 1D094  LD ($FFFC),HL  (12 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK byte scan low: mapst 24FFD  LD ($FFFD),A  (no evidence)
# CHECK byte scan low: mapst 47524  LD ($FFFF),A  (32 bytes of valid code before it; no valid code after it)
# CHECK byte scan low: mapst 47A10  LD ($FFFF),A  (32 bytes of valid code before it; no valid code after it)
# CHECK byte scan low: mapst 75785  LD ($FFFF),A  (32 bytes of valid code before it; no valid code after it)
# CHECK medium: site 01E26  IN A,($BE)  (vdp_data; 32 bytes of valid code before it)
# CHECK medium: site 01E2B  IN A,($BE)  (vdp_data; 32 bytes of valid code before it)
# CHECK high: site 01E32  OUT ($BE),A  (vdp_data; after POP AF; 32 bytes of valid code before it)
# CHECK high: site 01E39  OUT ($BE),A  (vdp_data; after LD A,($C004); 32 bytes of valid code before it)
# CHECK high: site 01E5D  IN A,($BE)  (vdp_data; branch target from $01E64; 32 bytes of valid code before it)
# CHECK high: site 01EB2  OUT (C),D  (port in C; branch target from $01EAE; 32 bytes of valid code before it)
# CHECK high: site 01ECC  OUT ($BE),A  (vdp_data; branch target from $01EC9; 32 bytes of valid code before it)
# CHECK high: site 01F1D  OUT ($BE),A  (vdp_data; after LD A,(HL); 32 bytes of valid code before it)
# CHECK medium: site 0265F  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02661  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02663  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02665  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02667  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02669  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0266B  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0266D  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0266F  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02671  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02673  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02675  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02677  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02679  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0267B  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK high: site 0267D  OUT (C),A  (port in C; branch target from $36AF9 $36B76; 32 bytes of valid code before it)
# CHECK medium: site 0267F  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02681  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02683  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02685  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02687  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02689  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0268B  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0268D  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0268F  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02691  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK high: site 02693  OUTI  (port in C; branch target from $3479E; 32 bytes of valid code before it)
# CHECK medium: site 02695  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02697  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 02699  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0269B  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0269D  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 0269F  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026A1  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026A3  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026A5  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026A7  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026A9  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026AB  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026AD  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026AF  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026B1  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026B3  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026B5  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026B7  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK high: site 026B9  OUTI  (port in C; branch target from $1C354; 32 bytes of valid code before it)
# CHECK medium: site 026BB  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026BD  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026BF  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK high: site 026C1  OUTI  (port in C; branch target from $5EE79 $296C4; 32 bytes of valid code before it)
# CHECK medium: site 026C3  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026C5  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026C7  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026C9  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026CB  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026CD  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026CF  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026D1  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026D3  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026D5  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026D7  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK high: site 026D9  OUTI  (port in C; branch target from $723F1; 32 bytes of valid code before it)
# CHECK medium: site 026DB  OUTI  (port in C; 32 bytes of valid code before it)
# CHECK medium: site 026DD  OUT (C),A  (port in C; 32 bytes of valid code before it)
# CHECK high: site 0CF6D  IN A,($BE)  (vdp_data; branch target from $0CF6B $0CFDD; 32 bytes of valid code before it)
# CHECK high: site 0CFCD  IN A,($BE)  (vdp_data; branch target from $0CFCB; 32 bytes of valid code before it)
# CHECK low: site 0D319  IN A,($BE)  (vdp_data; 14 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 0FFFB  OUT ($F1),A  (fm_data; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 100FC  IN A,($DC)  (joypad_a; no valid code after it)
# CHECK low: site 1454C  IN A,($DC)  (joypad_a; no evidence)
# CHECK medium: site 1454E  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14550  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14552  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14554  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14556  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14558  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1455A  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 1455C  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1455E  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14560  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14562  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14564  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14566  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14568  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1456A  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1456C  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1456E  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14570  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14572  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14574  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14576  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14578  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1457A  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1457C  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1457E  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14580  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14582  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14584  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK low: site 14586  IN A,($DC)  (joypad_a; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 14588  IN A,($DC)  (joypad_a; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 1458A  IN A,($DC)  (joypad_a; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 1458C  IN A,($DC)  (joypad_a; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 1458E  IN A,($DC)  (joypad_a; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 14668  IN A,($DC)  (joypad_a; no evidence)
# CHECK medium: site 1466A  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 1466C  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1466E  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14670  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14672  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14674  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14676  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14678  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1467A  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 1467C  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1467E  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14680  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14682  IN A,($DC)  (joypad_a; 31 bytes of valid code before it)
# CHECK medium: site 14684  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14686  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14688  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1468A  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1468C  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1468E  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14690  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14692  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14694  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14696  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 14698  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1469A  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1469C  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 1469E  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 146A0  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 146A2  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 146A4  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 146A6  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 146A8  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK medium: site 146AA  IN A,($DC)  (joypad_a; 32 bytes of valid code before it)
# CHECK low: site 15FEC  OUT ($BD),A  (vdp_control; 17 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 18E1E  OTDR  (port in C; 32 bytes of valid code before it; no valid code after it)
# CHECK medium: site 1F2B7  OUT ($F0),A  (fm_address; 32 bytes of valid code before it)
# CHECK low: site 1F2D7  OUT ($F0),A  (fm_address; no valid code after it)
# CHECK high: site 213B3  IN A,($BD)  (vdp_status; branch target from $213B0; 32 bytes of valid code before it)
# CHECK low: site 220F3  IN A,($BD)  (vdp_status; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 220F7  IN A,($BD)  (vdp_status; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 222DF  IN A,($BD)  (vdp_status; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 22BEB  IN A,($BD)  (vdp_status; 14 RST or NOP opcodes around it (looks like data); 28 bytes of valid code before it)
# CHECK low: site 22BEF  IN A,($BD)  (vdp_status; 15 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 22E23  IN A,($BD)  (vdp_status; 18 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 2A96B  IN A,($7E)  (v_counter; 11 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 2EDBF  IN A,($C0)  (joypad_a; 32 bytes of valid code before it; no valid code after it)
# CHECK high: site 37698  IN H,(C)  (port in C; branch target from $376A6; 32 bytes of valid code before it)
# CHECK low: site 383B5  IN A,($DC)  (joypad_a; no valid code after it)
# CHECK low: site 38B04  IN A,($DC)  (joypad_a; no evidence)
# CHECK low: site 3A7A8  OUT ($C0),A  (no_effect; 7 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK medium: site 40993  OUT (C),E  (port in C; 11 bytes of valid code before it)
# CHECK low: site 410B7  OUT (C),C  (port in C; no valid code after it)
# CHECK low: site 455F2  OUT (C),B  (port in C; no evidence)
# CHECK low: site 4815B  IN A,($DC)  (joypad_a; no valid code after it)
# CHECK low: site 4E1FB  IN A,($DC)  (joypad_a; no valid code after it)
# CHECK low: site 4EF81  IN H,(C)  (port in C; no evidence)
# CHECK low: site 53100  IN A,($C0)  (joypad_a; 11 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 56CCB  IN A,($BD)  (vdp_status; 5 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK medium: site 56CE3  IN A,($BD)  (vdp_status; 32 bytes of valid code before it)
# CHECK medium: site 56D0C  IN A,($3F)  (unmapped_read; 20 bytes of valid code before it)
# CHECK low: site 56D2C  IN A,($BD)  (vdp_status; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 56D48  IN A,($BD)  (vdp_status; 23 bytes of valid code before it; no valid code after it)
# CHECK medium: site 56D71  IN A,($3F)  (unmapped_read; 32 bytes of valid code before it)
# CHECK low: site 58128  IN A,($DC)  (joypad_a; no valid code after it)
# CHECK low: site 5893B  OUT ($F0),A  (fm_address; 11 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 5A72B  OUT ($3F),A  (io_control; 18 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 5A877  IN A,($C0)  (joypad_a; 10 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 5A87B  IN A,($C0)  (joypad_a; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 5C1AA  IN A,($BF)  (vdp_status; 10 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 5C1C6  OUT (C),L  (port in C; 19 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 5DEB3  OUT ($3F),A  (io_control; 10 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 5DFC3  OUT ($3F),A  (io_control; 10 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 5DFDF  IN A,($3F)  (unmapped_read; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 5E7D7  IN A,($DC)  (joypad_a; no evidence)
# CHECK low: site 61ABC  IN A,($DC)  (joypad_a; no valid code after it)
# CHECK low: site 641A4  IN A,($DC)  (joypad_a; no valid code after it)
# CHECK low: site 681A8  IN A,($DC)  (joypad_a; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 6A95B  OUT ($7F),A  (psg; 6 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 6C1A6  IN A,($DC)  (joypad_a; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 6CA7B  OUT ($7F),A  (psg; 11 RST or NOP opcodes around it (looks like data); 32 bytes of valid code before it)
# CHECK low: site 6CD17  OUT ($C1),A  (no_effect; no evidence)
# CHECK low: site 71D5E  IN A,($DC)  (joypad_a; no valid code after it)
# CHECK low: site 73659  IN A,($7F)  (h_counter; 6 RST or NOP opcodes around it (looks like data); 10 bytes of valid code before it)
# CHECK low: site 7365D  IN A,($7F)  (h_counter; 7 RST or NOP opcodes around it (looks like data); 14 bytes of valid code before it)
# CHECK low: site 74DC9  OUT ($BF),A  (vdp_control; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 76C63  IN A,($BF)  (vdp_status; 32 bytes of valid code before it; no valid code after it)
# CHECK low: site 77854  OUT ($C0),A  (no_effect; no evidence)
page 0 ship gf_start gf_in gf_irq gf_ready nt tl1 tl2 tl3 ntcp gf_ws gf_we s5
; ship: replaces the loads of HL ($C027) and IX ($C029) and the jump into the unrolled run
; $265F-$2A5F at $2B8C, with the VDP address the game set. $2B62 is called only by state 5
; at $0FC7, which s5 replaces, so play does not come here; the entry keeps the run's
; contract. Keeps the interrupt state it finds and runs on a stack in this page with
; interrupts off. Returns what the run leaves: HL after the 24*N bytes, IX = the entry,
; B less 24*N, C = $BE, A = 0. Runtime internals used: vdp_addr, read as the start of the
; write; isr_n (the step rate below); for dwr (below) cur_mmu and the VRAM copy.
PSTACK  equ $3FF0
TBUF    equ $3C00             ; 512 bytes: up to 16 tiles
SATB    equ $3E00             ; 192 bytes: the sprite table that state 5 writes
PALB    equ $3EC0             ; 32 bytes: the palette that state 5 writes

ship:   ld (sv_b),bc
        ld a,i                  ; P/V = IFF2
        di
        ld a,0
        jp po,.noie
        inc a
.noie:  ld (sv_ie),a
        ld (sv_sp),sp
        ld sp,PSTACK
        push ix
        push iy
        ld de,(vdp_addr)
        call shipc
        or a
        jr z,.out
        ld c,a                  ; B less 24*N
        add a,a
        add a,c
        add a,a
        add a,a
        add a,a
        ld c,a
        ld a,(sv_b+1)
        sub c
        ld (sv_b+1),a
.out:   ld hl,(sh_hl)
        pop iy
        pop ix
        ld bc,(sv_b)
        ld c,$BE
        ld sp,(sv_sp)
        ld a,(sv_ie)
        or a
        ld a,0
        ret z
        ei
        ret

; shipc: the ship's tiles. ($C029) is the entry into the unrolled run: N = ($2A5F - entry)
; / 64 tiles, each 8 rows of 3 bytes from ($C027) and a 0 byte, for VRAM from DE. Writes
; only the tiles that differ from the VRAM copy, in one jt_vwrite from the first changed
; tile to the last (dwr), and leaves the VDP state as the game's writes of the N tiles
; would. A write of fewer than 512 bytes is followed by the first written tile again, up
; to 512 bytes in all: at the end of that write the runtime has 512 tile bytes since its
; last conversion and converts the tiles there, not in the once-a-frame work. Returns
; A = N and sh_hl = ($C027) + 24*N. Interrupts off. Changes every register.
shipc:  ld (sh_de),de
        ld hl,($C027)           ; the source and the entry the game's code loads
        ld (sh_hl),hl
        ld bc,($C029)           ; N = ($2A5F - entry) / 64
        ld a,$5F
        sub c
        ld c,a
        ld a,$2A
        sbc a,b
        ld b,a                  ; BC = $2A5F - IX
        sla c
        rl b
        sla c
        rl b                    ; B = N
        ld a,b
        ld (sv_n),a
        or a
        ret z
        ld a,h                  ; a source in $2000-$3FFF reads this page: peek it
        cp $40
        jr nc,.fast
        ld a,h
        add a,2                 ; HL + 384 below $2000 reads the game's bytes too
        cp $20
        jr c,.fast
        ld de,TBUF
        ld a,(sv_n)
        add a,a
        add a,a
        add a,a
        ld b,a                  ; 8 rows a tile
.prow:  ld c,3
.pb:    call jt_peek
        ld (de),a
        inc hl
        inc de
        dec c
        jr nz,.pb
        xor a
        ld (de),a
        inc de
        djnz .prow
        jr .wr
.fast:  ld de,TBUF
        ld a,(sv_n)
        add a,a
        add a,a
        add a,a
        ld b,a
.row:   ld a,(hl)
        ld (de),a
        inc hl
        inc de
        ld a,(hl)
        ld (de),a
        inc hl
        inc de
        ld a,(hl)
        ld (de),a
        inc hl
        inc de
        xor a
        ld (de),a
        inc de
        djnz .row
.wr:    ld (sh_hl),hl
        ld hl,0                 ; no run yet
        ld (dw_rs),hl
        ld (dw_re),hl
        ld de,(sh_de)
        ld hl,TBUF
        ld a,(sv_n)
        ld c,a                  ; N tiles, only those that differ from the VRAM copy
        ld b,0
        ld a,1                  ; the source is this page
        ld (vl_a),a
        ld a,32
        ld (dw_u),a
        ld a,255                ; one run from the first changed tile to the last: the
        ld (dw_g),a             ; once-a-frame work runs only after the last write call
        call dwr
        ld hl,(dw_re)           ; the bytes written, whole tiles
        ld de,(dw_rs)
        or a
        sbc hl,de
        jr z,.done
        ld a,h
        cp 2
        jr nc,.done             ; 512: converted at the end of the write
        ex de,hl
        ld hl,512
        or a
        sbc hl,de
        ld b,5
.div:   srl h
        rr l
        djnz .div
        ld c,l                  ; the tiles short of 512 bytes
        ld hl,(vdp_addr)        ; the VDP state that dwr left
        push hl
        ld a,(vdp_rbuf)
        push af
        ld hl,(dw_rd)           ; the first written tile again, C times
        ld a,(dw_vr+1)
        and $20
        or h
        ld d,a
        ld e,l
        ld hl,(dw_rs)
        ld b,32
        ld ix,0
        ld iy,0
        ld a,1
        call jt_vwrite
        pop af
        ld (vdp_rbuf),a
        pop hl
        ld (vdp_addr),hl
.done:  ld a,(sv_n)
        ret

; Step rate. A play step is the logic from $1013 to the wait at $101C, while the frame
; handler runs states 5 to 8 ($C002), one a frame. The step ends when the logic is done and
; the state is 8. A Master System takes 4 to 6 frames a step, set by the logic's length
; (4.56 on average in scene A); the Next runs the logic faster and would step every 4
; frames. gf_start and gf_ready time the logic in Next lines, without the frame handler's
; state routine (gf_in, gf_irq) and without the logic's waits for state 7 (gf_ws, gf_we),
; and hold the step until the frame events a Master System needs have passed since the
; last step ended. Thresholds from the reference (sg1000m3, scene A, 616 steps): 4 frames
; with logic under 102,000 Master System cycles, 5 under 160,000, else 6. On the Next's
; scale they are the lines at the same quantiles of the Next's logic over the same play
; (526 steps): 52% of steps below T4, 97% below T5. T6 is 182 lines, 218,000 Master System
; cycles on the same scale; no reference step reaches it.
T4      equ 85                  ; logic lines for 4 frames
T5      equ 139                 ; for 5
T6      equ 182                 ; for 6, and 7 above
; rd_line: HL = the Next's current line. Uses A, BC.
rd_line:
        ld bc,$243B
        ld a,$1E
        out (c),a
        inc b
        in h,(c)
        dec b
        ld a,$1F
        out (c),a
        inc b
        in l,(c)
        dec b
        ld a,$1E
        out (c),a
        inc b
        in a,(c)
        cp h
        jr nz,rd_line
        ld a,h
        and 1
        ld h,a
        ret
; seg: HL = (HL - DE) modulo the frame's lines (264 at 60 Hz, 311 at 50 Hz).
seg:    or a
        sbc hl,de
        ret nc
        ld de,(lpf)
        add hl,de
        ret
; gf_start: at $1013. Returns A = ($C017), HL = $10BF, as the game's code.
gf_start:
        ld a,i
        di
        ld (sv_sp),sp
        ld sp,PSTACK
        push af
        push bc
        push de
        ld bc,$243B
        ld a,$05
        out (c),a
        inc b
        in a,(c)
        ld hl,311
        bit 2,a
        jr z,1f
        ld hl,264
1:      ld (lpf),hl
        call rd_line
        ld (last),hl
        ld hl,0
        ld (lacc),hl
        ld a,1
        ld (active),a
        pop de
        pop bc
        pop af
        ld sp,(sv_sp)
        ld hl,$10BF
        ld a,($C017)
        ret po
        ei
        ret
; gf_in: before the frame handler's state routine, interrupts off. Keeps every register.
gf_in:  ld (sv_sp),sp
        ld sp,PSTACK
        push af
        ld a,(fw_frames)
        ld (wf0),a              ; the once-a-frame work count at the frame event
        ld a,(active)
        or a
        jr z,1f
        push bc
        push de
        push hl
        call rd_line
        ld de,(last)
        call seg
        ld de,(lacc)
        add hl,de
        ld (lacc),hl
        pop hl
        pop de
        pop bc
1:      pop af
        ld sp,(sv_sp)
        ret
; gf_irq: after the state routine, interrupts off. Keeps every register. While a step's
; logic is timed, the once-a-frame work (mostly the conversion of the tiles the states
; wrote, up to about 100,000 cycles) must not run inside the logic's time, or the hold
; counts it as logic. When the work has not run yet in this frame, gf_irq waits for its
; line (224 at 60 Hz, 248 at 50 Hz) and makes one trap, an IN A,($DD): the runtime runs a
; due work at a trap's exit (vbl_chk), here inside the handler. The logic's time starts
; after it.
gf_irq: ld (sv_sp),sp
        ld sp,PSTACK
        push af
        push bc
        push hl
        ld a,(active)
        or a
        jr z,.rd
        ld a,(fw_frames)
        ld hl,wf0
        cp (hl)
        jr nz,.rd               ; the work has run in this frame
        ld a,(lpf)
        cp 264 & 255
        ld b,224
        jr z,1f
        ld b,248
1:      call .line
        jr nz,.trap             ; already in the next picture
        ld a,l
        cp 192
        jr c,.trap
.spin:  ld a,l
        cp b
        jr nc,.trap
        call .line
        jr z,.spin
.trap:  rst $18
        db $0F                  ; IN A,($DD), port class 7
.rd:    call rd_line
        ld (last),hl
        pop hl
        pop bc
        pop af
        ld sp,(sv_sp)
        ret
; .line: HL = the Next's line, Z set when it is below 256. Keeps B.
.line:  push bc
        call rd_line
        pop bc
        ld a,h
        or a
        ret
; gf_ws, gf_we: around the logic's wait for frame state 7 at $2F13 (the cave at $004C; the
; routine is also called at $2D75, $2D96 and $66E2). The logic draws the next tiles only
; after the frame handler has uploaded the last ones (states 5 and 6). On the Master System
; the logic always gets there after state 7 and never waits (reference, 598 steps). On the
; Next it gets there sooner and waits, and that wait is not logic: gf_ws stops the logic's
; time (active 0) and gf_we starts it again. gf_ws keeps BC, DE, HL; gf_we keeps every
; register and the flags.
gf_ws:  ld a,i
        di
        ld (sv_sp),sp
        ld sp,PSTACK
        push af
        push bc
        push de
        push hl
        ld a,(active)
        or a
        jr z,1f
        call rd_line
        ld de,(last)
        call seg
        ld de,(lacc)
        add hl,de
        ld (lacc),hl
        xor a
        ld (active),a
        inc a
        ld (paused),a
1:      pop hl
        pop de
        pop bc
        pop af
        ld sp,(sv_sp)
        ret po
        ei
        ret
gf_we:  ex af,af'               ; the game's AF kept in AF'
        ld a,i
        di
        ld (sv_sp),sp
        ld sp,PSTACK
        push af
        push bc
        push de
        push hl
        ld a,(paused)
        or a
        jr z,1f
        xor a
        ld (paused),a
        inc a
        ld (active),a
        call rd_line
        ld (last),hl
1:      pop hl
        pop de
        pop bc
        pop af
        ld sp,(sv_sp)
        jp po,2f
        ex af,af'
        ei
        ret
2:      ex af,af'
        ret
; gf_ready: in the wait at $101C. The first call ends the step's logic and works out the
; frames to hold. Returns A = ($C002); carry set for state 9 (the game returns); else Z set
; when the state is 8 and the frame events since the last step ended reach the hold. Keeps
; BC, DE, HL and the interrupt state.
gf_ready:
        ld a,i
        di
        ld (sv_sp),sp
        ld sp,PSTACK
        push af
        push bc
        push de
        push hl
        ld a,(active)
        or a
        jr z,2f
        xor a
        ld (active),a
        call rd_line
        ld de,(last)
        call seg
        ld de,(lacc)
        add hl,de               ; HL = the logic's lines
        ld b,HOLD4
        ld de,T4
        call cmpl
        jr c,1f
        inc b
        ld de,T5
        call cmpl
        jr c,1f
        inc b
        ld de,T6
        call cmpl
        jr c,1f
        inc b
1:      ld a,b
        ld (need),a
2:      ld a,($C002)
        cp 9
        ld c,0                  ; 0: state 9
        jr z,.out
        cp 8
        ld c,2                  ; 2: wait
        jr nz,.out
        ld a,(s0)
        ld b,a
        ld a,(isr_n)
        sub b
        ld b,a                  ; B = frame events since the last step ended
        ld a,(need)
        dec a
        cp b
        jr nc,.out              ; need > B: wait
        ld a,(isr_n)
        ld (s0),a
        ld c,1                  ; 1: go on
.out:   ld a,c
        ld (res),a
        pop hl
        pop de
        pop bc
        pop af
        ld sp,(sv_sp)
        jp po,setf
        call setf
        ei
        ret
; setf: the flags of the result (state 9: carry; go on: Z; wait: NZ, no carry) and
; A = ($C002).
setf:   ld a,(res)
        cp 1
        ld a,($C002)
        ret
; cmpl: carry when HL < DE. Keeps HL.
cmpl:   push hl
        or a
        sbc hl,de
        pop hl
        ret
HOLD4   equ 4                   ; the frames of the shortest step
lpf:    dw 264
last:   dw 0
lacc:   dw 0
s0:     db 0
need:   db 4
active: db 0
res:    db 0
wf0:    db 0
paused: db 0

sv_b:   dw 0
sv_n:   db 0
sv_ie:  db 0
sv_sp:  dw 0

; The frame handler's tile uploads and name table write. On the Master System each state
; routine ends inside the vertical blank. Through single traps the name table write took
; more than a frame on the Next, and the once-a-frame work then showed the top of the table
; from the new step and the rest from the old one (sprites and enemies torn across their
; rows). Each entry writes its whole block with jt_vwrite, so the work cannot run in the
; middle of it. Each keeps the interrupt state it finds and runs on the page's stack with
; interrupts off. Runtime internals used: vdp_addr, read as the start of a tile upload;
; cur_mmu; the VRAM copy in pages 28-29 (SHADOW_PAGE).
NTBUF   equ $3600             ; 1536 bytes: the name table that state 7 shows
        macro NENTER
        ld (n_a),a
        ld a,i                  ; P/V = IFF2
        di
        ld a,0
        jp po,1F
        inc a
1:      ld (n_ie),a
        ld (n_sp),sp
        ld sp,PSTACK
        push ix
        push iy
        ld a,(n_a)
        endm

        macro NLEAVE
        pop iy
        pop ix
        ld sp,(n_sp)
        ld a,(n_ie)
        or a
        ld a,(n_a)
        jr z,1F
        ei
1:      ret
        endm

; tl1: $2CD0-$2CE4: 1664 bytes from $D100 to the VDP address. Returns HL = $D780, B = 0,
; C = $BE.
tl1:    NENTER
        ld hl,$D100
        ld bc,52
        call tblk
        ld hl,$D780
        jr tl_out
; tl2: $2CE5 with B = 0 ($2D12): 1024 bytes from HL. Returns HL + 1024, B = 0, C = $BE.
tl2:    NENTER
        ld bc,32
        push hl
        call tblk
        pop hl
        inc h
        inc h
        inc h
        inc h
tl_out: ld bc,$00BE
        NLEAVE
; tl3: $2D0A-$2D11: 768 bytes from $D780 through the chain $205E-$265E. Returns HL = $DA80,
; B as it came (768 OUTI), C = $BE.
tl3:    NENTER
        ld (n_b),bc
        ld hl,$D780
        ld bc,24
        call tblk
        ld hl,$DA80
        ld bc,(n_b)
        ld c,$BE
        NLEAVE
; tblk: BC tiles from HL (the game's RAM) to VRAM at the VDP address. The game draws each
; step's tiles into the other of two tile sets, so a tile is compared with the same tile
; two steps before, and only the tiles that differ are written.
tblk:   ld de,(vdp_addr)
        xor a
        ld (vl_a),a             ; the source as the game sees it
        ld (dw_g),a             ; no unchanged tile inside a run: a tile costs more than a call
        ld a,32
        ld (dw_u),a
        jp dwr

; ntcp: $1040, where a play step's logic has ended and the frame states start again (state
; 5). The logic builds one RAM table ($C02B) while state 7 shows the other, and late in its
; next step it writes into the table shown. On the Master System the logic takes 4 or more
; frames, so state 7 (the third frame) has read the table before that. On the Next the
; logic can get there first. So the table that state 7 will show is copied here into NTBUF,
; and nt writes from the copy. The sprite table and the palette that state 5 writes are
; copied too (snapc), and the ship's tiles are written to VRAM and converted now (shipn),
; so that state 5's blank holds only the palette, the sprite table and the sprite update.
; The hold at $101C ends at a frame event, so this runs in the blank, before that frame's
; once-a-frame work: the work is run first (vcwork). With the work done since the last
; frame event, no work runs before state 5's, and the Next's sprites show the new tiles
; only from its sprite update on. When the work has not run and the beam is in the
; picture, or the frame event is near, s5 writes the tiles. Returns A = 5 and ($C002) = 5,
; as the game's code. Runtime internals used: fw_frames, read and moved on by one.
EARLY   equ 128                 ; the last line in the picture to write the ship's tiles here
ntcp:   NENTER
        push bc
        push de
        push hl
        ld a,($C021)            ; as $3196: $FF shows $C500, 0 shows $CB00
        inc a
        ld hl,$CB00
        jr nz,.cp
        ld hl,$C500
.cp:    ld de,NTBUF
        ld bc,1536
        ldir
        call snapc
        ld a,1
        ld (snap),a
        call rd_line
        ld a,h
        or a
        jr nz,.blk              ; lines 256 and later: the blank
        ld a,l
        cp 192
        jr nc,.blk
        cp EARLY
        jr nc,.late             ; the frame event is near
        jr .ran
.blk:   ld a,(fw_frames)        ; the work has not run since the frame event (gf_in): now
        ld hl,wf0
        cp (hl)
        call z,vcwork
.ran:   ld a,(fw_frames)
        ld hl,wf0
        cp (hl)
        jr z,.late
        call shipn
        ld hl,(fw_frames)       ; the work runs the transparent value scan (about 28 lines)
        ld a,l                  ; when fw_frames is a multiple of 8: not in state 5's blank,
        and 7                   ; which needs the time for the sprites, but one frame later
        jr nz,.late
        inc hl
        ld (fw_frames),hl
.late:  pop hl
        pop de
        pop bc
        ld a,5
        ld ($C002),a
        ld (n_a),a
        NLEAVE

; s5: state 5 at $0FC7, in place of CALL $2B62 (the sprite table, then the ship's tiles)
; and CALL $31BD (the palette). On the Next the CRAM writes show at once, and the sprites
; change only in the once-a-frame work, which runs from line 224 and converts the tiles and
; draws the sprites in up to 50 lines: through the game's own routines the palette and
; the sprites changed in the top lines of the next picture, with half of the ship in its
; old pose and the hit flashes split. s5 writes the palette (the OTIR through the I/O RST)
; and the sprite table (jt_vwrite) from the copies ntcp made, the ship's tiles when ntcp
; did not, and then reads the V counter: from line 194 that read runs the once-a-frame
; work (rd_vcount), and the held ULA interrupt then skips it. Each part is then whole
; before the picture starts. When state 5 was not started at $1040 (the pause code at
; $0099 and $00C1 sets it), the copies are made here. Returns with ($FFFF) as it found it;
; $0FD0 maps bank 2 after. Runtime internals used: cram, compared with the new palette;
; cur_mmu and the VRAM copy (dwr).
s5:     NENTER
        ld a,(snap)
        or a
        call z,snapc
        ld hl,PALB              ; as $31BD, but only from the first entry that differs from
        ld de,cram              ; the runtime's copy to the last
        ld bc,$2000             ; B = 32, C = the first entry
.pf:    ld a,(hl)
        and $3F
        ex de,hl
        cp (hl)
        ex de,hl
        jr nz,.pd
        inc hl
        inc de
        inc c
        djnz .pf
        jr .sat                 ; no change
.pd:    ld hl,PALB+31
        ld de,cram+31
        ld b,32
.pl:    ld a,(hl)
        and $3F
        ex de,hl
        cp (hl)
        ex de,hl
        jr nz,.pe
        dec hl
        dec de
        djnz .pl
.pe:    ld a,b                  ; B = the last entry + 1
        sub c
        ld b,a                  ; the entries to write
        ld a,c
        rst $18
        db $05                  ; OUT ($BF),A: CRAM entry C
        ld a,$C0
        rst $18
        db $05                  ; OUT ($BF),A
        ld hl,PALB
        ld a,c
        add a,l
        ld l,a
        ld c,$BE
        rst $18
        db $B3                  ; OTIR
.sat:        ld hl,SATB              ; as $2B62: 64 bytes to $3F00, 128 to $3F80
        ld de,$3F00
        ld bc,$4001
        ld ix,0
        ld iy,0
        ld a,1
        call jt_vwrite
        ld hl,SATB+64
        ld de,$3F80
        ld b,128
        ld a,1
        call jt_vwrite
        ld a,(shipd)
        or a
        call z,shipn
        xor a
        ld (snap),a
        ld (shipd),a
        call vcwork
        NLEAVE

; vcwork: a V counter read through the I/O RST. In the blank from line 194 it runs the
; once-a-frame work when it has not run in this blank (rd_vcount); on lines 192 and 193 it
; waits for line 194 first. Changes AF, BC, HL.
vcwork: call rd_line
        ld a,h
        or a
        jr nz,1f
        ld a,l
        cp 192
        jr c,1f
        cp 194
        jr c,vcwork
1:      rst $18
        db $0A                  ; IN A,($7E)
        ret

; snapc: the sprite table ($C140, 64 bytes; $C180, 128) into SATB and the palette into PALB,
; as $31BD picks it: one colour from the table at $3226 for all 32 entries (a hit flash)
; when ($C054) = 2 and ($C060) = 0, else the 32 bytes at $C0E0. Changes AF, BC, DE, HL.
snapc:  ld hl,$C140
        ld de,SATB
        ld bc,64
        ldir
        ld hl,$C180
        ld bc,128
        ldir
        ld hl,$C0E0
        ld a,($C054)
        cp 2
        jr nz,.pal
        ld a,($C060)
        or a
        jr nz,.pal
        ld a,($C017)
        ld l,a
        ld h,0
        ld de,$3226
        add hl,de
        call jt_peek            ; the game's page at $2000-$3FFF
        ld hl,PALB
        ld b,32
.fill:  ld (hl),a
        inc hl
        djnz .fill
        ret
.pal:   ld de,PALB
        ld bc,32
        ldir
        ret

; shipn: the ship's tiles as $2B62 writes them: bank 9 in slot 2 (the game's mapper write,
; through the I/O RST, and its old bank written back after), the tiles from VRAM $2D80.
; Keeps the VDP state. Sets shipd. Interrupts off. Changes every register.
shipn:  ld hl,(vdp_addr)
        ld (sh_va),hl
        ld a,(vdp_code)
        ld (sh_vc),a
        ld a,(vdp_latch)
        ld (sh_vl),a
        ld a,(vdp_rbuf)
        ld (sh_vr),a
        ld a,($FFFF)
        ld (sh_bk),a
        ld a,9
        rst $18
        db $13,$FF              ; LD ($FFFF),A
        ld de,$2D80
        call shipc
        ld a,(sh_bk)
        rst $18
        db $13,$FF              ; LD ($FFFF),A
        ld hl,(sh_va)
        ld (vdp_addr),hl
        ld a,(sh_vc)
        ld (vdp_code),a
        ld a,(sh_vl)
        ld (vdp_latch),a
        ld a,(sh_vr)
        ld (vdp_rbuf),a
        ld a,1
        ld (shipd),a
        ret

snap:   db 0                    ; 1: SATB and PALB hold this step's (ntcp)
shipd:  db 0                    ; 1: the ship's tiles of this step are written (shipn)
sh_de:  dw 0
sh_hl:  dw 0
sh_va:  dw 0
sh_vc:  db 0
sh_vl:  db 0
sh_vr:  db 0
sh_bk:  db 0

; nt: $31A2-$31BC: the name table, 1536 bytes for $3800, written at $3196 (state 7) every
; play step from HL ($C500 or $CB00). The bytes come from NTBUF, the copy ntcp made of that
; table, and only the cells that differ are written. A write starts at the frame event
; and runs from the top of the table down, ahead of the beam, so no picture shows part of
; the old table. Returns HL + 1536, B = 0, C = $BE, A = $78.
nt:     NENTER
        push hl
        ld a,1
        ld (vl_a),a             ; the source is this page
        inc a
        ld (dw_u),a             ; 2-byte cells, for dw_flush
        ld hl,$3800
        ld (dw_vr),hl
        ld a,29
        ld (dw_pg),a
        xor a
        ld (dw_in),a
        call dw_map
        ld hl,NTBUF
        ld de,$1800             ; $3800 in the VRAM copy's page 29, at slot 0
        ld c,6                  ; 6 blocks of 128 cells; NTBUF and $1800 have the same low
.blk:   ld b,128                ; byte, so 8-bit steps keep both in step
.cell:  ld a,(de)
        cp (hl)
        jr nz,.chg
        inc l
        inc e
        ld a,(de)
        cp (hl)
        jr nz,.chg1
        inc l
        inc e
        ld a,(dw_in)            ; unchanged
        or a
        jr z,.next
        ld a,(dw_gc)
        inc a
        ld (dw_gc),a
        cp NT_GAP+1
        jr c,.next
        push bc                 ; more than NT_GAP unchanged cells: the run ends
        call dw_flush
        pop bc
        jr .next
.chg1:  dec l
        dec e
.chg:   ld a,(dw_in)
        or a
        jr nz,.ext
        inc a
        ld (dw_in),a
        ld (dw_rs),hl
        ld (dw_rd),de
.ext:   xor a
        ld (dw_gc),a
        push hl
        inc hl
        inc hl
        ld (dw_re),hl           ; the run ends after this cell
        pop hl
        inc l
        inc e
        inc l
        inc e
.next:  djnz .cell
        inc h
        inc d
        dec c
        jr nz,.blk
        ld a,(dw_in)
        or a
        call nz,dw_flush
        ld a,(cur_mmu+0)        ; the game's page back in slot 0
        db $ED,$92,$50          ; nextreg $50,a
        ld hl,$3E00             ; the VDP state after the game's 1536 bytes
        ld (vdp_addr),hl
        ld a,(NTBUF+1535)
        ld (vdp_rbuf),a
        ld a,1
        ld (vdp_code),a
        xor a
        ld (vdp_latch),a
        pop hl
        ld bc,1536
        add hl,bc
        ld a,$78
        ld (n_a),a
        ld bc,$00BE
        NLEAVE
NT_GAP  equ 6                   ; unchanged cells kept inside a run: cheaper than a new call

; dwr: BC units of (dw_u) bytes from HL to VRAM from DE, writing only the runs of units that
; differ from the VRAM copy (pages 28-29, the runtime's SHADOW_PAGE, mapped into slot 0).
; A run goes on over up to (dw_g) unchanged units. The source is in RAM or in this page
; (vl_a), the block inside one 8K page of VRAM. Leaves the VDP state as the game's writes
; of the whole block would: the address after it, code 1, the latch clear, the read buffer
; the last byte. Interrupts off. Changes every register.
dwr:    ld (dw_n),bc
        ld (dw_vr),de
        ld a,d
        rlca
        rlca
        rlca
        and 1
        add a,28
        ld (dw_pg),a
        ld a,d
        and $1F
        ld d,a                  ; DE = the VRAM copy at slot 0
        xor a
        ld (dw_in),a
        call dw_map
.unit:  push hl
        push de
        ld a,(dw_u)
        ld b,a
.cmp:   ld a,(de)
        cp (hl)
        jr nz,.diff
        inc hl
        inc de
        djnz .cmp
        pop de                  ; the unit is unchanged
        pop hl
        ld a,(dw_in)
        or a
        jr z,.adv
        ld a,(dw_gc)
        inc a
        ld (dw_gc),a
        ld c,a
        ld a,(dw_g)
        cp c
        jr nc,.adv
        call dw_flush           ; more than (dw_g) unchanged units: the run ends
        jr .adv
.diff:  pop de
        pop hl
        ld a,(dw_in)
        or a
        jr nz,.ext
        inc a
        ld (dw_in),a
        ld (dw_rs),hl
        ld (dw_rd),de
.ext:   xor a
        ld (dw_gc),a
        ld a,(dw_u)             ; the run ends after this unit
        add a,l
        ld c,a
        ld a,h
        adc a,0
        ld b,a
        ld (dw_re),bc
.adv:   ld a,(dw_u)
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        ld a,(dw_u)
        add a,e
        ld e,a
        adc a,d
        sub e
        ld d,a
        ld bc,(dw_n)
        dec bc
        ld (dw_n),bc
        ld a,b
        or c
        jr nz,.unit
        ld a,(dw_in)
        or a
        call nz,dw_flush
        ld a,(cur_mmu+0)        ; the game's page back in slot 0
        db $ED,$92,$50          ; nextreg $50,a
        ld a,(dw_vr+1)          ; the address after the block
        and $20
        add a,d
        and $3F
        ld d,a
        ld (vdp_addr),de
        dec hl
        ld a,(hl)
        ld (vdp_rbuf),a
        ld a,1
        ld (vdp_code),a
        xor a
        ld (vdp_latch),a
        ret
; dw_flush: write the open run from (dw_rs) to (dw_re), then map the VRAM copy again. Keeps
; DE, HL.
dw_flush:
        push de
        push hl
        xor a
        ld (dw_in),a
        ld a,(cur_mmu+0)
        db $ED,$92,$50          ; nextreg $50,a
        ld hl,(dw_re)
        ld de,(dw_rs)
        or a
        sbc hl,de
        ld b,h
        ld c,l
        ld hl,(dw_rd)           ; slot 0 offset to the VRAM address
        ld a,(dw_vr+1)
        and $20
        or h
        ld d,a
        ld e,l
        ld hl,(dw_rs)
        ld a,(dw_u)
        cp 32
        jr nz,.lin
        ld a,c                  ; tiles: BC / 32 runs of 32 bytes in one call, so the
        srl b                   ; once-a-frame work cannot run between two parts
        rra
        srl b
        rra
        srl b
        rra
        srl b
        rra
        srl b
        rra
        ld c,a
        ld b,32
        ld ix,32
        ld iy,32
        ld a,(vl_a)
        call jt_vwrite
        jr .done
.lin:   call vlin
.done:  pop hl
        pop de
dw_map: ld a,(dw_pg)
        db $ED,$92,$50          ; nextreg $50,a
        ret

; vlin: BC bytes (1 to 65535) from HL to VRAM from DE, with jt_vwrite (vl_a: 0 the source
; as the game sees it, 1 this page). Changes AF, BC, DE, HL, IX, IY.
vlin:   ld a,c
        ld (vl_c),a
        ld a,b
        or a
        jr z,.rest
        ld c,b                  ; B runs of 256 bytes
        ld b,0
        ld ix,256
        ld iy,256
        ld a,(vl_a)
        call jt_vwrite
        ld a,h
        add a,c
        ld h,a
        ld a,d
        add a,c
        ld d,a
.rest:  ld a,(vl_c)
        or a
        ret z
        ld b,a
        ld c,1
        ld ix,0
        ld iy,0
        ld a,(vl_a)
        jp jt_vwrite

dw_n:   dw 0
dw_vr:  dw 0
dw_pg:  db 0
dw_u:   db 0
dw_g:   db 0
dw_gc:  db 0
dw_in:  db 0
dw_rs:  dw 0
dw_rd:  dw 0
dw_re:  dw 0
vl_c:   db 0
vl_a:   db 0
n_a:    db 0
n_b:    dw 0
n_ie:   db 0
n_sp:   dw 0
        display "page 0 end: ",/A,$
        assert $ <= NTBUF       ; the code ends below the buffers
endpage

# Galaxy Force (USA).cht, "Infinite Health": RAM $C07F is the shield, $10 when full; held at
# $0F it never runs out, and the game goes on past the point where it ends without the code
poke "Infinite shield"
ar 00C0-7F0F
endpoke
