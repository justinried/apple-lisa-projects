/* Stock 68000 PCM transport. One bounded attempt per call from stream.s.
   D0.w = page number (3..total), D1.w = total, A2 = staged page,
   A6-2 = private work word. Clobbers D0-D6/A0-A2. No vector or SR writes.
   D0=0 published, 1 still owned, -1 invalid, -2 echo failed, -3 stopped.
   Callers must never reissue an errored packet. */
.text
refill:
    cmpi.w #3,%d0
    blo.w invalid
    cmp.w %d1,%d0
    bhi.w invalid
    moveq #0,%d3
    move.w %d0,%d3
    subq.w #1,%d3
    divu.w #254,%d3
    swap %d3
    addq.w #1,%d3
    lea 0xfc1e16,%a0
    lea 0xfc1800,%a1
    btst #0,%d0
    bne.s odd
    addq.l #2,%a0
    lea 512(%a1),%a1
odd:
    move.w 0xfc1e06,%d2
    tst.w -2(%a6)
    andi.w #0xff00,%d2
    cmpi.w #0xa100,%d2
    bne.w quiet
    move.w (%a0),%d4
    tst.w -2(%a6)
    lsr.w #8,%d4
    beq.s free
    subq.w #2,%d3
    bgt.s check
    addi.w #254,%d3
check:
    cmp.w %d4,%d3
    bne.w invalid
    moveq #1,%d0
    rts
free:
    /* One observed release, then a short pause for the page handoff. */
    move.w #255,%d2
settle:
    dbra %d2,settle
    move.w #255,%d2
copy:
    move.b (%a2)+,%d5
    lsl.w #8,%d5
    move.w %d5,(%a1)
    tst.w -2(%a6)
    nop
    nop
    move.w (%a1)+,%d6
    tst.w -2(%a6)
    andi.w #0xff00,%d6
    cmp.w %d5,%d6
    bne.s busbad
    dbra %d2,copy
copied:
    move.w (%a0),%d2
    tst.w -2(%a6)
    andi.w #0xff00,%d2
    bne.s invalid
    move.w 0xfc1e26,%d2
    tst.w -2(%a6)
    andi.w #0xff00,%d2
    bne.s quiet
    lsl.w #8,%d3
    move.w %d3,(%a0)
    tst.w -2(%a6)
    move.w (%a0),%d4
    tst.w -2(%a6)
    andi.w #0xff00,%d4
    cmp.w %d4,%d3
    bne.s busbad
    moveq #0,%d0
    rts
invalid:
    moveq #-1,%d0
    rts
busbad:
    moveq #-2,%d0
    rts
quiet:
    moveq #-3,%d0
    rts
