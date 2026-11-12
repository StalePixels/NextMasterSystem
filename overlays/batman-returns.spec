# Batman Returns (Europe, Brazil) (En), CRC32 B154EC38, 256K, Sega mapper.
# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database
#
# Drafted by tools/mkspec.py from sitescan output, with a reference I/O log (600 s of random
# input), then decided by hand.
# Decisions:
# - No free RST vector: the start code runs through $0008-$0037. $0000 is the io vector; it
#   covers DI and IM 1, and the game starts at $0003 (LD SP,$DFF0). The game has no RST $00.
#   Its one JP $0000 is at $0094, in the error stop that no path reaches.
# - Slot 1 holds bank 1 in the game's main code: the start code stores 1 in $D12A and $FFFE
#   at $030E, the bank 2 helpers at $079B, $07C7 and $07F3 put $D12A back, and the frame
#   handler sets $FFFE from $D12A at $0451. The calls into slot 1 that the scan cannot place
#   are scanned as bank 1 entry points, $4104 (the sound driver, called at $0440 with slot 1
#   at bank 2) as bank 2. They reach the map writers at $4D2B and $4DD8 and the scroll writes
#   at $6781, which the reference log also ran.
# - Every EI : HALT is patched (eihalt): most count frames in DJNZ loops. The lone HALT at
#   $072D waits once, when the pause ends, and stays.
# - Bank 0 holds a VDP library at $1A1A-$1B12. The routines that nothing names are not
#   patched: $1A3D, $1A48 and $1A50 (called only from $1EA3 and $1ED3, which nothing names),
#   $1A56, $1AB4, $1ADA, and the rectangle copy at $20E9.
# - priority: the play screens of stages 1, 2, 3 and 5 have name table cells with the priority
#   bit over the sprites (the stage 2 front wall and the stage 3 roof railing in front of
#   Batman). Page code draws the cells that the frame handler's map writes mark (l2go at $04C7).
name Batman Returns
cart B154EC38
hz 50		; No-Intro regions Europe, Brazil
priority
vector 00 io
start 0003
eihalt 00353   ; EI : HALT
eihalt 0050B   ; EI : HALT
eihalt 0051D   ; EI : HALT
eihalt 00521   ; EI : HALT
eihalt 00575   ; EI : HALT
eihalt 00581   ; EI : HALT
eihalt 005BB   ; EI : HALT
eihalt 00609   ; EI : HALT
eihalt 00619   ; EI : HALT
eihalt 0063F   ; EI : HALT
eihalt 00648   ; EI : HALT
eihalt 006C7   ; EI : HALT
eihalt 006D0   ; EI : HALT
eihalt 006FE   ; EI : HALT
eihalt 00B5C   ; EI : HALT
eihalt 00C0E   ; EI : HALT
eihalt 00D67   ; EI : HALT
eihalt 00D94   ; EI : HALT
eihalt 00D9E   ; EI : HALT
eihalt 00FC2   ; EI : HALT
eihalt 01016   ; EI : HALT
eihalt 0106E   ; EI : HALT
eihalt 010A4   ; EI : HALT
eihalt 0110A   ; EI : HALT
eihalt 0110D   ; EI : HALT
eihalt 0131B   ; EI : HALT
eihalt 01324   ; EI : HALT
eihalt 018CD   ; EI : HALT
eihalt 01926   ; EI : HALT
eihalt 019B5   ; EI : HALT
eihalt 01F16   ; EI : HALT
eihalt 02996   ; EI : HALT
site 00018   ; IN A,($7E)
site 0003A   ; IN A,($BF)
site 00373   ; OUT ($BF),A
site 00377   ; OUT ($BF),A
site 003A8   ; OUT ($BF),A
site 003AC   ; OUT ($BF),A
site 003B2   ; OUT ($BF),A
site 003B6   ; OUT ($BF),A
site 0049B   ; OUT ($BF),A
site 0049F   ; OUT ($BF),A
site 00709   ; IN A,($DD)
site 016A8   ; OUT ($BF),A
site 016AE   ; OUT ($BF),A
site 016B3   ; OUT ($BE),A
site 016B5   ; OUT ($BE),A
site 016B7   ; OUT ($BE),A
site 016B9   ; OUT ($BE),A
site 016BB   ; OUT ($BE),A
site 016BD   ; OUT ($BE),A
site 016BF   ; OUT ($BE),A
site 016C1   ; OUT ($BE),A
site 016C3   ; OUT ($BE),A
site 016C5   ; OUT ($BE),A
site 016C7   ; OUT ($BE),A
site 016C9   ; OUT ($BE),A
site 016CB   ; OUT ($BE),A
site 016CD   ; OUT ($BE),A
site 016CF   ; OUT ($BE),A
site 016D1   ; OUT ($BE),A
site 0181F   ; OUT ($BF),A
site 01824   ; OUT ($BF),A
site 0182A   ; OTIR
site 01891   ; OUT ($BF),A
site 01896   ; OUT ($BF),A
site 0189C   ; OTIR
site 019D4   ; IN A,($BF)
site 019D6   ; IN A,($BF)
site 019E2   ; IN A,($BF)
site 019F6   ; IN A,($BF)
site 01A03   ; OUT ($BF),A
site 01A07   ; OUT ($BF),A
site 01A34   ; OUT ($BF),A
site 01A39   ; OUT ($BF),A
site 01A6F   ; OUT ($BE),A
site 01A74   ; OUT ($BE),A
site 01A81   ; OUT ($BE),A
site 01A91   ; OUT ($BF),A
site 01A95   ; OUT ($BF),A
site 01A9F   ; OUT ($BF),A
site 01AA3   ; OUT ($BF),A
site 01AAD   ; OUT ($BF),A
site 01AB1   ; OUT ($BF),A
site 01AC9   ; OUT ($BE),A
site 01AD1   ; OUT ($BE),A
site 01B24   ; OUT ($BF),A
site 01B2A   ; OUT ($BF),A
site 01B31   ; OUTI
site 01B33   ; OUTI
site 01B35   ; OUTI
site 01B37   ; OUTI
site 01B39   ; OUTI
site 01B3B   ; OUTI
site 01B3D   ; OUTI
site 01B3F   ; OUTI
site 01B41   ; OUTI
site 01B43   ; OUTI
site 01B45   ; OUTI
site 01B47   ; OUTI
site 01B49   ; OUTI
site 01B4B   ; OUTI
site 01B4D   ; OUTI
site 01B4F   ; OUTI
site 01B51   ; OUTI
site 01B53   ; OUTI
site 01B55   ; OUTI
site 01B57   ; OUTI
site 01B59   ; OUTI
site 01B5B   ; OUTI
site 01B5D   ; OUTI
site 01B5F   ; OUTI
site 01B61   ; OUTI
site 01B63   ; OUTI
site 01B65   ; OUTI
site 01B67   ; OUTI
site 01B69   ; OUTI
site 01B6B   ; OUTI
site 01B6D   ; OUTI
site 01B6F   ; OUTI
site 01B71   ; OUTI
site 01B73   ; OUTI
site 01B75   ; OUTI
site 01B77   ; OUTI
site 01B79   ; OUTI
site 01B7B   ; OUTI
site 01B7D   ; OUTI
site 01B7F   ; OUTI
site 01B81   ; OUTI
site 01B83   ; OUTI
site 01B85   ; OUTI
site 01B87   ; OUTI
site 01B89   ; OUTI
site 01B8B   ; OUTI
site 01B8D   ; OUTI
site 01B8F   ; OUTI
site 01B91   ; OUTI
site 01B93   ; OUTI
site 01B95   ; OUTI
site 01B97   ; OUTI
site 01B99   ; OUTI
site 01B9B   ; OUTI
site 01B9D   ; OUTI
site 01B9F   ; OUTI
site 01BA1   ; OUTI
site 01BA3   ; OUTI
site 01BA5   ; OUTI
site 01BA7   ; OUTI
site 01BA9   ; OUTI
site 01BAB   ; OUTI
site 01BAD   ; OUTI
site 01BAF   ; OUTI
site 01BB3   ; OUT ($BF),A
site 01BB9   ; OUT ($BF),A
site 01BC0   ; OUTI
site 01BC2   ; OUTI
site 01BC4   ; OUTI
site 01BC6   ; OUTI
site 01BC8   ; OUTI
site 01BCA   ; OUTI
site 01BCC   ; OUTI
site 01BCE   ; OUTI
site 01BD0   ; OUTI
site 01BD2   ; OUTI
site 01BD4   ; OUTI
site 01BD6   ; OUTI
site 01BD8   ; OUTI
site 01BDA   ; OUTI
site 01BDC   ; OUTI
site 01BDE   ; OUTI
site 01BE0   ; OUTI
site 01BE2   ; OUTI
site 01BE4   ; OUTI
site 01BE6   ; OUTI
site 01BE8   ; OUTI
site 01BEA   ; OUTI
site 01BEC   ; OUTI
site 01BEE   ; OUTI
site 01BF0   ; OUTI
site 01BF2   ; OUTI
site 01BF4   ; OUTI
site 01BF6   ; OUTI
site 01BF8   ; OUTI
site 01BFA   ; OUTI
site 01BFC   ; OUTI
site 01BFE   ; OUTI
site 01C00   ; OUTI
site 01C02   ; OUTI
site 01C04   ; OUTI
site 01C06   ; OUTI
site 01C08   ; OUTI
site 01C0A   ; OUTI
site 01C0C   ; OUTI
site 01C0E   ; OUTI
site 01C10   ; OUTI
site 01C12   ; OUTI
site 01C14   ; OUTI
site 01C16   ; OUTI
site 01C18   ; OUTI
site 01C1A   ; OUTI
site 01C1C   ; OUTI
site 01C1E   ; OUTI
site 01C20   ; OUTI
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
site 01C62   ; OUTI
site 01C64   ; OUTI
site 01C66   ; OUTI
site 01C68   ; OUTI
site 01C6A   ; OUTI
site 01C6C   ; OUTI
site 01C6E   ; OUTI
site 01C70   ; OUTI
site 01C72   ; OUTI
site 01C74   ; OUTI
site 01C76   ; OUTI
site 01C78   ; OUTI
site 01C7A   ; OUTI
site 01C7C   ; OUTI
site 01C7E   ; OUTI
site 01C80   ; OUTI
site 01C82   ; OUTI
site 01C84   ; OUTI
site 01C86   ; OUTI
site 01C88   ; OUTI
site 01C8A   ; OUTI
site 01C8C   ; OUTI
site 01C8E   ; OUTI
site 01C90   ; OUTI
site 01C92   ; OUTI
site 01C94   ; OUTI
site 01C96   ; OUTI
site 01C98   ; OUTI
site 01C9A   ; OUTI
site 01C9C   ; OUTI
site 01C9E   ; OUTI
site 01CA0   ; OUTI
site 01CA2   ; OUTI
site 01CA4   ; OUTI
site 01CA6   ; OUTI
site 01CA8   ; OUTI
site 01CAA   ; OUTI
site 01CAC   ; OUTI
site 01CAE   ; OUTI
site 01CB0   ; OUTI
site 01CB2   ; OUTI
site 01CB4   ; OUTI
site 01CB6   ; OUTI
site 01CB8   ; OUTI
site 01CBA   ; OUTI
site 01CBC   ; OUTI
site 01CBE   ; OUTI
site 01CC3   ; OUT ($BF),A
site 01CC9   ; OUT ($BF),A
site 01CD0   ; OUTD
site 01CD2   ; OUTD
site 01CD4   ; OUTD
site 01CD6   ; OUTD
site 01CD8   ; OUTD
site 01CDA   ; OUTD
site 01CDC   ; OUTD
site 01CDE   ; OUTD
site 01CE0   ; OUTD
site 01CE2   ; OUTD
site 01CE4   ; OUTD
site 01CE6   ; OUTD
site 01CE8   ; OUTD
site 01CEA   ; OUTD
site 01CEC   ; OUTD
site 01CEE   ; OUTD
site 01CF0   ; OUTD
site 01CF2   ; OUTD
site 01CF4   ; OUTD
site 01CF6   ; OUTD
site 01CF8   ; OUTD
site 01CFA   ; OUTD
site 01CFC   ; OUTD
site 01CFE   ; OUTD
site 01D00   ; OUTD
site 01D02   ; OUTD
site 01D04   ; OUTD
site 01D06   ; OUTD
site 01D08   ; OUTD
site 01D0A   ; OUTD
site 01D0C   ; OUTD
site 01D0E   ; OUTD
site 01D10   ; OUTD
site 01D12   ; OUTD
site 01D14   ; OUTD
site 01D16   ; OUTD
site 01D18   ; OUTD
site 01D1A   ; OUTD
site 01D1C   ; OUTD
site 01D1E   ; OUTD
site 01D20   ; OUTD
site 01D22   ; OUTD
site 01D24   ; OUTD
site 01D26   ; OUTD
site 01D28   ; OUTD
site 01D2A   ; OUTD
site 01D2C   ; OUTD
site 01D2E   ; OUTD
site 01D30   ; OUTD
site 01D32   ; OUTD
site 01D34   ; OUTD
site 01D36   ; OUTD
site 01D38   ; OUTD
site 01D3A   ; OUTD
site 01D3C   ; OUTD
site 01D3E   ; OUTD
site 01D40   ; OUTD
site 01D42   ; OUTD
site 01D44   ; OUTD
site 01D46   ; OUTD
site 01D48   ; OUTD
site 01D4A   ; OUTD
site 01D4C   ; OUTD
site 01D4E   ; OUTD
site 01D52   ; OUT ($BF),A
site 01D58   ; OUT ($BF),A
site 020B9   ; OUT ($BE),A
site 020C0   ; OUT ($BE),A
site 0211A   ; OUT ($BE),A
site 02121   ; OUT ($BE),A
site 0219F   ; OUT ($BE),A
site 021A3   ; OUT ($BE),A
site 021A7   ; OUT ($BE),A
site 021AB   ; OUT ($BE),A
site 0220C   ; IN A,($DD)
site 02216   ; IN A,($DC)
site 02360   ; OUT ($BE),A
site 02371   ; OUT ($BE),A
site 06781   ; OUT ($BF),A
site 06785   ; OUT ($BF),A
site 0678A   ; OUT ($BF),A
site 0678E   ; OUT ($BF),A
site 081A5   ; OUT ($7F),A
site 081AE   ; OUT ($7F),A
site 081BE   ; OUT ($7F),A
site 081CF   ; OUT ($7F),A
site 081F9   ; OUT ($7F),A
site 08212   ; OUT ($7F),A
site 0864A   ; OUT ($7F),A
site 0864E   ; OUT ($7F),A
site 08652   ; OUT ($7F),A
site 08656   ; OUT ($7F),A
site 0865A   ; OUT ($7F),A
mapst 00008   ; LD ($FFFC),A
mapst 0000D   ; LD ($FFFD),A
mapst 00011   ; LD ($FFFE),A
mapst 00015   ; LD ($FFFF),A
mapst 002E2   ; LD ($FFFC),A
mapst 002E7   ; LD ($FFFD),A
mapst 002EB   ; LD ($FFFE),A
mapst 002EF   ; LD ($FFFF),A
mapst 002FA   ; LD ($FFFE),A
mapst 00302   ; LD ($FFFF),A
mapst 0030E   ; LD ($FFFE),A
mapst 003E7   ; LD ($FFFF),A
mapst 00409   ; LD ($FFFF),A
mapst 00422   ; LD ($FFFF),A
mapst 0042D   ; LD ($FFFE),A
mapst 00435   ; LD ($FFFE),A
mapst 0043A   ; LD ($FFFF),A
mapst 00451   ; LD ($FFFE),A
mapst 00457   ; LD ($FFFF),A
mapst 007A9   ; LD ($FFFE),A
mapst 007B1   ; LD ($FFFF),A
mapst 007BB   ; LD ($FFFF),A
mapst 007C2   ; LD ($FFFE),A
mapst 007D5   ; LD ($FFFE),A
mapst 007DD   ; LD ($FFFF),A
mapst 007E7   ; LD ($FFFF),A
mapst 007EE   ; LD ($FFFE),A
mapst 00801   ; LD ($FFFE),A
mapst 00809   ; LD ($FFFF),A
mapst 00813   ; LD ($FFFF),A
mapst 0081A   ; LD ($FFFE),A
mapst 00D7D   ; LD ($FFFF),A
mapst 0154F   ; LD ($FFFF),A
mapst 019CD   ; LD ($FFFF),A
mapst 0222B   ; LD ($FFFF),A
mapst 0575D   ; LD ($FFFF),A
mapst 057B9   ; LD ($FFFF),A

# The frame handler turns the display off at $0387 (CALL $1A98) and on again at $03F0
# (CALL $1A8A), around its scroll, map and sprite table writes. On a Master System that ends
# before line 0. On the Next, with priority, the display-on write first draws every priority
# cell the map writers marked (about 300,000 cycles when a row of the stage 3 roof scrolls in),
# and the picture started with the display still off: up to 116 black lines at the top. The
# display-off call is left out; the display-on call stays and finds the display on.
asm 00387 3          ; CALL $1A98
    nop
    nop
    nop
endasm
# Sprite tile upload at $1526 (frame handler, bank 0): B blocks of 64 bytes from DE in bank A
# (slot 2) to VRAM $0000, each byte an OUT ($BE),A in the unrolled loop $155C-$169F. Through
# the I/O traps that cost about 150,000 cycles a block, and 4 blocks fill a frame. The cave
# far-calls page 0 (tiles: the blocks in one jt_vwrite, about 2,600 cycles a block). The
# upload often starts after line 248, and the once-a-frame work runs at the end of the
# jt_vwrite. An upload of 8 blocks (512 bytes) would first start the runtime's early tile
# conversion (tw_cnt, about 100,000 cycles), and the scroll update would come after line 0:
# the top lines with the old scroll for one frame. tiles keeps the upload out of tw_cnt, so the
# once-a-frame work converts the tiles after its scroll update.
asm 01552 334        ; the VRAM address and the copy loop, up to the JP NZ at $169D
    rst $00
    db far_io, pg_tiles, ent_tiles
    jp $16A0
endasm
# Sprite table on odd frames at $1CC1 (frame handler, bank 0): the X and tile pairs, 64 of
# them from $DBBE down to $DB40 (OUTI, OUTI, ADD HL,DE with DE = -4), to VRAM $3F80. Run as
# a trace that costs about 455,000 cycles. The cave far-calls page 0
# (spr: the pairs copied in the game's order, then written in one jt_vwrite run).
asm 01D62 320        ; the 64 OUTI pairs and their ADD HL,DE, up to the RET at $1EA2
    rst $00
    db far_io, pg_spr, ent_spr
    ret
endasm
# VRAM clear at $6110 (bank 1, the start and every screen change): 1024 passes of 16
# OUT ($BE),A of a 0, about 3,900,000 cycles through the I/O traps (7 frames), against about 3.5
# frames on a Master System. The cave far-calls page 0 (vclr: 16K of zeros in one jt_vwrite).
asm 06118 50         ; LD HL,0 / LD DE,0 / LD BC,$0400, the address, the loop, up to the JR NZ at $6148
    rst $00
    db far_io, pg_vclr, ent_vclr
    jp $614A
endasm
# Map column and row writers in bank 1, called from the frame handler before its display-on
# write at $03F0. The column loop at $4D75 writes 27 name table cells down a
# column (a control write pair and two OUTI each, wrapping from row 28 to row 0); the row
# loop at $4E22 writes 32 or 33 cells along a row (two OUT ($BE),A each, wrapping at the
# row's end). Through the I/O traps the display went on again after the picture had started
# (the display-off call at $0387 was still in), and the top 26 to 111 lines showed black. The caves far-call page 0 (mcol, mrow: each run
# of cells in one jt_vwrite).
asm 04D75 23         ; the column loop, EXX to the JP NZ at $4D89
    rst $00
    db far_io, pg_mcol, ent_mcol
    jp $4D8C
endasm
asm 04E22 38         ; the row loop, LD A,L to the DJNZ at $4E46
    rst $00
    db far_io, pg_mrow, ent_mrow
    jp $4E48
endasm
# Priority cells. Each map column or row the frame handler writes marks its cells, and the
# runtime's once-a-frame work draws marked cells in Layer 2 at about 10,600 cycles a cell:
# 200,000-350,000 cycles when a row or column of the stage 2 front wall or the stage 5 floor
# comes in, more than the frame holds. The map writers (mcol, mrow) note the cells they write,
# stx at $03F6 takes those cells' marks into page 0's own list after the sprite table ($03E2),
# and l2go draws the list at $04C7, the main loop's step after its frame
# wait, when the once-a-frame work has set the picture's scroll and sprites and converted the
# tiles. It stops before lines 192 and 248 (the game's frame event and the ULA interrupt, which
# starts the once-a-frame work), and the cells left wait for the next step. In the frame handler
# the drawing (up to 200,000 cycles for a stage 3 column) would hold
# the once-a-frame work past the start of the picture, and the top lines would show the old
# scroll; before the sprite table ($03E2) it would make the once-a-frame work take the table
# half written.
asm 003F6 7          ; LD A,($D500) / OR A / CALL Z,$21D1
    rst $00
    db far_io, pg_stx, ent_stx
    call z,$21D1
endasm
asm 004C7 7          ; LD A,($D297) / RLCA / JP C,$04EE
    rst $00
    db far_io, pg_l2d, ent_l2d
    jp c,$04EE
endasm

# Batman Returns (Europe, Brazil).cht, "Infinite Lives": RAM $D29B is the number of lives
# shown at the bottom left; held at 99 it does not run down
poke "Infinite lives"
ar 00D2-9B99
endpoke

# Batman Returns (Europe, Brazil).cht, "Invincibility": RAM $D503 is the hit flag; held at
# $40 no enemy hit costs a life
poke "Invincibility"
ar 00D5-0340
endpoke

# Batman Returns (Europe) (Action Replay).cht, "Stage Select (Replace ? With 0-4)": RAM $D298
# is the stage, 0 to 4 for stages 1 to 5
poke "Start stage"
ar 00D2-98??
endpoke

# Batman Returns (Europe) (Action Replay).cht, "Batarang Power": RAM $D2A5 is the batarang
# power; the higher the value, the faster and further the batarang flies
poke "Batarang power"
ar 00D2-A5??
endpoke

page 0 tiles spr vclr mcol mrow l2d stx
    OPT --zxnext        ; NEXTREG, SWAPNIB, ADD HL,A
; tiles: as the game's $1552-$169F: DE = the source in slot 2, B = the blocks (0 = 256).
; The blocks go to VRAM $0000 in one jt_vwrite: C runs of 64 bytes, contiguous in the
; source and in VRAM. Returns as the game's loop leaves the registers: B = 0, DE past the
; source, HL kept, A = the last byte. The game runs it in its frame handler with interrupts
; off; the entry keeps the interrupt state of the site. The bytes are taken off tw_cnt before
; the jt_vwrite, which adds them back: tw_cnt ends as it was, or 0 when the once-a-frame work
; ran at the jt_vwrite's end. Runtime internal: tw_cnt $E083.
; spr: as the game's $1D62-$1EA1: HL = $DBBE, DE = -4. The 64 pairs from $DBBE down to $DB40
; are copied in that order into sbuf, then written to VRAM $3F80 in one jt_vwrite run. Returns
; HL = $DB3E, B less 128, C and DE kept.
tiles:  ld a,i                  ; P/V = the interrupt state at the site
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push hl
        push iy
        push ix
        push de                 ; the source
        ld l,b
        ld h,0
        ld a,b
        or a
        jr nz,tl_n
        inc h                   ; B = 0: 256 blocks
tl_n:   add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl               ; HL = the bytes, B * 64
        ex de,hl
        ld hl,($E083)           ; tw_cnt, less the bytes
        or a
        sbc hl,de
        ld ($E083),hl
        pop de
        ld c,b                  ; the blocks: runs of 64 bytes
        ld b,64
        ex de,hl                ; HL = the source
        ld de,$0000
        ld ix,64
        ld iy,64
        xor a                   ; the source as the game sees it
        call jt_vwrite
        ld b,c
        ld c,0
        ld a,b
        dec a                   ; the bytes copied: B * 64 (B = 0: 256 blocks)
        ld d,0
        ld e,a
        inc de
        ex de,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl               ; HL = B * 64, DE = the source
        add hl,de
        dec hl
        ld a,(hl)               ; the last byte, as the game's last LD A,(DE)
        inc hl
        ex de,hl                ; DE past the source
        pop ix
        pop iy
        pop hl
        ld b,0
        jp pgend
spr:    ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push ix
        push iy
        push de
        push bc
        ld hl,$DBBE             ; the pairs in the game's order, into sbuf
        ld de,sbuf
        ld b,64
.cp:    ld a,(hl)
        ld (de),a
        inc hl
        inc de
        ld a,(hl)
        ld (de),a
        inc de
        dec hl
        dec hl
        dec hl
        djnz .cp
        ld hl,sbuf
        ld de,$3F80
        ld bc,$8001             ; one run of 128 bytes
        ld ix,128
        ld iy,128
        ld a,1                  ; the source as mapped now: this page
        call jt_vwrite
        pop bc
        ld a,b
        add a,$80               ; 128 OUTIs
        ld b,a
        pop de
        pop iy
        pop ix
        ld hl,$DB3E
        jp pgend
; vclr: as the game's $6118-$6149: VRAM $0000-$3FFF set to 0, the address back at $0000.
; Returns HL, DE and BC 0, A 0 with Z set, as the game's loop leaves them.
vclr:   ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push ix
        push iy
        ld hl,zeros
        ld de,$0000
        ld bc,$0040             ; 64 runs of 256 bytes, all from the same zeros
        ld ix,0
        ld iy,256
        ld a,1                  ; the source as mapped now: this page
        call jt_vwrite
        pop iy
        pop ix
        ld hl,0
        ld de,0
        ld bc,0
        pop af
        ld sp,(gsp)
        jp po,.di
        xor a                   ; A = 0 and Z, as the game's LD A,B : OR C
        ei
        ret
.di:    xor a
        ret
; mcol: as the game's $4D75-$4D8B. In: HL = the source, B = the bytes (2 a cell), C = $BE;
; alternate HL = the command word of the first cell, BC' = $0040, DE' = $7F07. The cells go
; 64 apart in VRAM, the name table rows 0-27 ($3800-$3EFF), after row 27 back to row 0.
; Returns as the game's loop leaves the registers: HL past the source, B = 0, C and DE kept;
; alternate HL the command word after the last cell, BC' and DE' kept, A = its high byte.
mcol:   ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push ix
        push iy
        push de
        ld (srcs),hl
        ld a,b
        srl a
        ld (cn),a               ; the cells
        ld (st_n),a
        exx
        ld (cw),hl
        exx
        ld de,(cw)
        ld a,d
        and $3F
        ld d,a                  ; DE = the VRAM address of the first cell
        call st_set
        sub $38
        add a,a
        add a,a
        ld b,a
        ld a,e
        rlca
        rlca
        and 3
        or b
        ld b,a                  ; its row, 0-27
        ld a,28
        sub b
        ld b,a                  ; the cells to the end of row 27
        ld a,(cn)
        cp b
        jr c,.one
        jr z,.one
        ld c,b                  ; the first run: down to row 27
        ld b,2
        ld ix,2
        ld iy,64
        xor a
        call jt_vwrite
        ld a,c
        add a,a
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a                  ; the source past the first run
        ld a,e
        and $3F
        ld e,a
        ld d,$38                ; row 0, the same column
        ld a,(cn)
        sub c
.one:   ld c,a
        ld b,2
        ld ix,2
        ld iy,64
        xor a
        call jt_vwrite
        xor a                   ; down a column
        call st_rec
        ld a,(cn)               ; the command word after the cells, as the game steps it
        ld b,a
        ld hl,(cw)
        ld de,$0040
.step:  add hl,de
        ld a,h
        cp $7F
        jr c,.nw
        sub 7
        ld h,a
.nw:    djnz .step
        ld (cw),hl
        ld hl,(srcs)
        ld a,(cn)
        add a,a
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a                  ; the source past the cells
        ld bc,$00BE
        pop de
        exx
        ld hl,(cw)
        ld a,h
        exx
        pop iy
        pop ix
        jp pgend
; mrow: as the game's $4E22-$4E47. In: HL = the command word of the first cell, DE = the
; source, B = the cells. The cells go 2 apart in VRAM to the end of the name table row, then
; on from the row's start. Each piece inside one column group (0-7, 8-31) is one jt_vwrite,
; which then takes its fast form. Returns HL the command word after the last cell (back at
; the row's start when the last cell ends the row), DE past the source, B = 0, C kept,
; A = L & $3F.
mrow:   ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push ix
        push iy
        push bc
        ld a,b
        ld (cn),a
        ld (st_n),a
        ld (cw),hl
        ld a,h
        and $3F
        ld h,a
        ex de,hl                ; HL = the source, DE = the VRAM address
        call st_set
        ld ix,64
        ld iy,64
.piece: ld a,e                  ; the cells to the end of this column group
        and $3F
        rrca
        ld c,a                  ; the column
        cp 8
        ld a,8
        jr c,.lo
        ld a,32
.lo:    sub c
        ld c,a
        ld a,(cn)
        cp c
        jr nc,.cut
        ld c,a                  ; the last piece
.cut:   ld a,(cn)
        sub c
        ld (cn),a               ; the cells left after this piece
        ld a,c
        add a,a
        ld b,a                  ; the bytes
        ld c,1
        xor a
        call jt_vwrite
        ld a,b
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a                  ; the source past the piece
        ld a,b
        add a,e                 ; the VRAM address past the piece, in the same row
        xor e
        and $3F
        xor e
        ld e,a
        ld a,(cn)
        or a
        jr nz,.piece
        push hl
        push de
        ld a,1                  ; along a row
        call st_rec
        pop de
        pop hl
        ex de,hl                ; DE past the source
        ld hl,(cw)              ; the command word as the game steps it
        pop bc
        push bc
.step:  inc hl
        inc hl
        ld a,l
        and $3F
        jr nz,.nw
        push de
        ld de,$0040
        or a
        sbc hl,de
        pop de
.nw:    djnz .step
        pop bc
        ld b,0
        ld a,l
        and $3F
        jr nz,.done
        ld a,h                  ; the row ended with the last cell: the game set the
        and $3F                 ; address back to the row's start
        ld (vdp_addr+1),a
        ld a,l
        ld (vdp_addr),a
        xor a
.done:  pop iy
        pop ix
        jp pgend
; st_set: DE = the VRAM address of a name table cell ($3800 + 64 r + 2 c) -> st_r, st_c.
; Keeps every register but F, and returns A = D.
st_set: push hl
        push de
        ex de,hl
        ld a,h
        sub $38
        ld h,a
        add hl,hl
        add hl,hl               ; H = r, L = 8 c
        ld a,h
        ld (st_r),a
        ld a,l
        rrca
        rrca
        rrca
        ld (st_c),a
        pop de
        pop hl
        ld a,d
        ret
; st_rec: the run of cells that mcol or mrow has just written (st_r, st_c, st_n; A = 0 down a
; column, 1 along a row) into st_t for stx; with st_t full, stash at once. Uses AF, BC, DE, HL.
st_rec: ld e,a
        ld a,(st_k)
        cp 4
        ld a,e
        jr nc,stash
        ld a,(st_k)
        inc a
        ld (st_k),a
        dec a
        add a,a
        add a,a
        ld hl,st_t
        add hl,a
        ld a,(st_r)
        ld (hl),a
        inc hl
        ld a,(st_c)
        ld (hl),a
        inc hl
        ld a,(st_n)
        ld (hl),a
        inc hl
        ld (hl),e
        ret
; stash: the st_n cells from (st_r, st_c) (A = 0: down a column, after row 27 row 0; 1: along a
; row, after column 31 column 0) leave the runtime's marks, and their marks' addresses go into
; l2_q for l2go. A cell that is not marked, or that finds l2_q full, stays with the runtime.
; Interrupts off. Uses AF, BC, DE, HL. Runtime internals: MAP_PAGE 14 (slot 0 here), cell marks
; $1C00 + cell (bit 0 marked).
stash:  ld (st_d),a
        nextreg $50,14
        ld a,(l2_nq)
        ld e,a
        ld a,L2_QN
        sub e
        jr z,.e                 ; no room
        ld b,a
        ld a,(st_n)
        or a
        jr z,.e
        cp b
        jr nc,.r
        ld b,a                  ; B = the cells, at most the room
.r:     ld d,0
        ld hl,l2_q
        add hl,de
        add hl,de
        ex de,hl                ; DE = the end of l2_q
        ld a,(st_r)             ; HL = the first cell's mark, $1C00 + 32 r + c
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ld a,(st_c)
        add hl,a
        ld a,h
        add a,$1C
        ld h,a
        ld a,(st_d)
        or a
        jr nz,.row
.col:   bit 0,(hl)
        jr z,.cn
        res 0,(hl)
        ld a,l
        ld (de),a
        inc de
        ld a,h
        ld (de),a
        inc de
.cn:    ld a,l                  ; the next row, after row 27 row 0
        add a,32
        ld l,a
        jr nc,.c2
        inc h
.c2:    ld a,h
        cp $1F
        jr nz,.c3
        ld a,l
        cp $80
        jr c,.c3
        sub $80
        ld l,a
        ld h,$1C
.c3:    djnz .col
        jr .d
.row:   bit 0,(hl)
        jr z,.rn
        res 0,(hl)
        ld a,l
        ld (de),a
        inc de
        ld a,h
        ld (de),a
        inc de
.rn:    ld a,l                  ; the next column, after column 31 column 0
        and $E0
        ld c,a
        ld a,l
        inc a
        and 31
        or c
        ld l,a
        djnz .row
.d:     ex de,hl                ; l2_nq = (end - l2_q) / 2
        ld de,l2_q
        or a
        sbc hl,de
        srl h
        rr l
        ld a,l
        ld (l2_nq),a
.e:     ld a,(cur_mmu+0)
        nextreg $50,a
        ret
; stx: as the game's $03F6-$03F9 (LD A,($D500) : OR A), after stash has taken the runs in st_t.
; It runs after the sprite table ($03E2): in mcol and mrow the work would put the sprite table
; later, and the once-a-frame work at line 248 would take it half written. Keeps BC, DE, HL, IX
; and IY.
stx:    ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push bc
        push de
        push hl
        ld a,(st_k)
        or a
        jr z,.x
        ld b,a
        ld hl,st_t
.s:     ld a,(hl)
        ld (st_r),a
        inc hl
        ld a,(hl)
        ld (st_c),a
        inc hl
        ld a,(hl)
        ld (st_n),a
        inc hl
        ld a,(hl)
        inc hl
        push hl
        push bc
        call stash
        pop bc
        pop hl
        djnz .s
        xor a
        ld (st_k),a
.x:     pop hl
        pop de
        pop bc
        pop af
        ld sp,(gsp)
        jp po,.di
        ld a,($D500)
        or a
        ei
        ret
.di:    ld a,($D500)
        or a
        ret
; l2d: as the game's $04C7-$04CA (LD A,($D297) : RLCA), after l2go has drawn the Layer 2 cells
; in l2_q, and with pri_tiles cleared. The runtime sets pri_redo when it converts a tile that
; pri_tiles holds, and its next once-a-frame work then scans all 896 cells (pri_redraw, about
; 100,000 cycles) for tiles marked in pri_chg; with prichg off pri_chg is always empty and the scan
; draws nothing, so pri_tiles serves nothing here. Priority cells show tiles that the game rewrites
; each frame (the sprite tiles 2, 23 and 24 in stage 1, 12 in stage 2; tiles that the VRAM copy at
; $1A82 writes again). Runtime internal: pri_tiles $3538 in FW2_PAGE 25. Keeps BC, DE, HL, IX
; and IY.
l2d:    ld a,i
        di
        ld (gsp),sp
        ld sp,stk
        push af
        push bc
        push de
        push hl
        call l2go
        nextreg $50,25          ; FW2_PAGE at $0000: pri_tiles at $3538-$2000
        ld hl,$1538
        ld b,64
.pt:    ld (hl),0
        inc hl
        djnz .pt
        ld a,(cur_mmu+0)
        nextreg $50,a
        pop hl
        pop de
        pop bc
        pop af
        ld sp,(gsp)
        ld a,($D297)
        jp po,.di
        rlca
        ei
        ret
.di:    rlca
        ret
pgend:  ld (atmp),a
        pop af
        ld sp,(gsp)
        ld a,(atmp)
        ret po
        ei
        ret
; l2go: the cells in l2_q (stash puts there the cells that mcol and mrow write) drawn in Layer 2,
; as the runtime's pri_frame marked-cells pass (pri_cell, pri_tile, pri_put; fw2.asm) would draw
; them: a priority cell gets its tile's pixels on its lines on screen, bit 1 of its mark, its
; tile's bit in pri_tiles and its lines' pri_lf flags; any other cell that Layer 2 holds (mark
; bit 1) gets zeros where pri_lf says a line may hold pixels. The pixels come from the Next tile
; definitions, or from the VRAM copy (the planar tile) for a tile that waits for conversion (its
; bit in dirty_pages). The runtime's pass costs about 10,600 cycles a cell, this one about 2,000.
; It is Prince of Persia's l2go (princeofpersia.spec) with the list in place of the scan of the
; marked rows, and a stop (l2_ok) before lines 192 and 248. Left to the runtime: everything with
; the priority switch off, in 224-line mode, and with a whole rebuild pending (pri_full); l2_q then
; waits. Interrupts must be off. Keeps IX
; and IY. Runtime internals:
;   MAP_PAGE 14 (slot 0): cell marks $1C00 + cell (bit 0 marked, bit 1 Layer 2 holds the cell);
;   SHADOW_PAGE 28, 29 (slots 2, 3: VRAM at $4000); TILE_PAGE 10, 11 (slots 4, 5: tile * 32 + $8000);
;   L2_PAGE 102-107 (slot 6): Layer 2, 32 lines of 256 bytes a page;
;   FW2_PAGE 25 (slot 4 while copied): pri_full $3469, pri_v $346B, pri_ys $346D, pri_lf $3478
;     (192 bytes) and pri_tiles $3538 (64 bytes), copied in and back;
;   part 1: dirty_pages $E440, nt_base $E04B, m224 $E08F, fw_flags $E09E (bit 0: priority), cur_mmu.
l2go:
    ld a,($E09E)
    rra
    ret nc
    ld a,($E08F)
    or a
    ret nz
    nextreg $54,25
    ld a,($8000+$1469)          ; pri_full
    or a
    jp nz,l2_back
    push ix
    ld a,($8000+$146B)
    ld (l2_v),a
    ld a,($8000+$146D)
    ld (l2_ys),a
    ld hl,$8000+$1478
    ld de,l2_lf
    ld bc,256
    ldir
    nextreg $50,14
    nextreg $52,28
    nextreg $53,29
    nextreg $54,10
    nextreg $55,11
    ld a,$FF
    ld (l2_pg),a
    ld a,(l2_nq)                ; the cells in l2_q
    or a
    jr z,l2_q0
    ld b,a
    xor a
    ld (l2_nq),a
    ld hl,l2_q
l2_qc:
    call l2_ok
    jr c,l2_qs
    ld e,(hl)
    inc hl
    ld d,(hl)
    inc hl
    push hl
    push bc
    ex de,hl                    ; HL = its mark, $1C00 + 32 r + c
    ld a,l
    and 31
    ld (l2_col),a
    push hl
    ld a,h
    sub $1C
    ld h,a
    add hl,hl
    add hl,hl
    add hl,hl                   ; H = r
    ld a,h
    ld (l2_rw),a
    pop hl
    res 0,(hl)
    call l2_cell
    pop bc
    pop hl
    djnz l2_qc
    jr l2_q0
l2_qs:                          ; the B cells left wait in l2_q for the next call
    ld a,b
    ld (l2_nq),a
    ld de,l2_q
    add a,a
    ld c,a
    ld b,0
    ldir
l2_q0:
    nextreg $54,25
    ld hl,l2_lf
    ld de,$8000+$1478
    ld bc,256
    ldir
    pop ix
l2_back:
    ld a,(cur_mmu+0)
    nextreg $50,a
    ld a,(cur_mmu+2)
    nextreg $52,a
    ld a,(cur_mmu+3)
    nextreg $53,a
    ld a,(cur_mmu+4)
    nextreg $54,a
    ld a,(cur_mmu+5)
    nextreg $55,a
    ld a,(cur_mmu+6)
    nextreg $56,a
    ret
; l2_ok: carry set when the raster (NextRegs $1E, $1F) is on lines 172-191 or 236-249. With
; interrupts off past line 192 the game's frame event, and past line 248 the ULA interrupt that
; starts the once-a-frame work, would come late; a cell costs up to about 7,000 cycles, 4 lines.
l2_ok:
    push bc
    ld bc,$243B
    ld a,$1E
    out (c),a
    inc b
    in a,(c)
    rra
    jr c,l2_oky                 ; lines 256-311
    dec b
    ld a,$1F
    out (c),a
    inc b
    in a,(c)
    cp 172
    jr c,l2_oky
    cp 192
    jr c,l2_okn
    cp 236
    jr c,l2_oky
    cp 250
    jr c,l2_okn
l2_oky:
    pop bc
    or a
    ret
l2_okn:
    pop bc
    scf
    ret
; l2_cell: cell (l2_rw, l2_col), HL = its mark (pri_cell)
l2_cell:
    push hl
    ld a,(l2_rw)                ; its entry: nt_base + 64 r + 2 c, at $4000 + that
    ld l,a
    ld h,0
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    ld a,(l2_col)
    add a,a
    add hl,a
    ld de,($E04B)
    add hl,de
    ld a,h
    and $3F
    or $40
    ld h,a
    ld a,(hl)
    ld (l2_tl),a
    inc hl
    ld a,(hl)
    ld (l2_th),a
    pop hl
    and $10
    jr nz,l2_p
    bit 1,(hl)
    ret z                       ; Layer 2 holds nothing of it
    res 1,(hl)
    xor a
    ld (l2_on),a
    jr l2_lines
l2_p:
    set 1,(hl)
    ld a,(l2_tl)                ; pri_tiles: byte (tile >> 3), bit (tile & 7)
    rrca
    rrca
    rrca
    and $1F
    ld e,a
    ld a,(l2_th)
    and 1
    rrca
    rrca
    rrca
    or e
    ld e,a
    ld hl,l2_lf+192
    add hl,a
    ld a,(l2_tl)
    and 7
    ld b,a
    ld a,1
    jr z,l2_b0
l2_bs:
    add a,a
    djnz l2_bs
l2_b0:
    ld c,a
    or (hl)
    ld (hl),a
    ld hl,$E440                 ; dirty_pages: the tile waits for conversion
    ld a,e
    add hl,a
    ld a,c
    and (hl)
    ld (l2_dty),a
    ld a,(l2_th)
    and 1
    ld h,a
    ld a,(l2_tl)
    ld l,a
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    add hl,hl
    ld (l2_t32),hl
    ld a,(l2_th)
    and 8
    add a,a
    ld ixl,a                    ; $10: the sprite palette
    ld a,1
    ld (l2_on),a
; the cell's lines on screen
l2_lines:
    ld a,(l2_rw)
    add a,a
    add a,a
    add a,a
    ld (l2_y0),a                ; map line of the cell's top
    ld hl,l2_v                  ; the fast form: all 8 lines on screen, in one Layer 2 page,
    sub (hl)                    ; no wrap of the 192-line ring
    jr nc,l2_f0
    add a,224
l2_f0:
    cp 192-7
    jr nc,l2_sl
    ld hl,l2_ys
    add a,(hl)
    jr c,l2_f1
    cp 192
    jr c,l2_f2
l2_f1:
    sub 192
l2_f2:
    cp 192-7
    jr nc,l2_sl
    ld e,a
    and $1F
    cp 32-7
    jp c,l2_fast
l2_sl:
    ld d,0
l2_k:
    ld a,(l2_y0)
    add a,d
    ld hl,l2_v
    sub (hl)
    jr nc,l2_y
    add a,224
l2_y:
    cp 192
    jp nc,l2_nx
    ld hl,l2_ys
    add a,(hl)
    jr c,l2_w
    cp 192
    jr c,l2_l
l2_w:
    sub 192
l2_l:
    ld e,a                      ; the Layer 2 line
    ld hl,l2_lf
    add hl,a
    ld a,(l2_on)
    or a
    jr nz,l2_lp
    ld a,(hl)
    or a
    jp z,l2_nx                  ; no pixels on that line
    jr l2_pg0
l2_lp:
    ld (hl),1
l2_pg0:
    ld a,e                      ; slot 6 = its Layer 2 page
    rlca
    rlca
    rlca
    and 7
    add a,102
    ld hl,l2_pg
    cp (hl)
    jr z,l2_pg1
    ld (hl),a
    nextreg $56,a
l2_pg1:
    ld a,e
    and $1F
    or $C0
    ld h,a
    ld a,(l2_col)
    add a,a
    add a,a
    add a,a
    ld l,a                      ; HL = the 8 bytes
    ld a,(l2_on)
    or a
    jp nz,l2_px
    xor a
    rept 8
    ld (hl),a
    inc l
    endr
    jp l2_nx
l2_px:
    push de
    ld a,(l2_th)
    ld b,a
    ld a,d                      ; the tile row: D, or 7 - D with V flip
    bit 2,b
    jr z,l2_nv
    xor 7
l2_nv:
    add a,a
    add a,a
    ex de,hl                    ; DE = the destination
    ld hl,(l2_t32)
    add hl,a
    ld a,(l2_dty)
    or a
    jp nz,l2_pl
    ld a,h                      ; the Next definition: 4 bytes, the left pixel in the high nibble
    add a,$80
    ld h,a
    ld c,ixl
    bit 1,b
    jp nz,l2_nf
    rept 4
    ld a,(hl)
    swapnib
    and $0F
    or c
    ld (de),a
    inc e
    ld a,(hl)
    and $0F
    or c
    ld (de),a
    inc e
    inc hl
    endr
    jp l2_pd
l2_nf:
    inc hl
    inc hl
    inc hl
    rept 4
    ld a,(hl)
    and $0F
    or c
    ld (de),a
    inc e
    ld a,(hl)
    swapnib
    and $0F
    or c
    ld (de),a
    inc e
    dec hl
    endr
    jp l2_pd
l2_pl:
    ld a,h                      ; the planar tile in the VRAM copy: 4 bytes, plane 0 first
    add a,$40
    ld h,a
    push bc
    ld a,(hl)
    inc hl
    ld c,(hl)
    inc hl
    ld b,(hl)
    inc hl
    ld l,(hl)
    ld h,b
    ld b,a                      ; B, C, H, L = planes 0-3
    pop af                      ; A = l2_th (from B)
    bit 1,a
    ex de,hl                    ; HL = the destination, D, E = planes 2, 3
    jp nz,l2_pf
    rept 8
    xor a
    sla e
    rla
    sla d
    rla
    sla c
    rla
    sla b
    rla
    or ixl
    ld (hl),a
    inc l
    endr
    jp l2_pd
l2_pf:
    rept 8
    xor a
    srl e
    rla
    srl d
    rla
    srl c
    rla
    srl b
    rla
    or ixl
    ld (hl),a
    inc l
    endr
l2_pd:
    pop de
l2_nx:
    inc d
    ld a,d
    cp 8
    jp nz,l2_k
    ret
; l2_fast: E = the first Layer 2 line; lines E to E + 7 lie in one page and on screen
l2_fast:
    ld a,e                      ; slot 6 = the page
    rlca
    rlca
    rlca
    and 7
    add a,102
    ld hl,l2_pg
    cp (hl)
    jr z,l2_fa0
    ld (hl),a
    nextreg $56,a
l2_fa0:
    ld hl,l2_lf
    ld a,e
    add hl,a
    ld a,e
    and $1F
    or $C0
    ld d,a
    ld a,(l2_col)
    add a,a
    add a,a
    add a,a
    ld e,a                      ; DE = the cell's first line in Layer 2, HL = its pri_lf flag
    ld a,(l2_on)
    or a
    jr nz,l2_fp
    ld b,8                      ; zeros on the lines that may hold pixels
l2_fz:
    ld a,(hl)
    or a
    jr z,l2_fz1
    xor a
    ld (de),a
    inc e
    ld (de),a
    inc e
    ld (de),a
    inc e
    ld (de),a
    inc e
    ld (de),a
    inc e
    ld (de),a
    inc e
    ld (de),a
    inc e
    ld (de),a
    ld a,e
    sub 7
    ld e,a
l2_fz1:
    inc hl
    inc d
    djnz l2_fz
    ret
l2_fp:
    ld b,8
l2_fl:
    ld (hl),1
    inc hl
    djnz l2_fl
    ld a,(l2_dty)
    or a
    jr z,l2_fn
    ld a,e                      ; a tile that waits for conversion: line by line from the VRAM copy
    sub e
    ld d,a
    jp l2_k
l2_fn:
    ld a,(l2_th)
    ld b,a
    ld hl,(l2_t32)
    ld a,h
    add a,$80
    ld h,a
    ld c,ixl
    bit 2,b
    jr z,l2_fn0
    ld a,28                     ; V flip: from the last row up
    add hl,a
l2_fn0:
    bit 1,b
    jr nz,l2_fh
    ld a,0                      ; the step after a row: 0, or -8 with V flip
    bit 2,b
    jr z,l2_fn1
    ld a,-8
l2_fn1:
    ld (l2_fa+1),a
    rlca
    sbc a,a
    ld (l2_fa+5),a              ; its high byte
    ld b,8
l2_fr:
    rept 4
    ld a,(hl)
    swapnib
    and $0F
    or c
    ld (de),a
    inc e
    ld a,(hl)
    and $0F
    or c
    ld (de),a
    inc e
    inc hl
    endr
l2_fa:
    ld a,0
    add a,l
    ld l,a
    ld a,0                      ; (the step's high byte)
    adc a,h
    ld h,a
    ld a,e
    sub 8
    ld e,a
    inc d
    djnz l2_fr
    ret
l2_fh:
    inc hl
    inc hl
    inc hl
    ld a,8                      ; the step after a row: 8, or 0 with V flip
    bit 2,b
    jr z,l2_fh1
    xor a
l2_fh1:
    ld (l2_fb+1),a
    ld b,8
l2_fq:
    rept 4
    ld a,(hl)
    and $0F
    or c
    ld (de),a
    inc e
    ld a,(hl)
    swapnib
    and $0F
    or c
    ld (de),a
    inc e
    dec hl
    endr
l2_fb:
    ld a,0
    add a,l
    ld l,a
    ld a,0
    adc a,h
    ld h,a
    ld a,e
    sub 8
    ld e,a
    inc d
    djnz l2_fq
    ret
l2_v:    db 0
l2_ys:   db 0
l2_pg:   db 0
l2_rw:   db 0
l2_col:  db 0
l2_tl:   db 0
l2_th:   db 0
l2_on:   db 0
l2_dty:  db 0
l2_y0:   db 0
l2_t32:  dw 0
l2_lf:   ds 256                 ; pri_lf and pri_tiles while cells are drawn
L2_QN    equ 96
l2_nq:   db 0                   ; cells in l2_q
l2_q:    ds 2*L2_QN             ; their marks' addresses
st_t:    ds 4*4                 ; st_rec: up to 4 runs of cells (row, column, cells, A)
st_k:    db 0                   ; runs in st_t
st_r:    db 0                   ; stash: the first cell's row and column, the cells
st_c:    db 0
st_n:    db 0
st_d:    db 0                   ; stash: 0 down a column, 1 along a row
atmp:   db 0
cn:     db 0
cw:     dw 0
srcs:   dw 0
zeros:  ds 256,0
sbuf:   ds 128
gsp:    dw 0
        ds 64
stk:
endpage
