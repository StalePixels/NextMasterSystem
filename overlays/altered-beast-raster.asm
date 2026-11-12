; Altered Beast: register 8 for every line of the title's wave, as the game's
; line interrupt handler sets it. Called once a frame by the runtime
; (rast_frame) with HL = table of 192 bytes to fill, IX = the runtime's copy
; of VDP registers 0-10, game RAM at $C000. Carry set on return: the table is
; valid.
;
; The title ($02C1) sets bit 3 of $C07E, and the interrupt handler ($05D1)
; then takes the line handler $07B8. The frame part ($080F) sets H 0 and
; register 10 = $0E, so event 0 comes at line 14; it sets register 10 = 0,
; which the counter takes at the next reload, so event 1 comes at line 29 and
; the events after it on every line. Event k (1-111) writes H from the table
; at $C2AC + k ($03FB fills it with +A and -A in turn); event 112 writes H 0
; and register 10 = $C8, and no more events come. On a Master System the
; handler takes more than a line, so the events fall behind the lines: in the
; reference's picture the wave takes 4 events every 5 lines, from line 30, and
; lines 169 and below are not moved (the PUSH START BUTTON text). This routine
; spreads events 1-111 evenly over lines 30-168 and gives H 0 to lines 0-29
; and 169-191.
; Any other time (bit 3 of $C07E clear, or line interrupts off) the table is
; not valid.
		org $3C00
		or a
		bit 4,(ix+0)		; line interrupts off: no table
		ret z
		ld a,($C07E)
		bit 3,a			; not the title's line handler: no table
		ret z
		xor a			; lines 0-29: H 0
		ld b,30
.top:		ld (hl),a
		inc hl
		djnz .top
		ld de,evt		; lines 30-168: the event whose H each line shows
		ld b,139
.wave:		push hl
		ld a,(de)
		ld l,a
		ld h,0
		push de
		ld de,$C2AC
		add hl,de
		ld a,(hl)
		pop de
		pop hl
		ld (hl),a
		inc hl
		inc de
		djnz .wave
		xor a			; lines 169-191: H 0
		ld b,23
.low:		ld (hl),a
		inc hl
		djnz .low
		scf
		ret
; the event (1-111) whose H each of lines 30-168 shows
evt:
		db 1,1,2,3,4,4,5,6,7,8,8,9,10,11,12,12
		db 13,14,15,16,16,17,18,19,20,20,21,22,23,24,24,25
		db 26,27,28,28,29,30,31,32,32,33,34,35,36,36,37,38
		db 39,40,40,41,42,43,44,44,45,46,47,48,48,49,50,51
		db 52,52,53,54,55,56,56,57,58,59,60,60,61,62,63,64
		db 64,65,66,67,68,68,69,70,71,72,72,73,74,75,76,76
		db 77,78,79,80,80,81,82,83,84,84,85,86,87,88,88,89
		db 90,91,92,92,93,94,95,96,96,97,98,99,100,100,101,102
		db 103,104,104,105,106,107,108,108,109,110,111
