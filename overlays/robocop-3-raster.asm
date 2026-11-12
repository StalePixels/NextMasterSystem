; RoboCop 3: register 8 for every line, as the game's line interrupt handler
; sets it. Called once a frame by the runtime (rast_frame in fw3.asm) with
; HL = table of 192 bytes to fill, IX = the runtime's copy of VDP registers
; 0-10, game RAM at $C000. Carry set on return: the table is valid.
;
; Register 10 is $97: the line interrupt comes at line 151. With $CE3A set and
; $CE12 clear, the handler ($0B9B) writes register 8 = 0 there, so the status
; bar (lines 152-191) does not scroll, and writes $D0 into sprite 0's Y in the
; sprite table at $1F00, which ends the sprite list for those lines. The frame
; handler ($0A87) writes register 8 = ($CD95) for the play area when $CE66
; bit 1 is set; else the play area keeps the 0 of the split.
; Any other time the table is not valid and the game gets its line events:
; line interrupts off; frame interrupts off (screen changes, where the line
; interrupt's entry finds the frame flag and runs the frame handler, the
; game's only frame tick); $CE3A clear; or $CE12 set, where the handler at
; $0BB5 turns the display off for some lines.
		org $3C00
		or a
		bit 4,(ix+0)		; line interrupts off: no table
		ret z
		bit 5,(ix+1)		; frame interrupts off: the line interrupt is the
		ret z			; game's frame tick (its handler reads the frame flag)
		ld a,($CE3A)
		or a
		ret z
		ld a,($CE12)
		or a
		ret nz
		ld a,($CE66)
		and $02
		jr z,.top
		ld a,($CD95)
.top:		ld b,152		; lines 0-151: the play area
.l1:		ld (hl),a
		inc hl
		djnz .l1
		xor a
		ld b,40			; lines 152-191: the status bar
.l2:		ld (hl),a
		inc hl
		djnz .l2
		scf
		ret
