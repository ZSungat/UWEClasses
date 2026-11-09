; Digital Logic and Visual Output
;
; Demonstrates an AND operation using two binary inputs (A and B).
; The result is printed and shown as a coloured rectangle:
; red for LOW (0) and green for HIGH (1).
; Modify the logic instruction to investigate OR, XOR, NAND and NOR.

        org $1000
start:
        moveq #1,d2             ; input A: change to 0 or 1
        moveq #0,d3             ; input B: change to 0 or 1
        and.b d3,d2             ; D2 = A AND B (one-bit values)

        moveq #0,d1             ; clear the whole output register
        move.b d2,d1            ; copy result for decimal printing
        lea result_msg,a1
        move.b #17,d0           ; print text and signed number
        trap #15

        tst.b d2                ; zero means output LOW
        beq output_low
        move.l #$0000FF00,d1   ; HIGH -> green fill
        bra set_fill
output_low:
        move.l #$000000FF,d1   ; LOW -> red fill
set_fill:
        move.b #81,d0           ; set fill colour
        trap #15
        move.l #$00FFFFFF,d1   ; white outline
        move.b #80,d0
        trap #15
        move.l #70,d1           ; left x
        move.l #80,d2           ; top y
        move.l #240,d3          ; right x
        move.l #170,d4          ; bottom y
        move.b #87,d0           ; filled rectangle
        trap #15
        move.b #9,d0            ; end execution
        trap #15

        org $2000
result_msg: dc.b 'Logic output = ',0
        end start


; ---METADATA--- do not write below here
; {
;     "version": 2,
;     "description": "Using digital logic to control a visual output display.",
;     "name": "Digital Logic and Visual Output",
;     "language": "M68K",
;     "createdAt": 1793619165841,
;     "updatedAt": 1793619265571,
;     "testcases": [],
;     "id": "HponBGK",
;     "entry": "main.m68k",
;     "settings": {},
;     "files": {}
; }