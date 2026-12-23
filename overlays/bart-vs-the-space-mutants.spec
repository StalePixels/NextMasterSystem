# Simpsons, The - Bart vs. The Space Mutants (Europe, Brazil) (En), CRC32 D1CC08EE, 256K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (JP $0900) becomes the io vector, and the game starts at
#   $0900 (DI; IM 1). The game has no RST $00. The Reset button code at $17EA ends with
#   JP Z,$0000, which jumps to $0900 instead.
# - The interrupt handler at $0072 runs the frame (when $C495 is 0, from $00A1): it sets the
#   H scroll for the play area, calls the frame routines and the sound driver ($4945, bank 15
#   in slot 2). The line interrupt (register 10 = $A7) comes to $014B: H scroll 0 for the
#   status bar, and a $D0 at VRAM $3F00, which ends the sprite list for the lines below.
# - The frame handler writes the name table column of the scroll ($1B57, 84 VDP writes)
#   before the sprite table ($1FA7). Through the runtime's traps the sprite table then
#   comes after the runtime's sprite update at line 248, which still sees the $D0 that the
#   line interrupt wrote at $3F00 in the picture, and shows no sprites. The asm block at
#   $00E5 swaps the two calls; both run below the picture, so the picture on a Master
#   System is the same.
# - The status bar split: the line interrupt's register 8 write ($0150-$0153) comes about four
#   lines after the event through the runtime's traps, and the top lines of the status bar
#   showed the play area's scroll. Register 10 is $A3 in place of $A7 ($47CF), so the event
#   comes at line 163, and splitcave holds the write until the Next's line register
#   (NextReg $1F, the SMS line) reads 167; a later event writes at once. The write's trap
#   ends inside line 167, and line 168 starts at H 0, as on a Master System. Register 10
#   is used for nothing else. splitcave is in the zero bytes at $0166-$01FF, which nothing
#   reads ($0190, loaded at $1E9A, is a number, not an address).
# - Objects run scripts: $4D38 reads the next word of a script and jumps to it with
#   PUSH DE : RET ($4D41). The handlers are named only in script data (banks 2-14), so the
#   scan reaches only some of them. The handlers with I/O that no path reaches are patched
#   all the same: $08A5 (IN A,($DC)), the rectangle writer $5E0C (through $5D36 and $5D49),
#   and $698B (through JP $698B at $08F3).
# - The PSG silence routines at $4968 and $7E85 (OTIR of 10 bytes to $7F) are named
#   nowhere in the cart; their OTIRs are patched all the same.
# - HALT: $094E is EI; HALT. $0F0F is a lone HALT, and $0F71 is EI; HALT; HALT; HALT; the
#   two lone HALTs jump to caves in the zero bytes at $0040-$0065.
name Bart vs. The Space Mutants
cart D1CC08EE
hz 50		; No-Intro regions Europe, Brazil
# The line interrupt sets H 0 for the status bar and ends the sprite list for the lines
# below line 167. hsplit gives the status bar its own map columns; the rastercode routine gives
# no scroll table and only clips the sprites at the split line (see the routine).
hsplit
rastercode bart-vs-the-space-mutants-raster.asm
vector 00 io
start 0900
asm 00901 2   ; IM 1 -> IM 2
    im 2
endasm
asm 000E5 13  ; the sprite table upload before the column writer $1B57 (see Decisions)
    ld hl,$C700
    call $1FA7
    ld a,($C001)
    and a
    call z,$1B57
endasm
asm 047CF 2   ; LD A,$A7 (register 10) -> the line event 4 lines earlier, for splitcave
    ld a,$A3
endasm
label splitcave 00170
asm 00150 4   ; LD A,$88 : OUT (C),A (register 8 = 0 for the status bar) -> splitcave
    jp splitcave
endasm
asm 00170 26  ; zero bytes: splitcave, wait for SMS line 167 (Next line register), then the write
    push bc
    ld bc,$243B
.w: ld a,$1F
    out (c),a
    inc b
    in a,(c)
    dec b
    sub 160
    cp 7
    jr c,.w
    pop bc
    ld a,$88
    rst $00
    db $79
    jp $0154
endasm
asm 017EE 3   ; JP Z,$0000 after the Reset button: $0000 is the io vector
    jp z,$0900
endasm
eihalt 0094E   ; EI; HALT
eihalt 00F71   ; EI; HALT, then two more HALTs
label haltcave1 00040
label haltcave2 00049
asm 00F0F 5   ; HALT : DI : CALL $47AF -> the cave
    jp haltcave1
endasm
asm 00F73 5   ; HALT : HALT : JP $47BA -> the cave
    jp haltcave2
endasm
asm 00040 9   ; zero bytes: haltcave1
    rst $00
    db halt_io
    di
    call $47AF
    jp $0F14
endasm
asm 00049 7   ; zero bytes: haltcave2
    rst $00
    db halt_io
    rst $00
    db halt_io
    jp $47BA
endasm
site 0007A   ; IN A,($BF)
site 000A5   ; IN A,($BF)
site 000D6   ; OUT (C),A
site 000DA   ; OUT (C),A
site 000DF   ; OUT (C),A
site 000E3   ; OUT (C),A
site 0014E   ; OUT (C),A
site 00157   ; OUT (C),A
site 0015B   ; OUT (C),A
site 00160   ; OUT (C),A
site 00B98   ; OUT (C),A
site 00B9D   ; OUT (C),A
site 00BA2   ; OUT (C),L
site 00BA5   ; OUT (C),H
site 00F28   ; OUT (C),A
site 00F2C   ; OUT (C),A
site 00F41   ; OUT (C),A
site 00F45   ; OUT (C),A
site 00F9D   ; OUT (C),A
site 00FA1   ; OUT (C),A
site 00FB6   ; OUT (C),A
site 00FBA   ; OUT (C),A
site 01007   ; OUT (C),A
site 0100B   ; OUT (C),A
site 012EE   ; OUT (C),A
site 012F2   ; OUT (C),A
site 012F6   ; OUT (C),A
site 017EA   ; IN A,($DD)
site 0180B   ; IN A,($DC)
site 01B66   ; OUT (C),A
site 01B69   ; OUT (C),D
site 01B6C   ; OUTI
site 01B6E   ; OUTI
site 01B72   ; OUT (C),A
site 01B75   ; OUT (C),D
site 01B78   ; OUTI
site 01B7A   ; OUTI
site 01B7E   ; OUT (C),A
site 01B81   ; OUT (C),D
site 01B84   ; OUTI
site 01B86   ; OUTI
site 01B8A   ; OUT (C),A
site 01B8D   ; OUT (C),D
site 01B90   ; OUTI
site 01B92   ; OUTI
site 01B9A   ; OUT (C),A
site 01B9D   ; OUT (C),D
site 01BA0   ; OUTI
site 01BA2   ; OUTI
site 01BB5   ; OUT (C),L
site 01BB8   ; OUT (C),H
site 01BC7   ; INIR
site 01BCE   ; OUT (C),L
site 01BD1   ; OUT (C),H
site 01BE0   ; OTIR
site 01C10   ; OUT (C),E
site 01C13   ; OUT (C),D
site 01C22   ; OUTI
site 01C24   ; OUTI
site 01C26   ; OUTI
site 01C28   ; OUTI
site 01C2A   ; OUTI
site 01C2C   ; OUTI
site 01C2E   ; OUTI
site 01C30   ; OUTI
site 01C32   ; OUTI
site 01C34   ; OUTI
site 01C36   ; OUTI
site 01C38   ; OUTI
site 01C3A   ; OUTI
site 01C3C   ; OUTI
site 01C3E   ; OUTI
site 01C40   ; OUTI
site 01C42   ; OUTI
site 01C44   ; OUTI
site 01C46   ; OUTI
site 01C48   ; OUTI
site 01C4A   ; OUTI
site 01C4C   ; OUTI
site 01C4E   ; OUTI
site 01C50   ; OUTI
site 01C52   ; OUTI
site 01C54   ; OUTI
site 01C56   ; OUTI
site 01C58   ; OUTI
site 01C5A   ; OUTI
site 01C5C   ; OUTI
site 01C5E   ; OUTI
site 01C60   ; OUTI
site 01C81   ; OUT (C),E
site 01C84   ; OUT (C),D
site 01C93   ; OUTI
site 01C95   ; OUTI
site 01C97   ; OUTI
site 01C99   ; OUTI
site 01C9B   ; OUTI
site 01C9D   ; OUTI
site 01C9F   ; OUTI
site 01CA1   ; OUTI
site 01CA3   ; OUTI
site 01CA5   ; OUTI
site 01CA7   ; OUTI
site 01CA9   ; OUTI
site 01CAB   ; OUTI
site 01CAD   ; OUTI
site 01CAF   ; OUTI
site 01CB1   ; OUTI
site 01CB3   ; OUTI
site 01CB5   ; OUTI
site 01CB7   ; OUTI
site 01CB9   ; OUTI
site 01CBB   ; OUTI
site 01CBD   ; OUTI
site 01CBF   ; OUTI
site 01CC1   ; OUTI
site 01CC3   ; OUTI
site 01CC5   ; OUTI
site 01CC7   ; OUTI
site 01CC9   ; OUTI
site 01CCB   ; OUTI
site 01CCD   ; OUTI
site 01CCF   ; OUTI
site 01CD1   ; OUTI
site 01D9B   ; OUT (C),D
site 01DA1   ; OUT (C),E
site 01DA7   ; OUT (C),H
site 01DAD   ; OUT (C),L
site 01E5E   ; OUT (C),L
site 01E61   ; OUT (C),H
site 01E67   ; INI
site 01E78   ; OUT (C),L
site 01E7B   ; OUT (C),H
site 01E81   ; OUTI
site 01EB0   ; OUT (C),A
site 01EB5   ; OUT (C),A
site 01EC0   ; OUT (C),A
site 01EC4   ; OUT (C),A
site 01ED5   ; OUT (C),A
site 01EDA   ; OUT (C),A
site 01EEF   ; OUTI
site 01F02   ; OUT (C),A
site 01F07   ; OUT (C),A
site 01F1C   ; OUTI
site 01F3C   ; OUT (C),A
site 01F40   ; OUT (C),A
site 01F45   ; OTIR
site 01F51   ; OUT (C),L
site 01F54   ; OUT (C),H
site 01FAA   ; OUT (C),A
site 01FAE   ; OUT (C),A
site 01FB3   ; OTIR
site 01FB9   ; OUT (C),A
site 01FBD   ; OUT (C),A
site 01FC2   ; OTIR
site 029F9   ; OUT (C),A
site 029FD   ; OUT (C),A
site 02A11   ; OTIR
site 02A20   ; OTIR
site 02DDF   ; IN A,($DC)
site 02E62   ; OUT (C),L
site 02E68   ; OUT (C),H
site 02E88   ; OUT (C),L
site 02E8E   ; OUT (C),H
site 031A7   ; OUT (C),L
site 031AD   ; OUT (C),H
site 031B3   ; OUTI
site 031C1   ; OUT (C),L
site 031C7   ; OUT (C),H
site 031CD   ; OUTI
site 03523   ; OUT (C),L
site 03529   ; OUT (C),H
site 03547   ; OUT (C),L
site 0354D   ; OUT (C),H
site 03559   ; OUT (C),L
site 0355F   ; OUT (C),H
site 03566   ; OUT (C),E
site 0356C   ; OUT (C),D
site 03571   ; OUT (C),L
site 03577   ; OUT (C),H
site 03581   ; OUT (C),L
site 03587   ; OUT (C),H
site 036DF   ; OUT (C),A
site 036E7   ; OUT (C),A
site 036F5   ; OUTI
site 0377C   ; OUT (C),L
site 03782   ; OUT (C),H
site 0378B   ; OUT (C),A
site 03790   ; OUT (C),A
site 03795   ; OUT (C),A
site 0379A   ; OUT (C),A
site 037B2   ; OUT (C),L
site 037B8   ; OUT (C),H
site 037BF   ; OUT (C),A
site 037C4   ; OUT (C),A
site 037C9   ; OUT (C),A
site 037CE   ; OUT (C),A
site 037F4   ; OUT (C),L
site 037F7   ; OUT (C),H
site 037FD   ; OTIR
site 03818   ; OUT (C),L
site 0381B   ; OUT (C),H
site 03821   ; OTIR
site 0382B   ; OUT (C),L
site 0382E   ; OUT (C),H
site 03833   ; OTIR
site 03F1C   ; OUT (C),A
site 03F24   ; OUT (C),A
site 03F29   ; OUTI
site 03FD0   ; OUT (C),A
site 03FD4   ; OUT (C),A
site 04031   ; OUT (C),A
site 04035   ; OUT (C),A
site 04339   ; OUT (C),A
site 0433E   ; OUT (C),A
site 04344   ; OUT (C),L
site 04347   ; OUT (C),H
site 0463F   ; OUT (C),A
site 04643   ; OUT (C),A
site 046AD   ; OUT (C),E
site 046B0   ; OUT (C),D
site 046B4   ; OTIR
site 04793   ; OUT (C),A
site 04797   ; OUT (C),A
site 0479E   ; OUT (C),A
site 047A2   ; OUT (C),A
site 047A8   ; OUT (C),A
site 047AC   ; OUT (C),A
site 047B3   ; OUT (C),A
site 047B7   ; OUT (C),A
site 047BE   ; OUT (C),A
site 047C2   ; OUT (C),A
site 047C6   ; OUT (C),A
site 047CA   ; OUT (C),A
site 047D1   ; OUT (C),A
site 047D5   ; OUT (C),A
site 047DE   ; OUT (C),A
site 047E2   ; OUT (C),A
site 05196   ; OUT (C),L
site 0519C   ; OUT (C),A
site 051A5   ; INI
site 051AA   ; INI
site 05CEC   ; OUT (C),L
site 05CF2   ; OUT (C),H
site 05CF8   ; OUT (C),E
site 05CFE   ; OUT (C),D
site 05D04   ; OUT (C),E
site 05D0A   ; OUT (C),D
site 05D12   ; OUT (C),L
site 05D18   ; OUT (C),H
site 05D1E   ; OUT (C),E
site 05D24   ; OUT (C),D
site 05D2A   ; OUT (C),E
site 05D30   ; OUT (C),D
site 05E4F   ; OUT (C),L
site 05E55   ; OUT (C),H
site 05E5A   ; OUTI
site 05F88   ; OUT (C),L
site 05F8E   ; OUT (C),H
site 05F95   ; OUTI
site 05F9B   ; OUTI
site 05FA1   ; OUTI
site 05FA7   ; OUTI
site 05FAD   ; OUTI
site 05FB3   ; OUTI
site 05FB9   ; OUTI
site 05FBF   ; OUTI
site 060C6   ; OUT (C),L
site 060CC   ; OUT (C),H
site 060D2   ; OUT (C),E
site 060D8   ; OUT (C),D
site 060DE   ; OUT (C),E
site 060E4   ; OUT (C),D
site 060EC   ; OUT (C),L
site 060F2   ; OUT (C),H
site 060F8   ; OUT (C),E
site 060FE   ; OUT (C),D
site 06104   ; OUT (C),E
site 0610A   ; OUT (C),D
site 06C7F   ; OUT (C),A
site 06C87   ; OUT (C),A
site 06C8E   ; OUTI
site 06C94   ; OUTI
site 06C9A   ; OUTI
site 06CA0   ; OUTI
site 06CA9   ; OUT (C),A
site 06CB1   ; OUT (C),A
site 06CB8   ; OUTI
site 06CBE   ; OUTI
site 06CC4   ; OUTI
site 07571   ; OUT (C),E
site 07574   ; OUT (C),D
site 0757C   ; OTIR
site 07922   ; OUT (C),A
site 07928   ; OUT (C),A
site 0792E   ; OUT (C),A
site 07935   ; OUT (C),A
site 0793B   ; OUT (C),A
site 07941   ; OUT (C),A
site 07C4F   ; OUT (C),E
site 07C52   ; OUT (C),D
site 3D860   ; OTIR
site 3D899   ; OUT ($7F),A
site 3D89E   ; OUT ($7F),A
site 3D8A3   ; OUT ($7F),A
site 3D8AE   ; OUT ($7F),A
site 3D8B3   ; OUT ($7F),A
site 3D8B8   ; OUT ($7F),A
site 3D8C3   ; OUT ($7F),A
site 3D8C8   ; OUT ($7F),A
site 3D8CD   ; OUT ($7F),A
site 3D8D8   ; OUT ($7F),A
site 3DE0B   ; OUT ($7F),A
site 3E01C   ; OUT ($7F),A
site 3E046   ; OUT ($7F),A
site 3E07C   ; OUT ($7F),A
site 3E0B3   ; OUT ($7F),A
site 3E0BE   ; OUT ($7F),A
site 3E0CC   ; OUT ($7F),A
site 3E0D6   ; OUT ($7F),A
site 3E102   ; OUT ($7F),A
site 3E10F   ; OUT ($7F),A
site 3E121   ; OUT ($7F),A
site 3E12E   ; OUT ($7F),A
site 3E144   ; OUT ($7F),A
site 3E17A   ; OUT ($7F),A
site 3E1B1   ; OUT ($7F),A
site 3E1BC   ; OUT ($7F),A
site 3E1CA   ; OUT ($7F),A
site 3E1D4   ; OUT ($7F),A
site 3E200   ; OUT ($7F),A
site 3E20D   ; OUT ($7F),A
site 3E21F   ; OUT ($7F),A
site 3E22C   ; OUT ($7F),A
site 3E242   ; OUT ($7F),A
site 3E278   ; OUT ($7F),A
site 3E2AF   ; OUT ($7F),A
site 3E2BA   ; OUT ($7F),A
site 3E2C8   ; OUT ($7F),A
site 3E2D2   ; OUT ($7F),A
site 3E2FE   ; OUT ($7F),A
site 3E30B   ; OUT ($7F),A
site 3E31D   ; OUT ($7F),A
site 3E32A   ; OUT ($7F),A
site 3E340   ; OUT ($7F),A
site 3E376   ; OUT ($7F),A
mapst 000F6   ; LD ($FFFF),A
mapst 00139   ; LD ($FFFF),A
mapst 00916   ; LD ($FFFC),A
mapst 00919   ; LD ($FFFD),A
mapst 0091D   ; LD ($FFFE),A
mapst 00921   ; LD ($FFFF),A
mapst 009B0   ; LD ($FFFF),A
mapst 009DE   ; LD ($FFFF),A
mapst 00F30   ; LD ($FFFF),A
mapst 00F3B   ; LD ($FFFF),A
mapst 00FA5   ; LD ($FFFF),A
mapst 00FB0   ; LD ($FFFF),A
mapst 016B3   ; LD ($FFFF),A
mapst 01A32   ; LD ($FFFF),A
mapst 01A4D   ; LD ($FFFF),A
mapst 01AA7   ; LD ($FFFF),A
mapst 01BFE   ; LD ($FFFF),A
mapst 01C6F   ; LD ($FFFF),A
mapst 01EE0   ; LD ($FFFF),A
mapst 01F0D   ; LD ($FFFF),A
mapst 01F27   ; LD ($FFFF),A
mapst 02757   ; LD ($FFFF),A
mapst 02A2E   ; LD ($FFFF),A
mapst 03188   ; LD ($FFFF),A
mapst 031D2   ; LD ($FFFF),A
mapst 04022   ; LD ($FFFF),A
mapst 04633   ; LD ($FFFF),A
mapst 04662   ; LD ($FFFF),A
mapst 0494B   ; LD ($FFFF),A
mapst 04952   ; LD ($FFFF),A
mapst 0495C   ; LD ($FFFF),A
mapst 04964   ; LD ($FFFF),A
mapst 05342   ; LD ($FFFF),A
mapst 07C46   ; LD ($FFFF),A
mapst 07C5F   ; LD ($FFFF),A
site 008A5   ; IN A,($DC): a script handler, named only in script data
site 0496F   ; OTIR: the PSG silence routine at $4968, which nothing in the cart names
site 05E16   ; OUT (C),L: the rectangle writer $5E0C, named by $5D36 and $5D49
site 05E1C   ; OUT (C),H
site 05E21   ; OUTI
site 069E7   ; OUT (C),A: the routine at $698B, named by JP $698B at $08F3
site 069EF   ; OUT (C),A
site 069F9   ; OUT (C),A
site 06A01   ; OUT (C),A
site 07E8C   ; OTIR: the PSG silence routine at $7E85, which nothing in the cart names

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Simpsons, The - Bart vs. the Space Mutants (Europe, Brazil).cht, "Infinite Lives": RAM $C010
# is the lives count; held at 3, a lost life no longer lowers it
poke "Infinite lives"
ar 00C0-1003
endpoke

# Simpsons, The - Bart vs. the Space Mutants (Europe, Brazil).cht, "Infinite Time": RAM $C3AF
# is the ones digit of the level timer; held at 9, the timer never counts down and never
# ends the life
poke "Infinite time"
ar 00C3-AF09
endpoke

# Simpsons, The - Bart vs. the Space Mutants (Europe, Brazil).cht, "Invulnerability": RAM $C3E7
# is the timer set after a hit; held at $6D, no new hit is taken
poke "Invincibility"
ar 00C3-E76D
endpoke

# Simpsons, The - Bart vs. the Space Mutants (Europe, Brazil).cht, "Infnite Energy": the code
# changes $6675 from LD ($C3A8),A to LD A,($C3A8). $C3A8 is the energy flag: a first hit sets
# it to $FF and a hit while it is set costs a life. With the patch it stays 0, so no hit
# costs a life
poke "Survive hits"
gg 3A6-759-2A2
endpoke

# Own code, found while proving "Infinite Paint": RAM $C3E8 is the spray paint level; held
# at $BF (a full can), the spray never runs out. The catalogue's "Infinite Paint" holds
# $C3E9, which is only the gauge
poke "Infinite paint"
ar 00C3-E8BF
endpoke
