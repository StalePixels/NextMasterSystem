# Earthworm Jim (Brazil) (En), CRC32 C4D5EFC5, 512K, Sega mapper.
# Drafted by tools/mkspec.py from sitescan output, then decided by hand.
#
# Decisions:
# - No free RST vector ($0008-$0038 are the game's), so $0000 (JP $0200) is the io vector and
#   the game starts at $0200. The game has no RST $00 of its own: the plain scan's RST $00 at
#   $01E3 is a byte of the bit-reverse table at $0100-$01FF, reached only through the far call
#   below.
# - RST $28 is the game's far call: bank in B, address in HL, the old bank put back at $003B.
#   The scanner takes every far call into bank 29, so the plain scan decodes data there as code.
#   The draft came from a scan of a copy of the cart with the JP (HL) at $0034 made RET, with
#   these entry points:
#   - the target of each LD B,n; LD HL,nn; RST $28 in scanned code, as bank:address, found again
#     until no new one came;
#   - 1D:914A, 1D:93D7, 1D:968C, 1D:973A, 1D:9C63: the calls at $7304 and $75A0-$75C0 run with
#     bank $1D in slot 2 ($72D5, $7598, $75A8);
#   - $7738, $7803, $786D: interrupt handlers. $06F4 makes the RAM handler at $C280 a JP to one
#     of them ($3A06, $73FD, $74AD); $070D copies the handler at $0719 back.
#   and the I/O and mapper sites of a 600-second reference run.
# - $091B (page 0, vline): the line handler's V counter read. The handler acts only on the
#   exact lines $6B, $90, $91, $A8 and $A9; $A9 starts the frame work ($075A). On the Next the
#   read came late in runs of events on consecutive lines, so the $90 and $A9 lines never
#   matched and play stayed black. The entry gives the line of the event as the Master System
#   line counter makes it, and moves events past the lines where the handler does nothing.
# - $092E: at line $91 the handler moved the name table to $3000 for the status bar (lines
#   $91 to the bottom), and the frame handler moved it back to $3800 ($00E8). The runtime shows
#   one name table in a picture and rebuilds its maps at each move (about 815,000 cycles), so
#   register 2 stays at $FF: the status bar band shows rows of the $3800 table.
# - $0950: the handler wrote the display off at line $90 and on again at line $91, a black
#   line between the playfield and the status bar while register 2 changes. On the Next each
#   display-on write there took about 835,000 cycles with interrupts off. The display stays on;
#   the black line is not drawn.
# - The stores to $BC00-$BC16 in bank 1 ($4CF5-$5107, $7F18-$7F99) go through HL with H from an
#   object pointer; they are RAM stores, not mapper or cart stores.
# - The RET at $2773 and $278E end a bit reader that moves SP; the RET at $BEF5, $BF14 and
#   $BFA5 in bank 3 return past the caller's caller. All return into scanned code.
# - The palette loads at $538F and $53CF are named nowhere in the cart (verdict unused in
#   data/scan-verdicts.tsv). The plain scan's stores at $B6BE and $B827 in bank 2 and $800A in
#   bank 28 are tables reached through the wrong-bank far call, and the other I/O byte
#   patterns no path reached are graphics (verdict false).
name Earthworm Jim
cart C4D5EFC5
hz 60		; No-Intro region Brazil
vector 00 io
start 0200
asm 00201 2   ; IM 1 -> IM 2
    im 2
endasm
site 0005B   ; OUT ($BE),A
site 000EA   ; OUT ($BF),A
site 000EE   ; OUT ($BF),A
site 00228   ; OTIR
site 002EE   ; IN A,($7E)
site 00329   ; IN A,($7E)
site 0037A   ; IN A,($7E)
site 003E7   ; IN A,($7E)
site 004FB   ; IN A,($7E)
site 0052D   ; OUT ($BF),A
site 00531   ; OUT ($BF),A
site 0055D   ; OUT ($BF),A
site 00561   ; OUT ($BF),A
site 005AA   ; IN A,($7E)
site 005D4   ; OUT ($BF),A
site 005D8   ; OUT ($BF),A
site 005DC   ; OUT ($BF),A
site 005E0   ; OUT ($BF),A
site 005E4   ; OUT ($BF),A
site 005E8   ; OUT ($BF),A
site 00631   ; OUT ($BF),A
site 00635   ; OUT ($BF),A
site 00638   ; OUT ($BF),A
site 0063C   ; OUT ($BF),A
site 006B2   ; OUT ($BE),A
site 006BD   ; OUT ($BE),A
site 006C9   ; IN A,($BE)
site 0071A   ; IN A,($BF)
site 008CA   ; OUT ($BF),A
site 008CE   ; OUT ($BF),A
site 008D2   ; OUT ($BF),A
site 008D6   ; OUT ($BF),A
site 008E1   ; OUT ($BF),A
site 008E5   ; OUT ($BF),A
site 008F8   ; OUT ($BF),A
site 008FC   ; OUT ($BF),A
site 0090E   ; OUT ($BF),A
site 00912   ; OUT ($BF),A
asm 0091B 4   ; IN A,($7E); CP $A8: the line handler's V counter read
    rst $00
    db far_io, pg_vline, ent_vline
endasm
page 0 vline
; The line handler at $091B acts only on exact V counter values ($6B, $90, $91, $A8, $A9).
; On the Next a line event and the handler take more than a line, so in a run of events on
; consecutive lines (register 10 = 0) the read comes one or more lines late. This entry gives
; the line of the event as the Master System line counter makes it: the first event of a
; frame at register 10, each next one at the last one plus register 10 (as it was when the
; event came) plus 1.
; With register 10 = 0 and an event on a line where the handler does nothing, the events up
; to the next line in vl_act are no-ops too (the handler writes register 10 only on those
; lines), so the next event is moved to that line, as ev_program sets one. Play can start a
; frame with register 10 = 0: on the Master System that is an event on every line, which the
; Next cannot take in time.
; A new frame: no next event is due this frame, or the once-a-frame work ran since the last
; event (fw_frames) and the V counter is more than 4 lines before the due line, or it ran
; twice. An event more than 4 lines before the due line in the same frame is the Next line
; interrupt that the runtime set before this entry moved the event: it gets line 0, which the
; handler ignores, and the due event is set again.
; Returns A = the line and the flags of CP $A8. Runtime internals used: vdp_regs ($E03B),
; fw_frames ($E02B), ev_next ($E097), NextReg $23 as ev_program writes it.
vl_next: db 255         ; the line of the next event this frame, 255: none
vl_frm:  db 0           ; fw_frames low byte at the last event
vl_act:  db $6B, $90, $91, $A8, $A9, 255   ; the lines the handler acts on, rising
ev_next equ $E097
vline:
    push bc
    push hl
    rst $00
    db $0A              ; IN A,($7E)
    ld b,a              ; B = the V counter now
    ld a,($E02B)        ; fw_frames, low byte
    ld hl,vl_frm
    ld c,(hl)
    ld (hl),a
    sub c
    ld h,a              ; H = frames of work since the last event
    cp 2
    jr nc,vl_first
    ld a,(vl_next)
    cp 255
    jr z,vl_first
    ld c,a              ; C = the due line
    ld a,b
    add a,4
    jr c,vl_due
    cp c
    jr nc,vl_due
    ld a,h              ; well before the due line
    or a
    jr nz,vl_first      ; after the frame's work: a new frame
    ld a,c              ; the same frame: an early interrupt
    call vl_arm
    ld c,0
    jr vl_out
vl_due:
    ld a,c
    jr vl_have
vl_first:
    ld a,($E045)        ; register 10
vl_have:
    ld c,a              ; C = the line of this event
    ld a,($E045)
    or a
    jr nz,vl_step
    ld hl,vl_act        ; register 10 = 0: is this line one the handler acts on?
vl_chk:
    ld a,(hl)
    cp c
    jr z,vl_step
    inc hl
    cp 255
    jr nz,vl_chk
    ld hl,vl_act        ; no: the next such line after it
vl_find:
    ld a,(hl)
    inc hl
    cp c
    jr c,vl_find
    jr z,vl_find
    cp 255
    jr z,vl_step
    ld l,a
    ld a,b
    inc a
    cp l
    jr nc,vl_step       ; the beam is at it already: leave the event the runtime set
    ld a,l
    ld (vl_next),a
    call vl_arm         ; the next event at that line
    jr vl_out
vl_step:
    ld a,($E045)
    add a,c
    jr c,vl_none
    inc a
    cp 192
    jr c,vl_store
vl_none:
    ld a,255
vl_store:
    ld (vl_next),a
vl_out:
    ld a,c
    pop hl
    pop bc
    cp $a8
    ret
vl_arm:                 ; A = SMS line: the next line event there, as ev_program sets it
    ld (ev_next),a
    inc a
    db $ED,$92,$23      ; NEXTREG $23,A
    ret
endpage
asm 0092E 2   ; LD A,$FD: register 2 at line $91, the status bar's name table ($3000)
    ld a,$ff            ; the playfield's table ($3800): no name table move
endasm
asm 00950 2   ; LD A,$A3: register 1 at line $90, the display off for one line
    ld a,$e3            ; display on
endasm
site 00930   ; OUT ($BF),A
site 00934   ; OUT ($BF),A
site 00937   ; OUT ($BF),A
site 0093B   ; OUT ($BF),A
site 0093F   ; OUT ($BF),A
site 00943   ; OUT ($BF),A
site 0094A   ; OUT ($BF),A
site 0094E   ; OUT ($BF),A
site 00952   ; OUT ($BF),A
site 00956   ; OUT ($BF),A
site 0095A   ; OUT ($BF),A
site 0095E   ; OUT ($BF),A
site 00969   ; OUT ($BF),A
site 0096D   ; OUT ($BF),A
site 0097D   ; OUT ($BF),A
site 00981   ; OUT ($BF),A
site 00991   ; OUT ($BF),A
site 00995   ; OUT ($BF),A
site 012F0   ; OUT ($BF),A
site 012F6   ; OUT ($BF),A
site 012FA   ; OUT ($BE),A
site 01301   ; OUT ($BE),A
site 01305   ; OUT ($BE),A
site 0130C   ; OUT ($BE),A
site 01310   ; OUT ($BE),A
site 01317   ; OUT ($BE),A
site 0131B   ; OUT ($BE),A
site 01322   ; OUT ($BE),A
site 0261A   ; OTIR
site 0266F   ; OUT ($BF),A
site 02674   ; OUT ($BF),A
site 02677   ; OUT ($BE),A
site 026AC   ; OUT ($BF),A
site 026AF   ; OUT ($BF),A
site 026B1   ; IN A,($BE)
site 026B7   ; OUT ($BF),A
site 026BC   ; OUT ($BF),A
site 026BF   ; OUT ($BE),A
site 03585   ; OUT ($BF),A
site 0358A   ; OUT ($BF),A
site 03590   ; OUTI
site 035FB   ; OUT ($BF),A
site 03600   ; OUT ($BF),A
site 03608   ; OUT ($BE),A
site 0360D   ; OUT ($BE),A
site 03612   ; OUT ($BE),A
site 03617   ; OUT ($BE),A
site 0361C   ; OUT ($BE),A
site 03621   ; OUT ($BE),A
site 03626   ; OUT ($BE),A
site 0362B   ; OUT ($BE),A
site 03630   ; OUT ($BE),A
site 03635   ; OUT ($BE),A
site 0363A   ; OUT ($BE),A
site 0363F   ; OUT ($BE),A
site 03644   ; OUT ($BE),A
site 03649   ; OUT ($BE),A
site 0364E   ; OUT ($BE),A
site 03653   ; OUT ($BE),A
site 03658   ; OUT ($BE),A
site 0365D   ; OUT ($BE),A
site 03662   ; OUT ($BE),A
site 03667   ; OUT ($BE),A
site 0366C   ; OUT ($BE),A
site 03671   ; OUT ($BE),A
site 03676   ; OUT ($BE),A
site 0367B   ; OUT ($BE),A
site 03680   ; OUT ($BE),A
site 03685   ; OUT ($BE),A
site 0368A   ; OUT ($BE),A
site 0368F   ; OUT ($BE),A
site 03694   ; OUT ($BE),A
site 03699   ; OUT ($BE),A
site 0369E   ; OUT ($BE),A
site 036A3   ; OUT ($BE),A
site 036A8   ; OUT ($BE),A
site 036AD   ; OUT ($BE),A
site 036B2   ; OUT ($BE),A
site 036B7   ; OUT ($BE),A
site 036BC   ; OUT ($BE),A
site 036C1   ; OUT ($BE),A
site 036C6   ; OUT ($BE),A
site 036CB   ; OUT ($BE),A
site 036D0   ; OUT ($BE),A
site 036D5   ; OUT ($BE),A
site 036DA   ; OUT ($BE),A
site 036DF   ; OUT ($BE),A
site 036E4   ; OUT ($BE),A
site 036E9   ; OUT ($BE),A
site 036EE   ; OUT ($BE),A
site 036F3   ; OUT ($BE),A
site 036F8   ; OUT ($BE),A
site 036FD   ; OUT ($BE),A
site 03702   ; OUT ($BE),A
site 03707   ; OUT ($BE),A
site 0370C   ; OUT ($BE),A
site 03711   ; OUT ($BE),A
site 03716   ; OUT ($BE),A
site 0371B   ; OUT ($BE),A
site 03720   ; OUT ($BE),A
site 03725   ; OUT ($BE),A
site 0372A   ; OUT ($BE),A
site 0372F   ; OUT ($BE),A
site 03734   ; OUT ($BE),A
site 03739   ; OUT ($BE),A
site 0373E   ; OUT ($BE),A
site 03743   ; OUT ($BE),A
site 0374E   ; OUT ($BF),A
site 03753   ; OUT ($BF),A
site 03757   ; OUTI
site 03759   ; OUTI
site 0375B   ; OUTI
site 0375D   ; OUTI
site 0375F   ; OUTI
site 03761   ; OUTI
site 03763   ; OUTI
site 03765   ; OUTI
site 03767   ; OUTI
site 03769   ; OUTI
site 0376B   ; OUTI
site 0376D   ; OUTI
site 0376F   ; OUTI
site 03771   ; OUTI
site 03773   ; OUTI
site 03775   ; OUTI
site 03777   ; OUTI
site 03779   ; OUTI
site 0377B   ; OUTI
site 0377D   ; OUTI
site 0377F   ; OUTI
site 03781   ; OUTI
site 03783   ; OUTI
site 03785   ; OUTI
site 03787   ; OUTI
site 03789   ; OUTI
site 0378B   ; OUTI
site 0378D   ; OUTI
site 0378F   ; OUTI
site 03791   ; OUTI
site 03793   ; OUTI
site 03795   ; OUTI
site 03A2C   ; OUT ($BF),A
site 03A30   ; OUT ($BF),A
site 03B0D   ; OUT ($BE),A
site 03E77   ; OUT ($BE),A
site 03E7A   ; OUT ($BE),A
site 03EAE   ; OUT ($BE),A
site 03EB1   ; OUT ($BE),A
site 03EE0   ; OUT ($BE),A
site 03EE5   ; OUT ($BE),A
site 03EFF   ; OUT ($BE),A
site 03F04   ; OUT ($BE),A
site 052A2   ; OUT ($BF),A
site 052A6   ; OUT ($BF),A
site 052AB   ; OUT ($BE),A
site 052B0   ; OUT ($BF),A
site 052B4   ; OUT ($BF),A
site 052BA   ; OUT ($BE),A
site 052C7   ; OUT ($BE),A
site 052CE   ; OUT ($BF),A
site 052D2   ; OUT ($BF),A
site 052DA   ; OUT ($BE),A
site 05300   ; OUT ($BF),A
site 05305   ; OUT ($BF),A
site 05308   ; OUT ($BE),A
site 0530B   ; OUT ($BE),A
site 05315   ; OUT ($BF),A
site 0531A   ; OUT ($BF),A
site 05320   ; OUT ($BE),A
site 0532A   ; OUT ($BF),A
site 05330   ; OUT ($BF),A
site 05334   ; OUT ($BE),A
site 05342   ; OUT ($BF),A
site 05348   ; OUT ($BF),A
site 0534D   ; OUT ($BE),A
site 05360   ; OUT ($BF),A
site 05364   ; OUT ($BF),A
site 05368   ; OUT ($BF),A
site 0536C   ; OUT ($BF),A
site 05378   ; IN A,($7E)
site 05380   ; OUT ($BF),A
site 05384   ; OUT ($BF),A
site 05388   ; OUT ($BF),A
site 0538C   ; OUT ($BF),A
site 053BC   ; OUT ($BF),A
site 053C1   ; OUT ($BF),A
site 0540B   ; IN A,($DC)
site 07486   ; OUT ($BF),A
site 0748A   ; OUT ($BF),A
site 0748E   ; OUT ($BF),A
site 07492   ; OUT ($BF),A
site 074B8   ; OUT ($BF),A
site 074BC   ; OUT ($BF),A
site 074E7   ; OUT ($BF),A
site 074EB   ; OUT ($BF),A
site 074EF   ; OUT ($BF),A
site 074F3   ; OUT ($BF),A
site 0773C   ; IN A,($BF)
site 07745   ; OUT ($BF),A
site 07749   ; OUT ($BF),A
site 07754   ; OUT ($BF),A
site 07758   ; OUT ($BF),A
site 077A0   ; IN A,($DC)
site 077C8   ; OUT ($BF),A
site 077CC   ; OUT ($BF),A
site 077F2   ; OUT ($BF),A
site 077F7   ; OUT ($BF),A
site 077FC   ; OUT ($BF),A
site 07800   ; OUT ($BF),A
site 07807   ; IN A,($BF)
site 07836   ; OUT ($BF),A
site 0783D   ; OUT ($BF),A
site 07843   ; OUT ($BF),A
site 07847   ; OUT ($BF),A
site 07871   ; IN A,($BF)
site 0788D   ; OUT ($BF),A
site 07891   ; OUT ($BF),A
site 07894   ; OUT ($BF),A
site 07898   ; OUT ($BF),A
site 07A30   ; OUT ($BE),A
site 07A35   ; OUT ($BE),A
site 07A3A   ; OUT ($BE),A
site 07A3F   ; OUT ($BE),A
site 07A44   ; OUT ($BE),A
site 07A49   ; OUT ($BE),A
site 07A4E   ; OUT ($BE),A
site 07A53   ; OUT ($BE),A
site 07A58   ; OUT ($BE),A
site 07A5D   ; OUT ($BE),A
site 07A62   ; OUT ($BE),A
site 07A67   ; OUT ($BE),A
site 07A6C   ; OUT ($BE),A
site 07A71   ; OUT ($BE),A
site 07A76   ; OUT ($BE),A
site 07A7B   ; OUT ($BE),A
site 07B09   ; OUT ($BE),A
site 07B0E   ; OUT ($BE),A
site 07B13   ; OUT ($BE),A
site 07B18   ; OUT ($BE),A
site 07B1D   ; OUT ($BE),A
site 07B22   ; OUT ($BE),A
site 07B27   ; OUT ($BE),A
site 07B2C   ; OUT ($BE),A
site 07B31   ; OUT ($BE),A
site 07B36   ; OUT ($BE),A
site 07B3B   ; OUT ($BE),A
site 07B40   ; OUT ($BE),A
site 07B45   ; OUT ($BE),A
site 07B4A   ; OUT ($BE),A
site 07B4F   ; OUT ($BE),A
site 07B54   ; OUT ($BE),A
site 0F2F5   ; OUT ($BF),A
site 0F2FB   ; OUT ($BF),A
site 0F327   ; OUT ($BE),A
site 0F32C   ; OUT ($BE),A
site 0FEE9   ; OUT ($BF),A
site 0FEED   ; OUT ($BF),A
site 0FF08   ; OUT ($BF),A
site 0FF0C   ; OUT ($BF),A
site 0FF21   ; OUT ($BF),A
site 0FF25   ; OUT ($BF),A
site 0FF35   ; OUT ($BF),A
site 0FF39   ; OUT ($BF),A
site 0FF49   ; OUT ($BF),A
site 0FF4D   ; OUT ($BF),A
site 0FF5D   ; OUT ($BF),A
site 0FF61   ; OUT ($BF),A
site 0FF71   ; OUT ($BF),A
site 0FF75   ; OUT ($BF),A
site 0FF85   ; OUT ($BF),A
site 0FF89   ; OUT ($BF),A
site 0FF99   ; OUT ($BF),A
site 0FF9D   ; OUT ($BF),A
site 2F5BE   ; OUT ($BF),A
site 2F5C3   ; OUT ($BF),A
site 2F5C7   ; OUT ($BE),A
site 2F5CB   ; OUT ($BF),A
site 2F5D0   ; OUT ($BF),A
site 2F5D3   ; OUT ($BE),A
site 2F5DA   ; OUT ($BF),A
site 2F5DF   ; OUT ($BF),A
site 2F5E2   ; OUT ($BE),A
site 2F5E8   ; OUT ($BE),A
site 2F5FD   ; OUT ($BF),A
site 2F603   ; OUT ($BF),A
site 2F607   ; OUT ($BE),A
site 2F70E   ; OUT ($BF),A
site 2F714   ; OUT ($BF),A
site 2F717   ; OUT ($BE),A
site 2F71D   ; OUT ($BE),A
site 2F723   ; OUT ($BE),A
site 2F729   ; OUT ($BE),A
site 2F7BD   ; OUT ($BF),A
site 2F7C3   ; OUT ($BF),A
site 2F7CF   ; OUTI
site 2F7D1   ; OUTI
site 2F7D4   ; OUT ($BF),A
site 2F7DA   ; OUT ($BF),A
site 2F7E6   ; OUTI
site 2F7E8   ; OUTI
site 2F7EB   ; OUT ($BF),A
site 2F7F1   ; OUT ($BF),A
site 2F7FD   ; OUTI
site 2F7FF   ; OUTI
site 2F802   ; OUT ($BF),A
site 2F808   ; OUT ($BF),A
site 2F814   ; OUTI
site 2F816   ; OUTI
site 2F819   ; OUT ($BF),A
site 2F81F   ; OUT ($BF),A
site 2F82B   ; OUTI
site 2F82D   ; OUTI
site 2F830   ; OUT ($BF),A
site 2F836   ; OUT ($BF),A
site 2F842   ; OUTI
site 2F844   ; OUTI
site 2F847   ; OUT ($BF),A
site 2F84D   ; OUT ($BF),A
site 2F859   ; OUTI
site 2F85B   ; OUTI
site 2F85E   ; OUT ($BF),A
site 2F864   ; OUT ($BF),A
site 2F870   ; OUTI
site 2F872   ; OUTI
site 2F875   ; OUT ($BF),A
site 2F87B   ; OUT ($BF),A
site 2F887   ; OUTI
site 2F889   ; OUTI
site 2F88C   ; OUT ($BF),A
site 2F892   ; OUT ($BF),A
site 2F89E   ; OUTI
site 2F8A0   ; OUTI
site 2F8AB   ; OUT ($BF),A
site 2F8B1   ; OUT ($BF),A
site 2F8BD   ; OUTI
site 2F8BF   ; OUTI
site 2F8C2   ; OUT ($BF),A
site 2F8C8   ; OUT ($BF),A
site 2F8D4   ; OUTI
site 2F8D6   ; OUTI
site 2F8D9   ; OUT ($BF),A
site 2F8DF   ; OUT ($BF),A
site 2F8EB   ; OUTI
site 2F8ED   ; OUTI
site 2F8F0   ; OUT ($BF),A
site 2F8F6   ; OUT ($BF),A
site 2F902   ; OUTI
site 2F904   ; OUTI
site 2F907   ; OUT ($BF),A
site 2F90D   ; OUT ($BF),A
site 2F919   ; OUTI
site 2F91B   ; OUTI
site 2F91E   ; OUT ($BF),A
site 2F924   ; OUT ($BF),A
site 2F930   ; OUTI
site 2F932   ; OUTI
site 2F935   ; OUT ($BF),A
site 2F93B   ; OUT ($BF),A
site 2F947   ; OUTI
site 2F949   ; OUTI
site 2F94C   ; OUT ($BF),A
site 2F952   ; OUT ($BF),A
site 2F95E   ; OUTI
site 2F960   ; OUTI
site 2F963   ; OUT ($BF),A
site 2F969   ; OUT ($BF),A
site 2F98D   ; OUTI
site 2F98F   ; OUTI
site 2F9E4   ; OUT ($BF),A
site 2F9E9   ; OUT ($BF),A
site 2F9EC   ; OUT ($BE),A
site 2F9F1   ; OUT ($BE),A
site 2F9FC   ; OUT ($BF),A
site 2FA01   ; OUT ($BF),A
site 2FA04   ; OUT ($BE),A
site 2FA09   ; OUT ($BE),A
site 2FA14   ; OUT ($BF),A
site 2FA19   ; OUT ($BF),A
site 2FA1C   ; OUT ($BE),A
site 2FA21   ; OUT ($BE),A
site 2FA2C   ; OUT ($BF),A
site 2FA31   ; OUT ($BF),A
site 2FA34   ; OUT ($BE),A
site 2FA39   ; OUT ($BE),A
site 2FA44   ; OUT ($BF),A
site 2FA49   ; OUT ($BF),A
site 2FA4C   ; OUT ($BE),A
site 2FA51   ; OUT ($BE),A
site 2FA5C   ; OUT ($BF),A
site 2FA61   ; OUT ($BF),A
site 2FA64   ; OUT ($BE),A
site 2FA69   ; OUT ($BE),A
site 2FA74   ; OUT ($BF),A
site 2FA79   ; OUT ($BF),A
site 2FA7C   ; OUT ($BE),A
site 2FA81   ; OUT ($BE),A
site 2FA8C   ; OUT ($BF),A
site 2FA91   ; OUT ($BF),A
site 2FA94   ; OUT ($BE),A
site 2FA99   ; OUT ($BE),A
site 2FAA4   ; OUT ($BF),A
site 2FAA9   ; OUT ($BF),A
site 2FAAC   ; OUT ($BE),A
site 2FAB1   ; OUT ($BE),A
site 2FABC   ; OUT ($BF),A
site 2FAC1   ; OUT ($BF),A
site 2FAC4   ; OUT ($BE),A
site 2FAC9   ; OUT ($BE),A
site 2FAD4   ; OUT ($BF),A
site 2FAD9   ; OUT ($BF),A
site 2FADC   ; OUT ($BE),A
site 2FAE1   ; OUT ($BE),A
site 2FAEC   ; OUT ($BF),A
site 2FAF1   ; OUT ($BF),A
site 2FAF4   ; OUT ($BE),A
site 2FAF9   ; OUT ($BE),A
site 2FB04   ; OUT ($BF),A
site 2FB09   ; OUT ($BF),A
site 2FB0C   ; OUT ($BE),A
site 2FB11   ; OUT ($BE),A
site 2FB1C   ; OUT ($BF),A
site 2FB21   ; OUT ($BF),A
site 2FB24   ; OUT ($BE),A
site 2FB29   ; OUT ($BE),A
site 2FB34   ; OUT ($BF),A
site 2FB39   ; OUT ($BF),A
site 2FB3C   ; OUT ($BE),A
site 2FB41   ; OUT ($BE),A
site 2FB4C   ; OUT ($BF),A
site 2FB51   ; OUT ($BF),A
site 2FB54   ; OUT ($BE),A
site 2FB59   ; OUT ($BE),A
site 2FB64   ; OUT ($BF),A
site 2FB69   ; OUT ($BF),A
site 2FB6C   ; OUT ($BE),A
site 2FB71   ; OUT ($BE),A
site 2FB7C   ; OUT ($BF),A
site 2FB81   ; OUT ($BF),A
site 2FB84   ; OUT ($BE),A
site 2FB89   ; OUT ($BE),A
site 2FB94   ; OUT ($BF),A
site 2FB99   ; OUT ($BF),A
site 2FB9C   ; OUT ($BE),A
site 2FBA1   ; OUT ($BE),A
site 2FBAC   ; OUT ($BF),A
site 2FBB1   ; OUT ($BF),A
site 2FBB4   ; OUT ($BE),A
site 2FBB9   ; OUT ($BE),A
site 2FBC4   ; OUT ($BF),A
site 2FBC9   ; OUT ($BF),A
site 2FBCC   ; OUT ($BE),A
site 2FBD1   ; OUT ($BE),A
site 2FBDC   ; OUT ($BF),A
site 2FBE1   ; OUT ($BF),A
site 2FBE4   ; OUT ($BE),A
site 2FBE9   ; OUT ($BE),A
site 2FC18   ; OUT ($BF),A
site 2FC1D   ; OUT ($BF),A
site 2FC51   ; OUT ($BE),A
site 2FC56   ; OUT ($BE),A
site 2FC60   ; OUT ($BF),A
site 2FC65   ; OUT ($BF),A
site 2FE51   ; OUTI
site 2FE53   ; OUTI
site 2FE56   ; OUT ($BF),A
site 2FE5C   ; OUT ($BF),A
site 30455   ; OUT ($7F),A
site 30ABE   ; OUT ($7F),A
site 30B8B   ; OTIR
site 30BA1   ; OUT ($7F),A
site 30BB7   ; OUT ($7F),A
site 30BC9   ; OUT ($7F),A
site 6C00F   ; OUT ($BF),A
site 6C013   ; OUT ($BF),A
site 6FD5F   ; OUT ($BE),A
site 6FD62   ; OUT ($BE),A
site 6FD68   ; IN A,($BE)
site 73E7F   ; OUT ($BF),A
site 73E83   ; OUT ($BF),A
site 73E87   ; OUT ($BF),A
site 73E8B   ; OUT ($BF),A
site 76145   ; OUT ($BF),A
site 7614B   ; OUT ($BF),A
site 7616C   ; OUT ($BE),A
site 76171   ; OUT ($BE),A
site 7BFBB   ; OUT ($BE),A
site 7BFCF   ; OUT ($BE),A
site 7BFD3   ; OUT ($BE),A
mapst 0002D   ; LD ($FFFF),A
mapst 0003C   ; LD ($FFFF),A
mapst 00207   ; LD ($FFFC),A
mapst 0020A   ; LD ($FFFD),A
mapst 0020E   ; LD ($FFFE),A
mapst 00212   ; LD ($FFFF),A
mapst 00272   ; LD ($FFFF),A
mapst 0027A   ; LD ($FFFF),A
mapst 00292   ; LD ($FFFF),A
mapst 002C8   ; LD ($FFFF),A
mapst 002E2   ; LD ($FFFF),A
mapst 002FE   ; LD ($FFFF),A
mapst 0030C   ; LD ($FFFF),A
mapst 00331   ; LD ($FFFF),A
mapst 00382   ; LD ($FFFF),A
mapst 003A6   ; LD ($FFFF),A
mapst 003AE   ; LD ($FFFF),A
mapst 003C9   ; LD ($FFFF),A
mapst 003D6   ; LD ($FFFF),A
mapst 00418   ; LD ($FFFF),A
mapst 00432   ; LD ($FFFF),A
mapst 0043A   ; LD ($FFFF),A
mapst 00442   ; LD ($FFFF),A
mapst 0044D   ; LD ($FFFF),A
mapst 00461   ; LD ($FFFF),A
mapst 0046C   ; LD ($FFFF),A
mapst 004AE   ; LD ($FFFF),A
mapst 00651   ; LD ($FFFF),A
mapst 0073E   ; LD ($FFFF),A
mapst 00745   ; LD ($FFFF),A
mapst 00780   ; LD ($FFFF),A
mapst 0079A   ; LD ($FFFF),A
mapst 007A8   ; LD ($FFFF),A
mapst 0086C   ; LD ($FFFF),A
mapst 008A0   ; LD ($FFFF),A
mapst 008AF   ; LD ($FFFF),A
mapst 008B8   ; LD ($FFFF),A
mapst 008C2   ; LD ($FFFF),A
mapst 00E12   ; LD ($FFFF),A
mapst 01101   ; LD ($FFFF),A
mapst 01108   ; LD ($FFFF),A
mapst 01264   ; LD ($FFFF),A
mapst 01384   ; LD ($FFFF),A
mapst 01452   ; LD ($FFFF),A
mapst 0158E   ; LD ($FFFF),A
mapst 0166E   ; LD ($FFFF),A
mapst 01816   ; LD ($FFFF),A
mapst 01832   ; LD ($FFFF),A
mapst 01A69   ; LD ($FFFF),A
mapst 01B91   ; LD ($FFFF),A
mapst 02530   ; LD ($FFFF),A
mapst 02609   ; LD ($FFFF),A
mapst 027A3   ; LD ($FFFF),A
mapst 02810   ; LD ($FFFF),A
mapst 0287B   ; LD ($FFFF),A
mapst 02B95   ; LD ($FFFF),A
mapst 02CBF   ; LD ($FFFF),A
mapst 0346C   ; LD ($FFFF),A
mapst 034B3   ; LD ($FFFF),A
mapst 034BE   ; LD ($FFFF),A
mapst 037E9   ; LD ($FFFF),A
mapst 03846   ; LD ($FFFF),A
mapst 03851   ; LD ($FFFF),A
mapst 03A11   ; LD ($FFFF),A
mapst 03A34   ; LD ($FFFF),A
mapst 03A7E   ; LD ($FFFF),A
mapst 03AA1   ; LD ($FFFF),A
mapst 03B3B   ; LD ($FFFF),A
mapst 03D91   ; LD ($FFFF),A
mapst 03FAC   ; LD ($FFFF),A
mapst 041B9   ; LD ($FFFF),A
mapst 04EF2   ; LD ($FFFF),A
mapst 05114   ; LD ($FFFF),A
mapst 05326   ; LD ($FFFF),A
mapst 05C25   ; LD ($FFFF),A
mapst 05DE5   ; LD ($FFFF),A
mapst 071BC   ; LD ($FFFF),A
mapst 0723D   ; LD ($FFFF),A
mapst 0726D   ; LD ($FFFF),A
mapst 0727E   ; LD ($FFFF),A
mapst 072C6   ; LD ($FFFF),A
mapst 072D5   ; LD ($FFFF),A
mapst 07351   ; LD ($FFFF),A
mapst 07391   ; LD ($FFFF),A
mapst 0743B   ; LD ($FFFF),A
mapst 07457   ; LD ($FFFF),A
mapst 0746E   ; LD ($FFFF),A
mapst 074C5   ; LD ($FFFF),A
mapst 07503   ; LD ($FFFF),A
mapst 0759A   ; LD ($FFFF),A
mapst 075AA   ; LD ($FFFF),A
mapst 0765E   ; LD ($FFFF),A
mapst 0767E   ; LD ($FFFF),A
mapst 07688   ; LD ($FFFF),A
mapst 07701   ; LD ($FFFF),A
mapst 0776F   ; LD ($FFFF),A
mapst 07776   ; LD ($FFFF),A
mapst 0781D   ; LD ($FFFF),A
mapst 07827   ; LD ($FFFF),A
mapst 07881   ; LD ($FFFF),A
mapst 07889   ; LD ($FFFF),A
mapst 078A8   ; LD ($FFFF),A
mapst 07931   ; LD ($FFFF),A
mapst 07976   ; LD ($FFFF),A
mapst 0798A   ; LD ($FFFF),A
mapst 07A07   ; LD ($FFFF),A
mapst 07A21   ; LD ($FFFF),A
mapst 07B61   ; LD ($FFFF),A
mapst 07B79   ; LD ($FFFF),A
mapst 07C61   ; LD ($FFFF),A
mapst 07CB1   ; LD ($FFFF),A
mapst 07CC6   ; LD ($FFFF),A: the bank put back after the call through HL at $7CBC
