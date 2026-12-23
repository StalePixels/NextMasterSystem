; Taito Chase H.Q.: register 8 for every line, as the game's line interrupt
; handler (copied from ROM $0533 to $DF00 at start) sets it. Called once a
; frame by the runtime with HL = table of 192 bytes to fill, IX = the
; runtime's copy of VDP registers 0-10, game RAM at $C000. Carry set on
; return: the table is valid.
;
; When ($C04A) is set, the frame handler ($04A9) writes register 10 = $2B and
; register 8 = ($C013). The line event at line 43 sets register 10 = 0, so
; from line 87 on every line has an event: at line 87 + K the handler writes
; register 8 = ($DD00 + K). Each write shows from the line after its event.
; The main loop fills $DD00-$DD2F (from $DD80, at $0AB2) once a step; $DD30
; on stays 0 from the game's RAM clear, so the lines below the road have
; H = 0. With ($C04A) clear the frame handler writes register 10 = $FF and
; there are no line events: no table.
		org $3C00
		or a
		bit 4,(ix+0)		; line interrupts off: no table
		ret z
		ld a,($C04A)		; no road on this screen: no table
		or a
		ret z
		ld a,(ix+8)		; lines 0-87: the frame handler's H
		ld b,88
.top:		ld (hl),a
		inc hl
		djnz .top
		ld de,$DD00		; lines 88-191: one table byte a line
		ld b,104
.road:		ld a,(de)
		ld (hl),a
		inc hl
		inc de
		djnz .road
		scf
		ret
