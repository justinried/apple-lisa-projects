/* LisaMusic I. The Pascal driver owns the slot and backs up the original
   card page. A new, private 352-byte extension follows that unaltered
   record. Never hold a caller pointer or access a file on a clock tick.
   1..5 library levels, 6..35 track-major five-level Included Songs. */
.include "data.inc"
.text
.equ ENDCB,2456
.equ ACTIVE,-306
.equ ALARM,-308
.equ LOCKED,-312
.equ TICKS,-314
.equ KEY,-316
.equ PIN,-320
.equ DATAB,-324
.equ LIMIT,-328
.equ SIGN,-332
.equ SAVESPAN,-336
.equ FLAG,-338
base:
    .org 0x8a
    bra.w route
    .org 0x3fe
    bra.w state
    nop
    nop
    .org 0xa0c
    .word ENDCB
    .org 0x1018
    bsr.w checktoken
    nop
    nop
    .org 0x11c4
match:
    moveq #0,%d0
common:
    link.w %a6,#-48
    movem.l %d0-%d7/%a0-%a5,-(%sp)
    move.w #0x3352,-2(%a6)
    clr.b 18(%a6)
    move.w %d0,%d7
    move.w 8(%a6),%d6
    cmpi.w #3,%d6
    bhi.w failed
    movea.l 10(%a6),%a4
    bsr.w valid
    beq.w failed
    cmpi.w #1,2080(%a4)
    bne.w failed
    move.w 2084(%a4),%d0
    tst.w %d6
    bne.s changing
    or.w %d7,%d0
    or.w 2082(%a4),%d0
    bne.w failed
    bra.s start
changing:
    cmpi.w #1,2082(%a4)
    bne.w failed
    addq.w #1,%d0
    cmp.w %d0,%d6
    bne.w failed
start:
    moveq #0,%d5
again:
    lea 24(%a4),%a3
    bsr.w uploadpage
    lea 0xfc0000,%a1
    moveq #0,%d4
next:
    moveq #0,%d0
    cmpi.w #1,%d6
    bne.s original
    bsr.w choosebyte
    bra.s data
original:
    move.b (%a3)+,%d0
data:
    lsl.w #8,%d0
    tst.w %d7
    beq.s verify
    cmpi.w #1,%d6
    bne.s store
    /* Compare against the saved byte again before overwriting. */
    move.w (%a1),%d1
    tst.w -2(%a6)
    lsr.w #8,%d1
    cmp.b (%a3)+,%d1
    bne.w failed
store:
    move.w %d0,(%a1)+
    tst.w -2(%a6)
    bra.s advance
verify:
    move.w (%a1)+,%d1
    tst.w -2(%a6)
    andi.w #0xff00,%d1
    cmp.w %d0,%d1
    bne.w failed
advance:
    addq.w #1,%d4
    cmpi.w #2048,%d4
    blo.s next
    bsr.s valid
    beq.s failed
    tst.w %d7
    bne.s passed
    cmpi.w #1,%d6
    bne.s passed
    bra.w launch
valid:
    clr.w -(%sp)
    move.l 14(%a6),-(%sp)
    move.l %a4,-(%sp)
    bsr.w match-0x184     /* lsLive $1040 */
    move.b (%sp)+,%d0
    rts
passed:
    move.b #1,18(%a6)
failed:
    movem.l (%sp)+,%d0-%d7/%a0-%a5
    unlk %a6
    movea.l (%sp)+,%a0
    adda.w #10,%sp
    jmp (%a0)

    .org 0x1340
put:
    moveq #1,%d0
    bra.w common
launch:
    clr.w -(%sp)
    move.l 14(%a6),-(%sp)
    move.l %a4,-(%sp)
    bsr.w base+0x10d4
    tst.b (%sp)+
    beq.w failed
    tst.w -36(%a6)
    bne.w stream
    lea 0xfc1e1c,%a1
    move.w #1599,%d4
    moveq #0,%d3
watch:
    move.w (%a1),%d0
    tst.w -2(%a6)
    lsr.w #8,%d0
    beq.s keepwatch
    cmpi.w #128,%d0
    bhi.s refuse
    addq.w #1,%d3
    cmpi.w #3,%d3
    beq.w passed
keepwatch:
    move.w #499,%d0
delay1:
    dbra %d0,delay1
    dbra %d4,watch
refuse:
    move.w 0xfc0014,%d0
    tst.w -2(%a6)
    bra.w failed
state:
    cmpi.w #8,%d0
    ble.w base+0x406
    cmpi.w #9,%d0
    bne.w base+0x55a
    cmpi.l #0x10001,2080(%a4)
    bne.w base+0x55a
    tst.l 2084(%a4)
    bne.w base+0x55a
    tst.w 2088(%a4)
    bne.w base+0x55a
    move.b #1,14(%a6)
    bra.w base+0x55a
/* Packet magic is P05I. Each play token has a verb, track number
   and its ones complement. Preserve d0 while returning Z. */
checktoken:
    cmpi.w #0x4f4e,36(%a4)
    beq.s pair
    cmpi.w #0x4a4e,36(%a4)
    bne.s tokenend
pair:
    move.w 38(%a4),%d1
    cmpi.w #0x01fe,%d1
    blo.s tokenbad
    cmpi.w #0x23dc,%d1
    bhi.s tokenbad
    add.b 38(%a4),%d1
    cmpi.b #255,%d1
tokenend:
    rts
tokenbad:
    moveq #1,%d1
    rts
uploadpage:
    clr.w -36(%a6)
    cmpi.w #1,%d6
    bne.s pageok
    movea.l (%a6),%a2
    movea.l (%a2),%a2
    move.w -22(%a2),%d0
    cmpi.w #0x05fa,%d0
    bhi.s finishpage
    andi.w #0xff00,%d0
    move.w %d0,-36(%a6)
    lea blob(%pc),%a2
    rts
finishpage:
    movea.l #MEDIA,%a2
pageok:
    rts
choosebyte:
    tst.w -36(%a6)
    bne.w pcmbyte
    move.b (%a2)+,%d0
    rts
    .org 0x14f6
    .org 0x1616
    bra.w entrytest
    nop
    .org 0x16dc
    bra.w started
    .org 0x1724
    bra.w trialreturn
    .org 0x173e
    link.w %a6,#-48
    .org 0x18ba
    bra.w dispatch
    .org 0x18fe
    bra.w confirm
    .org 0x1924
    bra.w classify
    .org 0x196a
    bra.w checkend
    .org 0x19ae
    bra.w ack
    .org 0x1a0e
    bra.w recheck
    nop
    .org 0x1b64
    .word ENDCB
    .org 0x1b68
    .word ENDCB
    .org 0x1d04
    .word ENDCB
    .org 0x2050
entrytest:
    tst.w 2082(%a4)
    bne.w collect
    move.w #1,2080(%a4)
    bra.w base+0x161c
started:
    tst.b (%sp)+
    beq.w base+0x16e4
    move.b #1,16(%a6)
    bra.w base+0x1728
trialreturn:
    tst.b %d0
    beq.s record
    /* d7 is set only by a complete page proof. No receipt on error. */
    move.b %d7,%d0
    nop
    nop
    nop
record:
    move.b %d0,16(%a6)
    bra.w base+0x1728
dispatch:
    move.l 36(%a4),-24(%a6)
    bsr.w checktoken
    bne.w base+0x1a76
    movea.l %d7,%a0
    cmpi.w #8,(%a0)
    bne.s isjoin
    cmpi.w #0x4f4e,36(%a4)
    bne.w base+0x1a76
    bra.w beginreq
isjoin:
    cmpi.w #9,(%a0)
    bne.w base+0x1a76
    cmpi.w #0x4a4e,36(%a4)
    bne.w base+0x1a76
teststate:
    move.w -22(%a6),%d1
    cmp.w ENDCB+KEY(%a3),%d1
    bne.w base+0x1a76
    bra.w joinreq
proceed:
    movea.l %d7,%a0
    clr.w -(%sp)
    move.l %a3,-(%sp)
    move.w (%a0),-(%sp)
    bsr.w base+0x302
    bra.w base+0x18d2
/* Once the upload call has returned, validate the request again.
   A lost request must never generate a second start. For a damaged
   launch packet, stop and repair using the private owner alone.
   Always report an error in that case, even on a clean repair. */
confirm:
    move.b (%sp)+,-19(%a6)
    beq.w base+0x1902
    cmpi.w #1,2080(%a3)
    bne.w base+0x1902
    cmpi.w #0x4f4e,36(%a4)
    bne.s cancelunsafe
    move.l -24(%a6),%d0
    cmp.l 36(%a4),%d0
    bne.s cancelunsafe
    clr.w -(%sp)
    move.l %a4,-(%sp)
    move.l %a3,-(%sp)
    bsr.w base+0xf92
    tst.b (%sp)+
    bne.w base+0x1902
cancelunsafe:
    clr.b -19(%a6)
    cmpi.l #0x10001,2080(%a3)
    bne.w base+0x1902
    clr.w -(%sp)
cancelcall:
    move.l %d5,-(%sp)
    move.l %a3,-(%sp)
    bsr.w base+0x1602
    addq.w #2,%sp
    bra.w base+0x1902
classify:
    movea.l %d7,%a0
    cmpi.w #1,2080(%a3)
    bne.s normal
    move.w #9,(%a0)
    bra.w base+0x194c
normal:
    move.w #6,(%a0)
    bra.w base+0x192a
checkend:
    move.l -24(%a6),%d0
    cmp.l 36(%a4),%d0
    bne.w base+0x1a76
    movea.l %d7,%a0
    tst.b -19(%a6)
    beq.w base+0x1a76
    cmpi.w #5,(%a0)
    bne.s checkplay
    cmpi.w #0x4a4e,36(%a4)
    bne.w base+0x1a76
    bra.w base+0x1986
checkplay:
    cmpi.w #9,(%a0)
    bne.w base+0x1a76
    cmpi.w #0x4f4e,36(%a4)
    bne.w base+0x1a76
    bra.w base+0x1986
ack:
    move.l #0x504c4159,%d0
    cmpi.l #9,12(%a4)
    beq.s emit
    move.l #0x46554c4c,%d0
    bsr.w opcode
    tst.w -26(%a6)
    beq.s emit
    swap %d0
    move.w -26(%a6),%d0
    swap %d0
emit:
    move.w -22(%a6),%d0
    move.l %d0,36(%a4)
    bra.w base+0x19b6

/* Collect after Return. A finished card cannot retrigger while waiting.
   If running, send one request to end at an event boundary. */
collect:
    movem.l %d0-%d6/%a0-%a2,-(%sp)
    moveq #0,%d7
    cmpi.w #0x05fa,ENDCB+KEY(%a4)
    bls.w pcmjoin
    clr.w -(%sp)
    move.l %a3,-(%sp)
    move.l %a4,-(%sp)
    bsr.w base+0x10d4
    tst.b (%sp)+
    beq.w bad
    move.w #0x4134,-2(%a6)
    lea 0xfc1e0c,%a1
    move.w #1999,%d3
    moveq #0,%d4
    moveq #0,%d5
    moveq #0,%d6
poll:
    move.w (%a1),%d0
    tst.w -2(%a6)
    lsr.w #8,%d0
    beq.s running
    cmp.w %d0,%d5
    beq.s same
    move.w %d0,%d5
    moveq #0,%d6
same:
    addq.w #1,%d6
    cmpi.w #3,%d6
    beq.s done
    bra.s pause
running:
    moveq #0,%d6
    cmpi.w #2,%d4
    beq.s pause
    addq.w #1,%d4
    cmpi.w #2,%d4
    bne.s pause
    move.w #0xc300,%d0
stopcmd:
    move.w %d0,-6(%a1)
    tst.w -2(%a6)
pause:
    move.w #499,%d0
delay2:
    dbra %d0,delay2
    dbra %d3,poll
    moveq #0,%d5
done:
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
    bsr.w finishpage
    lea 0xfc0000,%a1
    moveq #0,%d1
    moveq #0,%d2
readback:
    move.w (%a1)+,%d0
    tst.w -2(%a6)
    lsr.w #8,%d0
    cmpi.w #0x700,%d1
    blo.s regular
    cmpi.w #0x706,%d1
    bls.s mailbox
regular:
    cmp.b (%a2),%d0
    bne.w bad
    bra.w advancecheck
mailbox:
    cmpi.w #0x700,%d1
    bne.s second
    cmpi.b #0x5a,%d0
    bne.w bad
    bra.s advancecheck
second:
    cmpi.w #0x701,%d1
    bne.s count
    cmpi.b #0xa5,%d0
    bne.w bad
    bra.s advancecheck
count:
    cmpi.w #0x702,%d1
    bne.s command
    cmpi.b #0xd2,%d5
    beq.w reset_count
    tst.w %d0
    beq.w bad
    cmp.b 0x148-0x702(%a2),%d0
    bhi.w bad
    move.w %d0,%d2
    lea 0x800-0x702-2(%a2),%a0
    adda.w %d2,%a0
    adda.w %d2,%a0
    bra.s advancecheck
command:
    cmpi.w #0x703,%d1
    bne.s checksum
    cmpi.w #2,%d4
    beq.s sent
    cmpi.b #0xa1,%d0
    bne.s bad
    bra.s advancecheck
sent:
    cmpi.b #0xc3,%d0
    bne.s bad
    bra.s advancecheck
checksum:
    cmpi.w #0x706,%d1
    beq.s marker
    cmpi.b #0xd2,%d5
    beq.w reset_pair
    cmp.b (%a0)+,%d0
    bne.s bad
    bra.s advancecheck
marker:
    cmp.w %d5,%d0
    bne.s bad
advancecheck:
    addq.l #1,%a2
    addq.w #1,%d1
    cmpi.w #2048,%d1
    blo.w readback
    cmpi.b #0xd2,%d5
    beq.w reset_ok
    cmpi.b #0x3c,%d5
    bne.s stopped
    cmp.b 0x148-0x800(%a2),%d2
    bne.s bad
    moveq #1,%d7
    bra.s proof
stopped:
    cmpi.b #0xe5,%d5
    bne.s bad
    cmpi.w #2,%d4
    bne.s bad
    cmp.b 0x148-0x800(%a2),%d2
    bhs.s bad
    moveq #2,%d7
proof:
    movem.l (%sp)+,%d0-%d6/%a0-%a2
    bra.w base+0x16f0
bad:
    movem.l (%sp)+,%d0-%d6/%a0-%a2
    bra.w base+0x16e4
    /* TEST may also rearm a clean restoration in this session.
       The device and pool owner are still held by lcTake. Do not
       recapture SRAM, discard any recorded error or grant a write.
       Any failed check leaves the transaction in phase 5 or refused. */
    .org 0x2350
recheck:
    cmpi.l #0x54455354,%d6
    bne.s normaltest
    movea.l %d7,%a0
    cmpi.w #5,(%a0)
    bne.s normaltest
    bsr.w clean
    bne.w base+0x1a76
    clr.w -(%sp)
    move.l %d5,-(%sp)
    move.l %a3,-(%sp)
    move.l %a4,-(%sp)
    move.l %d6,-(%sp)
    bsr.w base+0xe40         /* lcKeep, same TEST computation as first time */
    tst.b (%sp)+
    beq.w base+0x1a76
    bsr.w clean
    bne.w base+0x1a76
    clr.l 2080(%a3)
    clr.l 2084(%a3)
    clr.w 2088(%a3)
    move.l %a3,-(%sp)
    bsr.w base+0x29a         /* lqSync, rebuild inverse log */
    movea.l %d7,%a0
    move.w #8,(%a0)          /* lcDone checks the new record before publication */
    bra.w base+0x1a72
normaltest:
    cmpi.l #0x53415645,%d6
    bra.w base+0x1a14
clean:
    clr.w -(%sp)
    move.l %a3,-(%sp)
    move.w #5,-(%sp)
    bsr.w base+0x302         /* lqSound, including the inverse log */
    tst.b (%sp)+
    beq.s unclean
    cmpi.l #0x00020000,2080(%a3)
    bne.s unclean
    cmpi.l #0x00010000,2084(%a3)
    bne.s unclean
    tst.w 2088(%a3)
    rts
unclean:
    moveq #1,%d0
    rts
    .org 0x2480
/* d5 is stable for three polls. Require matching readback, two boot
   bytes, zero count, valid command and complementary reset bytes.
   Every non-mailbox byte must still match the uploaded image. */
reset_count:
    tst.b %d0
    bne.w bad
    bra.w advancecheck
reset_pair:
    cmpi.w #0x704,%d1
    bne.s reset_second
    cmpi.b #0x69,%d0
    bne.w bad
    bra.w advancecheck
reset_second:
    cmpi.b #0x96,%d0
    bne.w bad
    bra.w advancecheck
reset_ok:
    moveq #3,%d7
    bra.w proof
opcode:
    cmpi.b #3,-19(%a6)
    beq.s isreset
    cmpi.b #2,-19(%a6)
    bne.s keepfull
    move.l #0x53544f50,%d0
keepfull:
    rts
isreset:
    move.l #0x49520000,%d0
    rts
    .org 0x2500
blob:
    .incbin "bank.bin"
    .org 0x2d00
crcset:
    .incbin "songs.crc"
    .org 0x3000
pcmbyte:
    move.b (%a2)+,%d0
    cmpi.w #0x1a7,%d4
    beq.s countlo
    cmpi.w #0x1ac,%d4
    beq.s counthi
    cmpi.w #0x300,%d4
    blo.s gotbyte
    cmpi.w #0x400,%d4
    blo.s mapped
    cmpi.w #0x600,%d4
    bhs.s gotbyte
    movea.l #MEDIA+64-0x400,%a0
    move.b (%a0,%d4.w),%d0
gotbyte:
    rts
mapped:
    lea levels-0x400(%pc),%a0
    move.w -36(%a6),%d1
    add.w %d4,%d1
    move.b (%a0,%d1.w),%d0
    rts
countlo:
    movea.l (%a6),%a0
    movea.l (%a0),%a0
    move.b -41(%a0),%d0
    rts
counthi:
    movea.l (%a6),%a0
    movea.l (%a0),%a0
    move.b -42(%a0),%d0
    rts
    .org 0x3200
levels:
    .incbin "levels.bin"
    .org 0x3700
/* The header and the complete range are both resolved. There is no
   variable device address. Included Songs also require a compiled-in CRC
   for exactly the chosen song and level, prior to any slot writes. */
beginreq:
    lea 2104(%a3),%a0
    moveq #87,%d0
1:  clr.l (%a0)+
    dbra %d0,1b
    move.w -22(%a6),ENDCB+KEY(%a3)
joinreq:
    clr.w -26(%a6)
    cmpi.w #0x05fa,-22(%a6)
    bls.s mediapcm
    movea.l #MEDIA,%a0
    move.l #2304,%d1
    bsr.w checkspan
    movea.l #MEDIA,%a0
    moveq #-1,%d0
    move.w #2303,%d1
crcloop:
    moveq #0,%d2
    move.b (%a0)+,%d2
    eor.l %d2,%d0
    moveq #7,%d2
1:  lsr.l #1,%d0
    bcc.s 2f
    eori.l #0xedb88320,%d0
2:  dbra %d2,1b
    dbra %d1,crcloop
    not.l %d0
    moveq #0,%d1
    move.b -22(%a6),%d1
    subq.w #6,%d1
    lsl.w #2,%d1
    lea crcset(%pc),%a0
    cmp.l (%a0,%d1.w),%d0
    bne.w base+0x1a76
    bra.w proceed
mediapcm:
    movea.l #MEDIA,%a0
    move.l %a0,-30(%a6)
    moveq #64,%d1
    bsr.w checkspan
    movea.l #MEDIA,%a0
    cmpi.l #0x4c4d5430,(%a0)
    bne.w base+0x1a76
    cmpi.w #7580,4(%a0)
    bne.w base+0x1a76
    moveq #0,%d0
    move.w 6(%a0),%d0
    cmpi.w #2,%d0
    blo.w base+0x1a76
    cmpi.w #4095,%d0
    bhi.w base+0x1a76
    move.w %d0,-42(%a6)
    move.l 12(%a0),%d1
    cmpi.l #CAP0,%d1
    bhi.w base+0x1a76
    add.l %d0,%d1
    add.l %d0,%d1
    addi.l #576,%d1
    move.l %d1,-30(%a6)
    bsr.w checkspan
    cmpi.w #0x4f4e,-24(%a6)
    beq.w proceed
    move.l -30(%a6),%d0
    cmp.l ENDCB+SAVESPAN(%a3),%d0
    bne.w base+0x1a76
    move.w -42(%a6),%d0
    cmp.w ENDCB-24(%a3),%d0
    bne.w base+0x1a76
    bra.w proceed
checkspan:
    clr.l -34(%a6)
    move.l #-1,-38(%a6)
    move.w #999,-40(%a6)
    pea -40(%a6)
    move.w #0,-(%sp)
    move.l %a0,-(%sp)
    move.l %d1,-(%sp)
    pea -34(%a6)
    pea -38(%a6)
    bsr.w base+0xfc
    tst.w -40(%a6)
    bne.s badspan
    tst.l -34(%a6)
    beq.s badspan
    tst.l -38(%a6)
    bne.s badspan
    rts
badspan:
    addq.l #4,%sp
    bra.w base+0x1a76

    .include "alarm.s"
    .include "stream.s"
    .include "pump.s"
    .org 0x5200
