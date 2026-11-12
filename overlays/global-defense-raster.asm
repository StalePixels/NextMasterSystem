; Global Defense: register 8 for every line, as the game's interrupt handler
; sets it. Called once a frame by the runtime (rast_frame in fw3.asm) with
; HL = table of 192 bytes to fill, IX = the runtime's copy of VDP registers
; 0-10, game RAM at $C000. Carry set on return: the table is valid.
;
; The frame handler ($1062) writes register 8 = ($DD85) at $1CE4, before the
; game logic, which then sets ($DD85) for the next frame. With register
; 10 = $B7 the line event comes at line 183, and the line handler ($1133)
; writes register 8 = 0 for the status bar: lines 0-183 show ($DD85) and
; lines 184-191 show H = 0. The runtime delivers that write about 2 lines
; late, so without this table lines 184-185 show the play area's H.
; The routine runs in the vertical blank before the frame handler, so
; ($DD85) holds the value $1CE4 writes for the coming picture.
; Any other time (line interrupts off, or register 10 not $B7) the table is
; not valid. With the table valid the game gets no line interrupts; its line
; handler only writes registers 8 and 10, and no code waits for a line event.
		org $3C00
		or a
		bit 4,(ix+0)		; line interrupts off: no table
		ret z
		ld a,(ix+10)		; not the status bar split: no table
		cp $B7
		jr z,.go
		or a
		ret
.go:		ld a,($DD85)		; lines 0-183: the frame handler's H
		ld b,184
.top:		ld (hl),a
		inc hl
		djnz .top
		xor a			; lines 184-191: the status bar, H = 0
		ld b,8
.bar:		ld (hl),a
		inc hl
		djnz .bar
		scf
		ret
