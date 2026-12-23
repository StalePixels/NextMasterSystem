# Running Battle (Europe, Brazil) (En), CRC32 1FDAE719, 256K, Sega mapper.
#
# Drafted by tools/mkspec.py from the sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector: $0000-$0002 (DI; IM 1) becomes the io vector, and the game starts at
#   $0003. The game has no RST $00 and no jump or call to $0000 of its own.
# - The scan from the vectors reaches banks 0, 1 and 15. Slot 2 holds bank 2 except inside the
#   bank routines $02B8 and $02C3 and the interrupt handler's sound call (bank 15), so the main
#   loop's calls into slot 2 ($1641-$165C, $4425 and the others the summary lists) are bank 2.
#   A rescan with those entry points and the bank 0 library routines that no scanned path
#   names (the VDP routines $0373-$0D7C) gives the sites below.
# - $0021 and $0024 are the RST $20 routine (set the VDP address from DE). The game never runs
#   RST $20, but the bytes are code; they are patched.
# - $02C3 sets the default slot 2 bank ($C011 and $C015, then $FFFF at $02CD).
# - $0A6E, $0A71 and $0A74 write the same bank to $FFFF three times.
# - The title and the intro's city scene split the screen with a line interrupt: the frame
#   event writes register 8 for the top and register 10 = ($C009), and the line event ($010D)
#   writes register 8 from $C007 for the band below. The reference writes it in the event's
#   line (NM_CRAMLOG: line 128 on the title, 111 in the city scene), so the band starts on the
#   line after. hsplit gives the band its own map columns; without it the title's band showed
#   the map columns of H 0.
# - Through the runtime the register 8 write landed 1.5 lines late, and the line after the
#   reference's write line showed part of the band at the top's H. The four values the game
#   stores in $C009 ($028A, $43BF, $471F and bank 2 $8B05) are 5 lower, so the event comes 5
#   lines early, and a cave over the line event's register 8 write ($010D-$011C) far-calls page
#   0: lw1 does the $C009 test and loads $C007, and lw2, between the two bytes of the write,
#   waits until the Next draws line ($C009) + 3, then about 600 cycles more, so the X change
#   lands after the right edge of the reference's write line.
# - $03E8 copies BC bytes from HL to the VRAM address in DE with interrupts off, one OUT a byte
#   ($03F3-$03FA). In play one call took about 430,000 cycles (about 76% of a frame), and the
#   picture could show a tile row half converted. A cave at $03E9 far-calls page 1 vcopy, which
#   copies with jt_vwrite, 256 bytes a call; the sites $03EA, $03EF and $03F4 are gone with it.
# - The status bar: bank 2 $AEE1 writes the player's energy bar (name table row 0, $382A) and
#   $AFD1 the enemy's (row 1, $386A), 10 tiles each, one call to $03AB a tile. A Master System
#   reaches them on lines 45-145, below the bars; the Next can reach them while it draws the
#   bars, and the bar showed torn for a frame. Caves at $AEE1 and $AFD1 far-call page 0 bar1 and
#   bar2, which build the 10 entries and write them with one jt_vwrite once the Next draws no
#   line of rows 0 and 1.
name Running Battle
cart 1FDAE719
hz 50		; No-Intro regions Europe, Brazil
vector 00 io
start 0003
hsplit
poke 0028B 97 92     ; register 10, power-on ($028A)
poke 043C0 80 7B     ; register 10, title ($43BF)
poke 04720 6F 6A     ; register 10, play ($471F)
poke 08B06 A0 9B     ; register 10, bank 2 $8B05
asm 0010D 16         ; the line event's register 8 write $010D-$011C: page 0 lw1 and lw2
    rst $00
    db far_io, pg_lw1, ent_lw1
    jr z,$011D
    rst $00
    db 5                    ; OUT ($BF),A: the band's H
    rst $00
    db far_io, pg_lw2, ent_lw2
    rst $00
    db 5                    ; OUT ($BF),A: register 8
endasm
asm 003E9 21         ; the VRAM copy $03E9-$03FD after its DI: page 1 vcopy
    rst $00
    db far_io, pg_vcopy, ent_vcopy
    ei
    ret
endasm
asm 0AEE1 9          ; bank 2 $AEE1-$AEE9, the player's energy bar loop: page 0 bar1
    di
    rst $00
    db far_io, pg_bar1, ent_bar1
    ei                      ; as $03AB's EI after the loop's last tile
    jp $AF41
endasm
asm 0AFD1 9          ; bank 2 $AFD1-$AFD9, the enemy's energy bar loop: page 0 bar2
    di
    rst $00
    db far_io, pg_bar2, ent_bar2
    ei
    jp $B031
endasm
mapst 000B5   ; LD ($FFFF),A
mapst 000F4   ; LD ($FFFF),A
mapst 000FD   ; LD ($FFFF),A
mapst 00201   ; LD ($FFFC),A
mapst 00212   ; LD ($FFFD),A
mapst 0021C   ; LD ($FFFE),A
mapst 00226   ; LD ($FFFF),A
mapst 0026D   ; LD ($FFFD),A
mapst 00277   ; LD ($FFFE),A
mapst 00281   ; LD ($FFFF),A
mapst 00297   ; LD ($FFFF),A
mapst 002A1   ; LD ($FFFF),A
mapst 002BE   ; LD ($FFFF),A
mapst 002DB   ; LD ($FFFF),A
mapst 00A6E   ; LD ($FFFF),A
mapst 00A71   ; LD ($FFFF),A
mapst 00A74   ; LD ($FFFF),A
mapst 002CD   ; LD ($FFFF),A
site 00021   ; OUT ($BF),A
site 00024   ; OUT ($BF),A
site 00073   ; IN A,($BF)
site 0007D   ; OUT ($DE),A
site 0007F   ; IN A,($DC)
site 00081   ; IN A,($DD)
site 000BE   ; OUT ($BF),A
site 000C2   ; OUT ($BF),A
site 000CB   ; OUT ($BF),A
site 000CF   ; OUT ($BF),A
site 000D3   ; OUT ($BF),A
site 000D7   ; OUT ($BF),A
site 000DD   ; OUT ($BF),A
site 000E1   ; OUT ($BF),A
site 000E6   ; OUT ($BF),A
site 000EA   ; OUT ($BF),A
site 00120   ; OUT ($BF),A
site 00124   ; OUT ($BF),A
site 00332   ; OUT ($3F),A
site 00334   ; IN A,($DD)
site 0033E   ; OUT ($3F),A
site 00340   ; IN A,($DD)
site 00348   ; OUT ($3F),A
site 00365   ; IN A,($BF)
site 00368   ; OUT ($BF),A
site 00370   ; OUT ($BF),A
site 00375   ; OUT ($BF),A
site 0037A   ; OUT ($BF),A
site 00387   ; OUT ($BF),A
site 0038E   ; OUT ($BF),A
site 00393   ; OUT ($BF),A
site 00398   ; OUT ($BF),A
site 0039D   ; OUT ($BF),A
site 003A2   ; OUT ($BF),A
site 003A7   ; OUT ($BE),A
site 003AD   ; OUT ($BF),A
site 003B2   ; OUT ($BF),A
site 003B7   ; OUT ($BE),A
site 003C0   ; OUT ($BE),A
site 003C9   ; IN A,($BE)
site 003D1   ; IN A,($BE)
site 003D4   ; OUT ($BE),A
site 003D9   ; OUT ($BF),A
site 003DE   ; OUT ($BF),A
site 003E5   ; OTIR
site 003FF   ; OUT ($BF),A
site 00404   ; OUT ($BF),A
site 00409   ; OUT ($BE),A
site 00413   ; OUT ($BF),A
site 00418   ; OUT ($BF),A
site 00424   ; OTIR
site 00428   ; OTIR
site 00430   ; OUT ($BF),A
site 00435   ; OUT ($BF),A
site 0045F   ; OUT ($BE),A
site 00464   ; OUT ($BE),A
site 00469   ; OUT ($BE),A
site 0046E   ; OUT ($BE),A
site 00486   ; IN A,($BE)
site 00492   ; OUT ($BF),A
site 00497   ; OUT ($BF),A
site 0049E   ; OUT (C),B
site 004A9   ; OUT ($BF),A
site 004AE   ; OUT ($BF),A
site 004B3   ; OUT ($BE),A
site 004B9   ; OUT ($BE),A
site 004D3   ; OUT ($BF),A
site 004D7   ; OUT ($BF),A
site 004E7   ; OUT ($BF),A
site 004EB   ; OUT ($BF),A
site 004F8   ; OUT ($BF),A
site 004FC   ; OUT ($BF),A
site 00506   ; OUT ($BF),A
site 0050C   ; OUT ($BF),A
site 0055B   ; OUT ($BE),A
site 00577   ; OUT ($BE),A
site 005C6   ; IN A,($DC)
site 005CD   ; IN A,($DD)
site 005DC   ; IN A,($DC)
site 005EA   ; IN A,($DD)
site 00600   ; IN A,($DD)
site 0060A   ; IN A,($DD)
site 00614   ; IN A,($DC)
site 00624   ; IN A,($DC)
site 0062E   ; IN A,($DC)
site 0063A   ; IN A,($DC)
site 00644   ; IN A,($DC)
site 0064E   ; IN A,($DC)
site 00658   ; IN A,($DC)
site 00662   ; IN A,($DC)
site 00672   ; IN A,($DC)
site 0067C   ; IN A,($DC)
site 00686   ; IN A,($DC)
site 00690   ; IN A,($DD)
site 00707   ; OUT ($BF),A
site 0070B   ; OUT ($BF),A
site 00710   ; OUT ($BE),A
site 00716   ; OUT ($BF),A
site 0071A   ; OUT ($BF),A
site 00721   ; OTIR
site 00763   ; OUT ($BF),A
site 00767   ; OUT ($BF),A
site 0076D   ; OTIR
site 00789   ; OUT ($BF),A
site 0078D   ; OUT ($BF),A
site 00793   ; OTIR
site 00942   ; OUT ($BF),A
site 00947   ; OUT ($BF),A
site 00960   ; OTIR
site 00972   ; OTIR
site 009B8   ; OUT ($BF),A
site 009BD   ; OUT ($BF),A
site 009D7   ; OUT (C),A
site 009E0   ; OUT (C),A
site 009F8   ; OUT ($BF),A
site 009FC   ; OUT ($BF),A
site 00A0D   ; OTIR
site 00A11   ; OUT ($BF),A
site 00A15   ; OUT ($BF),A
site 00A1B   ; OTIR
site 00A1F   ; OUT ($BF),A
site 00A23   ; OUT ($BF),A
site 00A3A   ; OTIR
site 00A48   ; OUT ($BF),A
site 00A4C   ; OUT ($BF),A
site 00A55   ; OTIR
site 00A95   ; OUTI
site 00A97   ; OUTI
site 00AAA   ; OTIR
site 00AB0   ; OTIR
site 00B5A   ; OUT ($BF),A
site 00B5F   ; OUT ($BF),A
site 00B69   ; OUT (C),L
site 00B6B   ; OUT (C),H
site 00B6E   ; OUT (C),L
site 00B70   ; OUT (C),H
site 00B79   ; OUT ($BF),A
site 00B7E   ; OUT ($BF),A
site 00B83   ; OUT (C),L
site 00B85   ; OUT (C),H
site 00B88   ; OUT (C),L
site 00B8A   ; OUT (C),H
site 00B9C   ; OUT ($BF),A
site 00BA1   ; OUT ($BF),A
site 00BA5   ; OUT (C),L
site 00BAB   ; OUT (C),H
site 00BB5   ; OUT ($BF),A
site 00BBA   ; OUT ($BF),A
site 00BBF   ; OUT (C),L
site 00BC5   ; OUT (C),H
site 00D04   ; OUT ($BF),A
site 00D09   ; OUT ($BF),A
site 00D20   ; OUT (C),L
site 00D26   ; OUT (C),H
site 00D35   ; OUT (C),L
site 00D3B   ; OUT (C),H
site 00D47   ; OUT ($BF),A
site 00D4C   ; OUT ($BF),A
site 00D5D   ; OUT (C),L
site 00D63   ; OUT (C),H
site 00D72   ; OUT (C),L
site 00D78   ; OUT (C),H
site 00D7E   ; OUT ($BF),A
site 00D83   ; OUT ($BF),A
site 00D93   ; OUT (C),E
site 00D98   ; OUT (C),D
site 00DA9   ; OUT (C),L
site 00DAE   ; OUT (C),H
site 00DB8   ; OUT (C),E
site 00DBD   ; OUT (C),D
site 011E3   ; OUT ($BF),A
site 011E8   ; OUT ($BF),A
site 0121B   ; OUT ($BE),A
site 0124D   ; OUT ($BE),A
site 012A5   ; OUT ($BE),A
site 3C19E   ; OUT ($7F),A
site 3C26A   ; OUT ($7F),A
site 3C401   ; OTIR
site 3C517   ; OUT ($7F),A
site 3C521   ; OUT ($7F),A
site 3C53E   ; OUT ($7F),A
site 3C642   ; OUT ($7F),A
site 3C6CE   ; OUT ($7F),A
site 3C79B   ; OUT ($7F),A
site 3C7A4   ; OUT ($7F),A
site 3C7B4   ; OUT ($7F),A
site 3C811   ; OUT ($7F),A
site 3C82E   ; OUT ($7F),A
page 0 lw1 lw2 bar1 bar2
LW_DLY  equ 46
; lw1: $010D-$0116 up to the first OUT. With ($C009) = 0 (no split), returns Z, and the cave
; goes on at $011D as the game does; else returns NZ with A = ($C007), the band's H.
lw1:    ld a,($C009)
        or a
        ret z
        ld a,($C007)
        ret

; lw2: in the line event, between the two bytes of the register 8 write. Waits while the Next
; draws one of the 16 lines before ($C009) + 3, then LW_DLY x 13 cycles (about 150 pixels), and
; returns A = $88, so the X change lands after the right edge of line ($C009) + 5, the line
; where the reference writes register 8. Runs with interrupts off, as the game's handler. Keeps
; BC, DE, HL.
lw2:    push bc
        push de
        push hl
        ld a,($C009)
        add a,3
        ld e,a
lw_l:   call rdl0
        ld a,h
        or a
        jr nz,lw_x
        ld a,l
        cp e
        jr nc,lw_x
        add a,16
        jr c,lw_l
        cp e
        jr nc,lw_l
lw_x:   ld b,LW_DLY
lw_d:   djnz lw_d
        pop hl
        pop de
        pop bc
        ld a,$88
        ret

; bar1, bar2: the energy bar loops bank 2 $AEE1-$AF40 and $AFD1-$B030, run with interrupts off.
; Tile n (0-9) of the bar is full with v - 2n >= 2, half with v - 2n = 1, else empty; v is
; ($CEB8) for the player and ($CE4F) for the enemy. The 10 entries go to $382A (row 0) or $386A
; (row 1) with one jt_vwrite, when the Next draws a line from 16 to BAR_END - 1, so no line of
; the two rows. Keeps BC, DE, HL, IX, IY; on their own stack.
BAR_END equ 280
bar1:   ld (bsp),sp
        ld sp,bstk
        push bc
        push de
        push hl
        ld a,($CEB8)
        ld bc,$9899             ; B = full tile, C = half tile
        ld hl,$382A
        jr bar
bar2:   ld (bsp),sp
        ld sp,bstk
        push bc
        push de
        push hl
        ld a,($CE4F)
        ld bc,$9FA0
        ld hl,$386A
bar:    push ix
        push iy
        ld (bva),hl
        ld e,a                  ; E = v
        ld d,0                  ; D = 2n
        ld hl,bbuf
b_l:    ld a,e
        sub d
        jr c,b_e
        jr z,b_e
        cp 1
        jr z,b_h
        ld (hl),b
        jr b_n
b_h:    ld (hl),c
        jr b_n
b_e:    ld (hl),$91
b_n:    inc hl
        ld (hl),$01
        inc hl
        inc d
        inc d
        ld a,d
        cp 20
        jr c,b_l
b_w:    call rdl0
        ld a,h
        or a
        jr nz,b_w2
        ld a,l
        cp 16
        jr c,b_w
        jr b_go
b_w2:   ld a,l
        cp BAR_END-256
        jr nc,b_w
b_go:   ld hl,bbuf
        ld de,(bva)
        ld bc,$1401             ; one run of 20 bytes
        ld ix,20
        ld iy,20
        ld a,1                  ; the source as mapped now: the page
        call jt_vwrite
        pop iy
        pop ix
        pop hl
        pop de
        pop bc
        ld sp,(bsp)
        ret
bsp:    dw 0
bva:    dw 0
bbuf:   ds 20
        ds 32
bstk:

; rdl0: HL = the line the Next draws (0 to the frame's last), read twice until both reads
; agree. Changes AF, BC.
rdl0:   ld bc,$243B
r_a:    ld a,$1F
        out (c),a
        inc b
        in l,(c)
        dec b
        ld a,$1E
        out (c),a
        inc b
        in h,(c)
        dec b
        ld a,$1F
        out (c),a
        inc b
        in a,(c)
        dec b
        cp l
        jr nz,r_a
        ld a,h
        and 1
        ld h,a
        ret
endpage
page 1 vcopy
; vcopy: $03E9-$03FB, run with interrupts off after $03E8's DI. Copies BC bytes from HL (as the
; game sees it) to the VRAM address in DE, with one jt_vwrite call for each 256 bytes and one for
; the rest. BC = 0 copies nothing (the game's loop would copy 65,536 bytes; the game never asks
; for that). Leaves HL after the last byte, DE as it was, BC = 0, A = 0 and Z set, as the loop
; ends.
vcopy:  push ix
        push iy
        push de
        ld ix,256
        ld iy,256
vc_l:   ld a,b
        or a
        jr z,vc_last
        push bc
        ld bc,$0001     ; one run of 256 bytes
        xor a
        call jt_vwrite
        pop bc
        inc h
        inc d
        dec b
        jr vc_l
vc_last:
        ld a,c
        or a
        jr z,vc_x
        push bc
        ld b,c          ; one run of C bytes
        ld c,1
        xor a
        call jt_vwrite
        pop bc
        add hl,bc       ; B = 0: HL + C
vc_x:   pop de
        pop iy
        pop ix
        ld bc,0
        xor a
        ret
endpage

# Pokes: codes from the libretro-database cheat catalogue (cht/Sega - Master System -
# Mark III/), CC-BY-SA 4.0: https://github.com/libretro/libretro-database

# Running Battle (Europe, Brazil).cht, "Infinite Lives" (also in the Action Replay file): RAM
# $CEBE is the lives count; held at 4 the count never falls and the game never ends
poke "Infinite lives"
ar 00CE-BE04
endpoke

# Running Battle (Europe, Brazil).cht, "Infinite Health" (also in the Action Replay file): RAM
# $CEB8 is the player's energy bar, held at $0F
poke "Infinite health"
ar 00CE-B80F
endpoke

# Running Battle (Europe, Brazil).cht, "Invulnerability": RAM $CEB9 is the hit protection
# timer, held at $1D; the energy bar stays full
poke "Invincibility"
ar 00CE-B91D
endpoke

# Running Battle (Europe, Brazil).cht, "Enemies Have No Health" (also in the Action Replay
# file): RAM $CE92 is the enemy energy bar, held at 0; the bar stays empty and the enemies
# do not fight the player
poke "Enemies no health"
ar 00CE-9200
endpoke

# Running Battle (Europe).cht (Action Replay), "Always Have Weapon": RAM $CEDB is the weapon in
# hand; 1 to 4 each show a different weapon icon, 0 and 5 show none
poke "Weapon 1 to 4"
ar 00CE-DB??
endpoke

# Running Battle (Europe, Brazil).cht, "Infinite Weapon Ammo On Pick-Up" (also in the Action
# Replay file): RAM $CEE0 is the ammo count, held at $32; it does not fall when firing
poke "Infinite ammo"
ar 00CE-E032
endpoke
