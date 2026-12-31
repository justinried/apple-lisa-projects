decode:
    movea.l -10(%a6),%a0
    cmpa.l -14(%a6),%a0
    bhs.w refusal
    moveq #0,%d6
    move.b (%a0)+,%d6
    lea 160(%a0),%a1
    move.l %a1,%d0
    add.l %d6,%d0
    cmp.l -14(%a6),%d0
    bhi.w refusal
    move.l %d0,-10(%a6)
    lea -304(%a6),%a2
    movea.l -18(%a6),%a3
    move.w -26(%a6),%d0
    add.w %d0,%d0
    adda.w %d0,%a3
    move.w -4(%a3),%d4
    moveq #0,%d3
    move.b #128,%d3
    moveq #31,%d5
/* One sign byte followed by four pairs of low nibbles per group.
   -16 means escape. D6 prevents a corrupted escape overrunning the page.
   Compute the Z80 prefix checksum during expansion. */
group:
    move.b (%a0)+,%d0
    .rept 4
    move.b (%a0)+,%d1
    moveq #0,%d2
    move.b %d1,%d2
    lsr.w #4,%d2
    add.b %d0,%d0
    bcc.s 1f
    tst.b %d2
    beq.s 2f
    subi.b #16,%d2
1:  add.b %d2,%d3
    bra.s 3f
2:  subq.w #1,%d6
    bmi.w refusal
    move.b (%a1)+,%d3
3:  move.b %d3,(%a2)+
    rol.w #1,%d4
    add.w %d3,%d4
    andi.w #15,%d1
    add.b %d0,%d0
    bcc.s 1f
    tst.b %d1
    beq.s 2f
    subi.b #16,%d1
1:  add.b %d1,%d3
    bra.s 3f
2:  subq.w #1,%d6
    bmi.w refusal
    move.b (%a1)+,%d3
3:  move.b %d3,(%a2)+
    rol.w #1,%d4
    add.w %d3,%d4
    .endr
    dbra %d5,group
    tst.w %d6
    bne.w refusal
checkpage:
    cmp.w -2(%a3),%d4
    bne.w refusal
    cmpa.l -10(%a6),%a1
    bne.w refusal
    moveq #0,%d0
    rts
refusal:
    move.w #1,-32(%a6)
    moveq #-1,%d0
    rts
drain:
    move.w #699,%d7
    moveq #0,%d5
    moveq #0,%d4
pcmwatch:
    move.w 0xfc1e06,%d0
    tst.w -2(%a6)
    lsr.w #8,%d0
    cmpi.w #0xa1,%d0
    beq.s pcmpause
    cmp.w %d0,%d5
    beq.s pcmsame
    move.w %d0,%d5
    moveq #0,%d4
pcmsame:
    addq.w #1,%d4
    cmpi.w #3,%d4
    beq.s pcmdone
pcmpause:
    move.w #499,%d0
1:  dbra %d0,1b
    dbra %d7,pcmwatch
    moveq #0,%d5
pcmdone:
    move.w 0xfc0014,%d0
    tst.w -2(%a6)
    tst.w %d5
    beq.w bad
    clr.w -(%sp)
    move.l %a3,-(%sp)
    move.l %a4,-(%sp)
    bsr.w base+0x116c
    tst.b (%sp)+
    beq.w bad
    lea 0xfc0e00,%a0
    lea ENDCB-304(%a4),%a1
    moveq #35,%d0
1:  move.w (%a0)+,%d1
    tst.w -2(%a6)
    lsr.w #8,%d1
    move.b %d1,(%a1)+
    dbra %d0,1b
    lea ENDCB-304(%a4),%a0
    cmpi.w #0x5aa5,(%a0)
    bne.w bad
    cmp.b 3(%a0),%d5
    bne.w bad
    cmpi.b #0xd2,%d5
    bne.s normalcount
    cmpi.b #0xd2,19(%a0)
    bne.w bad
    cmpi.w #0x6996,34(%a0)
    bne.w bad
    moveq #3,%d7
    bra.w proof
normalcount:
    tst.w ENDCB-32(%a4)
    bne.w bad
    moveq #0,%d1
    move.b 26(%a0),%d1
    lsl.w #8,%d1
    move.b 14(%a0),%d1
    cmpi.w #2,%d1
    blo.w bad
    cmp.w ENDCB-24(%a4),%d1
    bhi.w bad
    movea.l #MEDIA+576,%a1
    adda.w %d1,%a1
    adda.w %d1,%a1
    move.b 16(%a0),%d0
    lsl.w #8,%d0
    move.b 15(%a0),%d0
    cmp.w -2(%a1),%d0
    bne.w bad
    cmpi.w #0x3c,%d5
    bne.s incomplete
    tst.b 19(%a0)
    bne.w bad
    tst.b 13(%a0)
    bne.w bad
    cmp.w ENDCB-24(%a4),%d1
    bne.w bad
    addq.w #1,%d1
    cmp.w ENDCB-26(%a4),%d1
    bne.w bad
    /* On the last page the opposite bank must remain empty. */
    cmpi.b #240,32(%a0)
    bne.w bad
    moveq #0,%d0
    move.b 33(%a0),%d0
    move.w %d0,%d1
    andi.w #15,%d1
    bne.w bad
    addi.w #16,%d0
    ori.w #0x6000,%d0
    bra.s report
incomplete:
    cmpi.w #0xe3,%d5
    bne.w bad
    cmpi.b #0xe3,19(%a0)
    bne.w bad
    cmpi.b #1,13(%a0)
    bne.w bad
    cmp.w ENDCB-24(%a4),%d1
    bhs.w bad
    move.w %d1,%d0
    ori.w #0xe000,%d0
report:
    movea.l (%a6),%a2
    move.w %d0,-26(%a2)
    moveq #1,%d7
    bra.w proof
