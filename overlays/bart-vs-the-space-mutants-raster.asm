; Bart vs. The Space Mutants: the sprite clip window for the status bar. Called once a frame
; by the runtime (rast_frame in fw3.asm) with HL = table of 192 bytes, IX = the runtime's copy
; of VDP registers 0-10, game RAM at $C000. It gives no scroll table (carry clear on return),
; so the runtime keeps its normal copper list, with the hsplit switch for the status bar.
;
; In play ($C495 = 0) the line interrupt ($014B) writes $D0 to VRAM $3F00 at line 167,
; which ends the sprite list for the lines below (the status bar). The overlay moves the
; event to line 163 (register 10 $A3) and holds the game's writes until line 167. The
; runtime draws the sprites of the table on every line, so the routine sets the sprite clip
; window (NextReg $19) to end at line 167, and to the whole picture when there is no split.
; The X range and line 32 as the first line are clip_update's in fw2.asm (192-line mode);
; clip_update writes the window again on a register 0 write or a mode change, and the next
; frame's call puts the split back.
		opt --zxnext
		org $3C00
		bit 1,(ix+0)		; 224-line mode: not this game's; leave it to the runtime
		jr z,.m192
		bit 4,(ix+1)
		jr nz,.ret
.m192:		ld b,223		; B = the last line of the sprite clip window
		bit 4,(ix+0)		; line interrupts off: no split
		jr z,.clip
		ld a,(ix+10)
		cp 191
		jr nc,.clip		; no event in the picture: no split
		ld a,($C495)
		or a
		jr nz,.clip		; the short frame interrupt path: no split
		ld b,32+167		; the split: sprites end at line 167
.clip:		nextreg $1C,%00000010	; reset the sprite clip index
		ld a,(ix+0)
		and $20
		jr z,.c0
		ld a,4
.c0:		add a,16+1
		nextreg $19,a		; over-border units of 2 pixels
		nextreg $19,144
		nextreg $19,32
		ld a,b
		nextreg $19,a
.ret:		or a
		ret
