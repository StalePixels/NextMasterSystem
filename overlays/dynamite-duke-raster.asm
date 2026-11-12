; Dynamite Duke: register 8 for every line in the attract demo and in play, as
; the game's interrupt handler sets it. Called once a frame by the runtime
; (rast_frame in fw3.asm) with HL = table of 192 bytes to fill, IX = the
; runtime's copy of VDP registers 0-10, game RAM at $C000. Carry set on
; return: the table is valid.
;
; In game states 2 (attract demo) and 4 (play), ($C200), the frame handler's
; register writes ($01A8, $01D8) set H = 0 for the status bar and register
; 10 = $1E, and the line routine ($00AB, $00E6) writes register 8 =
; -($C902) at line 30 for the playfield, then turns line interrupts off.
; The Master System shows the playfield's H from line 32. The runtime
; delivers the write about 1.5 lines late, so line 32 showed H = 0 and line
; 33 changed partway along. The table gives H = 0 for lines 0-31 and
; -($C902) for lines 32-191.
; Any other time (another state, line interrupts off, or register 10 not
; $1E) the table is not valid. With the table valid the game gets no line
; interrupts; the line routine only writes registers 8 and 0, and no code
; waits for a line event.
		org $3C00
		ld a,($C200)		; the demo or play only
		cp 2
		jr z,.st
		cp 4
		jr z,.st
.no:		or a
		ret
.st:		bit 4,(ix+0)		; line interrupts off: no table
		jr z,.no
		ld a,(ix+10)		; not the status bar split: no table
		cp $1E
		jr nz,.no
		xor a			; lines 0-31: the status bar, H = 0
		ld b,32
.bar:		ld (hl),a
		inc hl
		djnz .bar
		ld a,($C902)		; lines 32-191: the playfield's H
		neg
		ld b,160
.pf:		ld (hl),a
		inc hl
		djnz .pf
		scf
		ret
