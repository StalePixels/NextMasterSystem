; Fire & Forget II: register 8 for every line, as the game's line interrupt
; handler (copied from ROM $3B38 to $CD77 at start) sets it. Called once a
; frame by the runtime with HL = table of 192 bytes to fill, IX = the
; runtime's copy of VDP registers 0-10, game RAM at $C000. Carry set on
; return: the table is valid.
;
; The frame handler ($390A) writes register 10 = $17, register 8 = 0 and
; ($C1A1) = 0. The routine runs the VDP's line counter over lines 0-191: the
; counter starts each picture at register 10; on a line where it is 0 it
; reloads from register 10 and gives an event, else it counts down. At an
; event on line E the handler reads the V counter (E):
; - E < $8C: register 10 = ($DD00 + n), register 8 = ($DD08 + n), n = ($C1A1),
;   then n + 1;
; - E >= $8C: register 8 = ($DE00 + (E - $8F) mod 256); register 10 stays.
; Each write shows from line E + 1. Before the first event the lines show the
; frame handler's H, 0. ($C807) is 0 only while the road is on the screen
; (cleared at $01FB, set at $352F and $36DD by the screen loaders); the frame
; handler draws the road ($3AF8) only then. Other screens get no table.
		org $3C00
		or a
		bit 4,(ix+0)		; line interrupts off: no table
		ret z
		ld a,($C807)		; not the road screen: no table
		or a
		ret nz
		push ix
		ld a,(ix+10)
		ld c,a			; C = line counter
		ld d,a			; D = register 10
		ld e,0			; E = n, the band index
		ld ixl,0		; IXL = H shown on the line
		ld b,192		; B = lines left; line y = 192 - B
.line:		ld a,ixl
		ld (hl),a
		inc hl
		ld a,c
		or a
		jr z,.event
		dec c
		djnz .line
		jr .done
.event:		ld c,d			; reload
		ld a,192
		sub b			; A = E, this line
		cp $8C
		jr nc,.road
		push hl
		ld h,$DD
		ld l,e
		ld d,(hl)		; register 10 = ($DD00 + n)
		ld a,l
		add a,8
		ld l,a
		ld a,(hl)		; register 8 = ($DD08 + n)
		ld ixl,a
		pop hl
		inc e
		djnz .line
		jr .done
.road:		sub $8F
		push hl
		ld l,a
		ld h,$DE
		ld a,(hl)		; register 8 = ($DE00 + E - $8F)
		ld ixl,a
		pop hl
		djnz .line
.done:		pop ix
		scf
		ret
