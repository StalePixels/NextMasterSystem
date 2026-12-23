# Ace of Aces (Europe, Brazil) (En), CRC32 887D9F6B, 256K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: the start code fills $0000-$0037, so $0000 is the io vector. Its JP
#   covers DI and the first two bytes of LD HL,$C000 at $0001. The game starts at $0003,
#   where an asm block loads HL again. The value the game ORs into A for the memory control
#   write at $0009 does not matter on the Next, and A is loaded again at $000B.
# - The game has no RST $00 and no jump or call to $0000. The reset button handler at $620A
#   jumps to $001F.
# - $0510-$0593: tables of small numbers, read through $D43B; the scanner took them for
#   code through a pointer harvest. The LD (BC),A rows in them are data.
# - $0225 tells a 50 Hz machine from a 60 Hz one by counting a loop over one frame, and
#   starts again while the count is outside $0800-$0CFF (a 3.58 MHz Z80 counts $0955 at
#   60 Hz and $0B15 at 50 Hz). At the Next's speed the count is always too high, so the game
#   never got past it. The asm block at $022C skips the count and its HALTs and stores the
#   50 Hz result: $C200 = 0. $C200 is read only by the sound driver ($A283, bank 12), which
#   skips every sixth call at 60 Hz.
# - priority: in flight the compass letters are sprites that scroll under the name table
#   cells with the priority bit at columns 1 and 5 of rows 22-23, which hide them at the
#   ends of the compass window. Row 12 (the top of the cockpit) also has the bit.
# - Page 0 writes the flight view's name table blocks. $4D28-$4D6F is twelve unrolled
#   runs of LD B,$80; OUTI; DJNZ, which JP (IX) at $4D26 enters part way through, and
#   $4D78-$4D83 writes A more such runs from $CE16. OUTI and DJNZ both count B down, so a
#   run is 64 bytes, one name table row. Through the runtime's traps each byte cost about
#   570 cycles, and a frame that wrote all twelve rows took nearly the whole frame.
#   ntblk (from $4D24) and ntrep (from $4D78) write the same bytes to the same VRAM with
#   one jt_vwrite call each, then return to $4D70 and $4D84 with the registers the game's
#   loops leave. The page uses vdp_addr and jt_vwrite. The OUTI sites in those loops keep
#   their site lines; no path reaches them now.
# - JP (HL) at $0708 and $070C go through $D603 and $D601, which only ever hold $0704 (a
#   RET) and $0280.
name Ace of Aces
cart 887D9F6B
hz 50		; No-Intro regions Europe, Brazil
priority
vector 00 io
start 0003
asm 00003 6   ; the rest of LD HL,$C000 at $0001; LD A,(HL); AND $E0; OR $08
    ld hl,$c000
    nop
    nop
    nop
endasm
asm 0022C 4   ; EI; HALT; HALT; HALT: the rate check, with the 50 Hz result
    xor a
    jp $0256
endasm
asm 04D24 4   ; LD C,$BE; JP (IX): the unrolled name table blocks, in page 0
    rst $00
    db far_io, pg_ntblk, ent_ntblk
endasm
asm 04D78 5   ; LD HL,$CE16; LD B,$80: the repeated blocks from $CE16, in page 0
    rst $00
    db far_io, pg_ntrep, ent_ntrep
    nop
endasm
asm 00020 2   ; IM 1 -> IM 2
    im 2
endasm
site 00009   ; OUT ($3E),A
site 0000D   ; OUT ($3F),A
site 0003C   ; IN A,($BF)
site 008D2   ; OUT ($BE),A
site 008D8   ; OUT ($BE),A
site 00958   ; OUT ($3F),A
site 0095A   ; IN A,($DC)
site 00AB3   ; OUT ($BE),A
site 00AB7   ; OUT ($BE),A
site 00AC0   ; OUT ($BE),A
site 00AC4   ; OUT ($BE),A
site 01836   ; OUT ($BE),A
site 0183C   ; OUT ($BE),A
site 021A1   ; OUT ($BE),A
site 021A7   ; OUT ($BE),A
site 021D4   ; OUT ($BE),A
site 021D8   ; OUT ($BE),A
site 021E1   ; OUT ($BE),A
site 021EF   ; OUT ($BE),A
site 04CD8   ; OUT ($BF),A
site 04CDE   ; OUT ($BF),A
site 04D2A   ; OUTI
site 04D30   ; OUTI
site 04D36   ; OUTI
site 04D3C   ; OUTI
site 04D42   ; OUTI
site 04D48   ; OUTI
site 04D4E   ; OUTI
site 04D54   ; OUTI
site 04D5A   ; OUTI
site 04D60   ; OUTI
site 04D66   ; OUTI
site 04D6C   ; OUTI
site 04D7D   ; OUTI
site 04EEA   ; OUT ($3F),A
site 04EEC   ; IN A,($DC)
site 05B22   ; OUT ($BF),A
site 05B28   ; OUT ($BF),A
site 05B2F   ; OUTI
site 06010   ; OUT ($BE),A
site 06016   ; OUT ($BE),A
site 0605D   ; OUT ($BE),A
site 06062   ; OUT ($BE),A
site 06083   ; OUT ($BF),A
site 0608D   ; OUT ($BF),A
site 060A7   ; OUT ($BE),A
site 060AE   ; OUT ($BE),A
site 060BC   ; OUT ($BE),A
site 060CA   ; OUT ($BF),A
site 060D0   ; OUT ($BF),A
site 060F1   ; OUT ($BF),A
site 060F8   ; OUT ($BF),A
site 060FC   ; OUT ($BE),A
site 06106   ; OUT ($BF),A
site 0610D   ; OUT ($BF),A
site 06113   ; OUT ($BE),A
site 06172   ; OUT ($BE),A
site 06178   ; OUT ($3F),A
site 0617A   ; IN A,($DC)
site 06205   ; OTIR
site 0620A   ; IN A,($DD)
site 06224   ; OTIR
site 0623C   ; IN A,($BE)
site 062EF   ; OUT ($BE),A
site 062F4   ; OUT ($BE),A
site 062F9   ; OUT ($BE),A
site 062FE   ; OUT ($BE),A
site 06361   ; OUT ($BE),A
site 06368   ; OUT ($BE),A
site 0636D   ; OUT ($BE),A
site 0637A   ; OUT ($BE),A
site 0638A   ; OUT ($BE),A
site 063BC   ; OUT ($BE),A
site 063C3   ; OUT ($BE),A
site 0667C   ; OUT ($BF),A
site 06680   ; OUT ($BF),A
site 0668A   ; OUTI
site 0668C   ; OUTI
site 0668E   ; OUTI
site 06690   ; OUTI
site 06692   ; OUTI
site 06694   ; OUTI
site 06696   ; OUTI
site 06698   ; OUTI
site 0669A   ; OUTI
site 0669C   ; OUTI
site 0669E   ; OUTI
site 066A0   ; OUTI
site 066A2   ; OUTI
site 066A4   ; OUTI
site 066A6   ; OUTI
site 066A8   ; OUTI
site 066AA   ; OUTI
site 066AC   ; OUTI
site 066AE   ; OUTI
site 066B0   ; OUTI
site 066B2   ; OUTI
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
site 066F4   ; OUTI
site 066F6   ; OUTI
site 066F8   ; OUTI
site 066FA   ; OUTI
site 066FC   ; OUTI
site 066FE   ; OUTI
site 06700   ; OUTI
site 06702   ; OUTI
site 06704   ; OUTI
site 06706   ; OUTI
site 06708   ; OUTI
site 0670C   ; OUT ($BF),A
site 0670F   ; OUT ($BF),A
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
site 06741   ; OUTI
site 06743   ; OUTI
site 06745   ; OUTI
site 06747   ; OUTI
site 06749   ; OUTI
site 0674B   ; OUTI
site 0674D   ; OUTI
site 0674F   ; OUTI
site 06751   ; OUTI
site 06753   ; OUTI
site 06755   ; OUTI
site 06757   ; OUTI
site 06759   ; OUTI
site 0675B   ; OUTI
site 0675D   ; OUTI
site 0675F   ; OUTI
site 06761   ; OUTI
site 06763   ; OUTI
site 06765   ; OUTI
site 06767   ; OUTI
site 06769   ; OUTI
site 0676B   ; OUTI
site 0676D   ; OUTI
site 0676F   ; OUTI
site 06771   ; OUTI
site 06773   ; OUTI
site 06775   ; OUTI
site 06777   ; OUTI
site 06779   ; OUTI
site 0677B   ; OUTI
site 0677D   ; OUTI
site 0677F   ; OUTI
site 06781   ; OUTI
site 06783   ; OUTI
site 06785   ; OUTI
site 06787   ; OUTI
site 06789   ; OUTI
site 0678B   ; OUTI
site 0678D   ; OUTI
site 0678F   ; OUTI
site 06791   ; OUTI
site 06793   ; OUTI
site 06795   ; OUTI
site 06797   ; OUTI
site 06799   ; OUTI
site 0679B   ; OUTI
site 0679D   ; OUTI
site 0679F   ; OUTI
site 067A1   ; OUTI
site 067A3   ; OUTI
site 067A5   ; OUTI
site 067A7   ; OUTI
site 067A9   ; OUTI
site 067AB   ; OUTI
site 067AD   ; OUTI
site 067AF   ; OUTI
site 067B1   ; OUTI
site 067B3   ; OUTI
site 067B5   ; OUTI
site 067B7   ; OUTI
site 067B9   ; OUTI
site 067BB   ; OUTI
site 067BD   ; OUTI
site 067BF   ; OUTI
site 067C1   ; OUTI
site 067C3   ; OUTI
site 067C5   ; OUTI
site 067C7   ; OUTI
site 067C9   ; OUTI
site 067CB   ; OUTI
site 067CD   ; OUTI
site 067CF   ; OUTI
site 067D1   ; OUTI
site 067D3   ; OUTI
site 067D5   ; OUTI
site 067D7   ; OUTI
site 067D9   ; OUTI
site 067DB   ; OUTI
site 067DD   ; OUTI
site 067DF   ; OUTI
site 067E1   ; OUTI
site 067E3   ; OUTI
site 067E5   ; OUTI
site 067E7   ; OUTI
site 067E9   ; OUTI
site 067EB   ; OUTI
site 067ED   ; OUTI
site 067EF   ; OUTI
site 067F1   ; OUTI
site 067F3   ; OUTI
site 067F5   ; OUTI
site 067F7   ; OUTI
site 067F9   ; OUTI
site 067FB   ; OUTI
site 067FD   ; OUTI
site 067FF   ; OUTI
site 06801   ; OUTI
site 06803   ; OUTI
site 06805   ; OUTI
site 06807   ; OUTI
site 06809   ; OUTI
site 0680B   ; OUTI
site 0680D   ; OUTI
site 0680F   ; OUTI
site 06811   ; OUTI
site 06834   ; OUT ($BF),A
site 06839   ; OUT ($BF),A
site 06842   ; OUTI
site 06844   ; OUTI
site 06846   ; OUTI
site 06848   ; OUTI
site 0684A   ; OUTI
site 0684C   ; OUTI
site 0684E   ; OUTI
site 06850   ; OUTI
site 06852   ; OUTI
site 06854   ; OUTI
site 06856   ; OUTI
site 06858   ; OUTI
site 0685A   ; OUTI
site 0685C   ; OUTI
site 0685E   ; OUTI
site 06860   ; OUTI
site 06862   ; OUTI
site 06864   ; OUTI
site 06866   ; OUTI
site 06868   ; OUTI
site 0686A   ; OUTI
site 0686C   ; OUTI
site 0686E   ; OUTI
site 06870   ; OUTI
site 06872   ; OUTI
site 06874   ; OUTI
site 06876   ; OUTI
site 06878   ; OUTI
site 0687A   ; OUTI
site 0687C   ; OUTI
site 0687E   ; OUTI
site 06880   ; OUTI
site 322E1   ; OUT ($7F),A
site 32305   ; OUT ($7F),A
site 32329   ; OUT ($7F),A
site 32344   ; OUT ($7F),A
site 32351   ; OUT ($7F),A
site 3235D   ; OUT ($7F),A
site 3236C   ; OUT ($7F),A
mapst 0004A   ; LD ($FFFF),A
mapst 00262   ; LD ($FFFF),A
mapst 00276   ; LD ($FFFF),A
mapst 0029E   ; LD ($FFFF),A
mapst 009FD   ; LD ($FFFF),A
mapst 00A19   ; LD ($FFFF),A
mapst 00A44   ; LD ($FFFF),A
mapst 049D3   ; LD ($FFFF),A
mapst 04CA4   ; LD ($FFFF),A
mapst 04CB0   ; LD ($FFFF),A
mapst 05B09   ; LD ($FFFF),A
mapst 05B19   ; LD ($FFFF),A
mapst 061A4   ; LD ($FFFF),A
mapst 061C8   ; LD ($FFFF),A
mapst 0624F   ; LD ($FFFF),A
mapst 0627D   ; LD ($FFFF),A
mapst 062BB   ; LD ($FFFF),A
mapst 06330   ; LD ($FFFF),A
mapst 0639D   ; LD ($FFFF),A
mapst 063D6   ; LD ($FFFF),A
mapst 06497   ; LD ($FFFF),A
mapst 06602   ; LD ($FFFF),A
mapst 0682D   ; LD ($FFFF),A
mapst 06898   ; LD ($FFFF),A

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Ace of Aces (Europe, Brazil).cht, "Unlimited Ammo": RAM $D488 is a flag that the firing
# and bomb routines read; while it is 1 they skip the decrement of the round count. The
# damage routine also reads it
poke "Infinite ammo"
ar 00D4-8801
endpoke

page 0 ntblk ntrep
; ntblk: from $4D24, in place of LD C,$BE; JP (IX). IX is the entry into the twelve
; 6-byte blocks at $4D28-$4D6F (LD B,$80; OUTI; DJNZ), $4D70 for none, HL the source.
; Writes the (($4D70 - IX) / 6) * 64 bytes from HL to VRAM at vdp_addr with one
; jt_vwrite call, then returns to $4D70 with the registers the blocks leave: HL after
; the last byte, B = 0, C = $BE; A, DE, IX and IY as at the site.
ntblk:  ld (sv_hl),hl
        ld (sv_de),de
        ld (sv_af),a
        push ix
        pop de
        ld hl,$4D70
        or a
        sbc hl,de               ; HL = 6 * blocks (0 to 72)
        ld a,l
        ld c,0
.div:   or a
        jr z,.got
        sub 6
        inc c
        jr .div
.got:   ld hl,(sv_hl)
        ld a,c
        or a
        call nz,blocks          ; C runs of 64 bytes from HL; HL after them
        ld de,(sv_de)
        ld a,(sv_af)
        ld bc,$00BE
        jr retto
; ntrep: from $4D78, in place of LD HL,$CE16; LD B,$80. Writes A blocks of 64 bytes
; (0 means 256) from $CE16 to VRAM at vdp_addr with one jt_vwrite call, then returns to
; the RET at $4D84 with the registers the loop leaves: HL after the last byte, B = 0,
; A = 0, Z set; C, DE, IX and IY as at the site.
ntrep:  ld (sv_de),de
        ld (sv_c),bc
        ld hl,$CE16
        ld c,a
        call blocks
        ld de,(sv_de)
        ld bc,(sv_c)
        ld b,0
        xor a
        ld (sv_hl),hl
        ld hl,$4D84
        jr retto2
; blocks: C runs (0 means 256) of 64 bytes from HL to VRAM at vdp_addr. Returns HL =
; HL + C * 64. Keeps IX and IY.
blocks: push ix
        push iy
        ld (sv_src),hl
        ld a,c
        ld (sv_n),a
        ld de,(vdp_addr)
        ld b,64
        ld ix,64
        ld iy,64
        xor a                   ; the source as the game sees it
        call jt_vwrite
        pop iy
        pop ix
        ld a,(sv_n)
        ld l,a
        ld h,0
        or a
        jr nz,.n
        inc h                   ; 0 means 256 runs
.n:     add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl               ; runs * 64
        ld de,(sv_src)
        add hl,de
        ret
; retto: return to $4D70 with HL from sv_hl. retto2: return to HL with HL from sv_hl.
; The return after the site is the third word on the stack.
retto:  ld hl,$4D70
retto2: ex af,af'
        push de
        ex de,hl
        ld hl,6                 ; past the pushed DE, the runtime return and the page word
        add hl,sp
        ld (hl),e
        inc hl
        ld (hl),d
        pop de
        ex af,af'
        ld hl,(sv_hl)
        ret
sv_hl:  dw 0
sv_de:  dw 0
sv_c:   dw 0
sv_src: dw 0
sv_af:  db 0
sv_n:   db 0
endpage
