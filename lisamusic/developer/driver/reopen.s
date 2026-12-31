/* P05I. Extend the P04H validated controls with P05A's OPEN
   after DROP. Use alongside the counted PCM in driver.s.
   Offsets are within LDP3ONE.OBJ.
   The new body fits unused padding between recheck and blob. */
.text
base:
    .org 0xde0
    .ascii "P05I"
    .org 0x17ce
    bra.w inspect
    .org 0x2400
inspect:
    cmpi.l #0x4f50454e,%d6
    beq.s reopen
    clr.w -(%sp)
    move.l %a4,-(%sp)
    bra.w base+0x17d2
reopen:
    /* After CVT_BUFF_ADDR. No record (lcTake yielded slot state 4).
       lcUp publishes a clean owner at phase 0. Leave lcNext = 4
       so this caller does not issue lcDone on a nil record. */
    move.l %a3,%d0
    bne.w failed
    movea.l %d7,%a0
    cmpi.w #4,(%a0)
    bne.w failed
    movea.l %d5,%a0
    tst.l 4(%a0)
    bne.w failed
    cmpi.l #0x0003424b,(%a4)
    bne.w failed
    cmpi.l #0x50303549,4(%a4)
    bne.w failed
    cmpi.l #0x454e4421,40(%a4)
    bne.w failed
    lea 12(%a4),%a0
    moveq #6,%d0
unused:
    tst.l (%a0)+
    bne.w failed
    dbra %d0,unused
    clr.w -(%sp)
    move.l %d5,-(%sp)
    move.l 20(%a6),-(%sp)
    jsr base+0x09d2(%pc)
    move.w (%sp)+,28(%a6)
    bne.w failed
    move.l %d6,36(%a4)
failed:
    bra.w base+0x1a76
end:
