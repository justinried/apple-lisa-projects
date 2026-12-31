/* Slot 1, 68000. Alarm callback, one bounded transfer per expiry.
   The private tail is zeroed before allocation of the alarm. It stores
   only the locked real address, SDB, counters, identities and a page.
   On last publish, error or timeout unfreeze without waiting for the UI.
   JOIN returns the alarm and rechecks via the caller's current mapping. */
route:
    move.l 4(%sp),%d0
    beq.w base+0x1a8e
    movea.l %d0,%a0
    cmpi.w #17,4(%a0)
    bne.w base+0x1a8e
    clr.w 8(%sp)
    movem.l %d0-%d7/%a0-%a6,-(%sp)
    move.l (%a0),%d0
    beq.w leave
    movea.l %d0,%a3
    move.l 4(%a3),%d1
    beq.w leave
    movea.l %d1,%a4
    lea ENDCB(%a4),%a6
    cmpi.l #0x4950434d,SIGN(%a6)
    bne.w leave
    cmp.l PIN(%a6),%d0
    bne.w leave
    move.w 6(%a0),%d1
    cmp.w ALARM(%a6),%d1
    bne.w leave
    cmpi.w #1,ACTIVE(%a6)
    bne.w leave
    cmpi.l #0x00010001,2080(%a4)
    bne.w abandon
    subq.w #1,TICKS(%a6)
    beq.w abandon
    tst.l LOCKED(%a6)
    beq.w abandon
    move.w -26(%a6),%d0
    move.w -24(%a6),%d1
    lea -304(%a6),%a2
    bsr.w refill
    tst.w %d0
    beq.s published
    cmpi.w #1,%d0
    beq.s nexttick
    cmpi.w #-3,%d0
    beq.s lasttick
    bra.s abandon
published:
    addq.w #1,-26(%a6)
    move.w -26(%a6),%d0
    cmp.w -24(%a6),%d0
    bhi.s lastpage
    bsr.w decode
    tst.w %d0
    bne.s abandon
nexttick:
    bsr.w arm
    bra.s leave
lastpage:
    move.l -10(%a6),%d0
    cmp.l -14(%a6),%d0
    beq.s lasttick
abandon:
    move.w #1,-32(%a6)
lasttick:
    clr.w ACTIVE(%a6)
    bsr.w thaw
leave:
    movem.l (%sp)+,%d0-%d7/%a0-%a6
    movea.l (%sp)+,%a0
    addq.l #4,%sp
    jmp (%a0)
arm:
    move.w ALARM(%a6),-(%sp)
    move.l #10,-(%sp)
    bsr.w base+0x15c
    rts
thaw:
    move.l LOCKED(%a6),%d0
    beq.s 1f
    clr.l LOCKED(%a6)
    move.l %d0,-(%sp)
    bsr.w base+0xec
1:  rts
cancel:
    clr.w ACTIVE(%a6)
    move.w ALARM(%a6),%d0
    beq.s 1f
    clr.w ALARM(%a6)
    move.w %d0,-(%sp)
    bsr.w base+0x154
1:  bsr.s thaw
    clr.l SIGN(%a6)
    rts

stream:
    movea.l (%a6),%a0
    movea.l (%a0),%a0
    move.l 14(%a6),%a1
    move.l %a6,-(%sp)
    lea ENDCB(%a4),%a6
    move.l %a1,PIN(%a6)
    move.l -30(%a0),SAVESPAN(%a6)
    move.w -42(%a0),-24(%a6)
    move.w #3,-26(%a6)
    move.w #0x3352,-2(%a6)
    cmpi.w #2,-24(%a6)
    beq.w starttwo
    /* Current user segment is mapped for this synchronous control.
       Do not queue an ioreq. Reject moving or saturated descriptors. */
    movea.l -34(%a0),%a3
    btst #6,14(%a3)
    bne.w nostart
    cmpi.b #255,39(%a3)
    beq.w nostart
    pea FLAG(%a6)
    move.l %a3,-(%sp)
    clr.l -(%sp)
    clr.l -(%sp)
    pea DATAB(%a6)
    bsr.w base+0xe4
    tst.w FLAG(%a6)
    bne.w nostart
    move.l %a3,LOCKED(%a6)
    move.l DATAB(%a6),%d1
    cmpi.l #0xaa0000,%d1
    blo.w nostart
    move.l %d1,%d0
    add.l SAVESPAN(%a6),%d0
    cmpi.l #0xca0000,%d0
    bhi.w nostart
    move.l %d0,-14(%a6)
    addi.l #576,%d1
    move.l %d1,-18(%a6)
    moveq #0,%d0
    move.w -24(%a6),%d0
    add.l %d0,%d0
    add.l %d1,%d0
    move.l %d0,-10(%a6)
    bsr.w decode
    tst.w %d0
    bne.s nostart
    pea ALARM(%a6)
    move.l PIN(%a6),-(%sp)
    move.w #0x100,-(%sp)
    bsr.w base+0x14c
    tst.w ALARM(%a6)
    beq.s nostart
    move.w #16500,TICKS(%a6)
    move.l #0x4950434d,SIGN(%a6)
    move.w #1,ACTIVE(%a6)
starttwo:
    move.w 0xfc1e06,%d0
    tst.w -2(%a6)
    tst.w ACTIVE(%a6)
    beq.s 1f
    bsr.w arm
1:  movea.l (%sp)+,%a6
    bra.w passed
nostart:
    bsr.w cancel
    movea.l (%sp)+,%a6
    bra.w failed

pcmjoin:
    move.l %a6,-(%sp)
    lea ENDCB(%a4),%a6
    bsr.w cancel
    movea.l (%sp)+,%a6
    clr.w -(%sp)
    move.l %a3,-(%sp)
    move.l %a4,-(%sp)
    bsr.w base+0x10d4
    tst.b (%sp)+
    beq.w bad
    move.w #0x4134,-2(%a6)
    bra.w drain
