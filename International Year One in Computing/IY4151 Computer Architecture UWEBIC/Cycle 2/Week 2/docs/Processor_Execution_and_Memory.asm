; Processor Structure - Fetch, Decode and Execute
;
; Trace registers, an ALU calculation, memory writes and reads,
; comparison flags, branching and simulated keyboard/screen I/O.
; The main example is complete: modify it only when instructed.
;
        org $1000
start:
        moveq #4,d1             ; first operand
        moveq #3,d2             ; second operand
        add.l d1,d2             ; D2 = 4 + 3 = 7

        lea result_value,a2      ; A2 holds an address
        move.l d2,(a2)          ; write D2 to memory
        move.l (a2),d3          ; read it back into D3

        cmpi.l #7,d3            ; compare the stored result with 7
        beq value_matches       ; branch when Zero flag is set
        lea different_msg,a1
        bra show_check
value_matches:
        lea match_msg,a1
show_check:
        move.b #13,d0           ; print chosen message and newline
        trap #15

        lea prompt,a1
        move.b #18,d0           ; print prompt and read an integer
        trap #15               ; returned number is in D1.L
        move.l d1,d4            ; preserve the input in D4

        cmpi.l #1,d4
        beq selected_a
        cmpi.l #2,d4
        beq selected_b
        lea invalid_msg,a1
        bra show_selection
selected_a:
        lea a_msg,a1
        bra show_selection
selected_b:
        lea b_msg,a1
show_selection:
        move.b #13,d0           ; print choice and newline
        trap #15
        move.b #9,d0            ; terminate
        trap #15

        org $2000
result_value: dc.l 0
match_msg:    dc.b 'Stored result matches 7',0
different_msg: dc.b 'Stored result does not match 7',0
prompt:       dc.b 'Enter 1 for A or 2 for B: ',0
a_msg:        dc.b 'A selected',0
b_msg:        dc.b 'B selected',0
invalid_msg:  dc.b 'Invalid selection',0
        end start
