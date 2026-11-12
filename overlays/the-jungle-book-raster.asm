; The Jungle Book: register 8 for every line of the elephant ride, as the
; game's line interrupt handler sets it. Called once a frame by the runtime
; (rast_frame in fw3.asm) with HL = table of 192 bytes to fill, IX = the
; runtime's copy of VDP registers 0-10, game RAM at $C000. Carry set on
; return: the table is valid.
;
; The ride ($75AA) sets register 10 = $0F and turns line interrupts on. The
; table at $DA00 has a 7-byte record per band, its H at +3. The line handler
; ($05AC) reads the V counter, adds $10 and writes register 8 from the record
; that the sum picks: with the events at lines 15, 31, ... the reads give $0F,
; $1F, ... The frame handler ($059F) writes ($DA03) and the main loop ($07C4)
; writes register 8 again before the picture; then the main loop moves the
; records for the coming picture, before this routine runs. On a Master
; System each write shows from the line after the one it comes in: the writes
; come at lines 16, 32, 48, 64, 80, 96 (97 in some frames), 113, 129 and 145,
; as the handler's compares take longer for the lower bands. So lines 0-16
; show the last register 8 write, lines 17-32 ($DA0A), 33-48 ($DA11), 49-64
; ($DA18), 65-80 ($DA1F), 81-96 ($DA26), 97-113 ($DA2D), 114-129 ($DA34),
; 130-145 ($DA42) and 146-191 ($DA49).
; On the Next the handler reads the V counter 2 lines later ($11, $21, ...),
; so each event took the next band's record, and its write came 2 lines late.
; Any other time (line interrupts off, or register 10 not $0F) the table is
; not valid. With the table valid the game gets no line interrupts; its line
; handler only writes register 8 and ($C80C), which no code reads, and no
; code waits for a line event.
		org $3C00
		or a
		bit 4,(ix+0)		; line interrupts off: no table
		ret z
		ld a,(ix+10)		; not the ride's bands: no table
		cp $0F
		jr z,.go
		or a
		ret
.go:		ld a,(ix+8)		; lines 0-16: the last register 8 write
		ld b,17
.top:		ld (hl),a
		inc hl
		djnz .top
		ld de,.bands		; then per band: lines, record's H
.band:		ld a,(de)
		or a
		jr z,.end
		ld b,a
		inc de
		ld a,(de)
		ld c,a
		inc de
		ld a,(de)
		inc de
		push de
		ld d,a
		ld e,c
		ld a,(de)		; the record's H
		pop de
.line:		ld (hl),a
		inc hl
		djnz .line
		jr .band
.end:		scf
		ret
.bands:		db 16
		dw $DA0A		; lines 17-32
		db 16
		dw $DA11		; 33-48
		db 16
		dw $DA18		; 49-64
		db 16
		dw $DA1F		; 65-80
		db 16
		dw $DA26		; 81-96
		db 17
		dw $DA2D		; 97-113
		db 16
		dw $DA34		; 114-129
		db 16
		dw $DA42		; 130-145
		db 46
		dw $DA49		; 146-191
		db 0
