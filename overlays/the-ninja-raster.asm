; The Ninja: register 8 for every line of the stage with scroll bands
; ($CDC8 = 4), as the game's line interrupt handler sets it. Called once a
; frame by the runtime (rast_frame) with HL = table of 192 bytes to fill,
; IX = the runtime's copy of VDP registers 0-10, game RAM at $C000. Carry
; set on return: the table is valid.
;
; In that stage the frame handler ($0171) writes register 10 = $1B and
; register 8 = ($CD0A) ($0189). The line handler ($01D6) reads the V
; counter: below line $36 it writes register 10 = $0F and points ($CD1D) at
; $CD3A; from line $36 on it writes register 8 = (($CD1D)) and moves the
; pointer on by 2. The events come every 16 lines, the writes at lines 55,
; 71, ... 183, and each shows from the line after its event: lines 0-55
; show ($CD0A), lines 56-71 ($CD3A), 72-87 ($CD3C), ... 168-183 ($CD48)
; and 184-191 ($CD4A).
; Any other time (line interrupts off, or another stage) the table is not
; valid. With the table valid the game gets no line interrupts; nothing but
; the line handler reads ($CD1D), and no code waits for a line event.
		org $3C00
		or a
		bit 4,(ix+0)		; line interrupts off: no table
		ret z
		ld a,($CDC8)		; not the stage with the bands: no table
		cp 4
		jr z,.go
		or a
		ret
.go:		ld a,($CD0A)		; lines 0-55: the frame handler's H
		ld b,56
.top:		ld (hl),a
		inc hl
		djnz .top
		ld de,$CD3A		; lines 56-183: one table value each 16 lines
		ld c,8
.band:		ld a,(de)
		ld b,16
.line:		ld (hl),a
		inc hl
		djnz .line
		inc de
		inc de
		dec c
		jr nz,.band
		ld a,(de)		; lines 184-191: ($CD4A)
		ld b,8
.low:		ld (hl),a
		inc hl
		djnz .low
		scf
		ret
