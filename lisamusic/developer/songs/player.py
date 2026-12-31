"""P04G. Assemble the interrupt player into a 2 KiB LisaDAC SRAM image.
Tiny fixed-opcode emitter. All operands are little endian. No external
assembler required. See the developer guide for the host interface.
"""
import struct

def code(div, bursts, length, bass_points=32):
    assert bass_points in (32,64,128)
    # The producer is copied to scratch. Immediate operands there change
    # only between notes (steps), between slices (levels), or at commit.
    # No instruction in the caller or interrupt handler is modified.
    assert 1<=length<=31 and 1<=bursts<=255 and 2<=div<=8
    a=bytearray()
    labels={}
    refs=[]
    def mark(s):labels[s]=len(a)
    def org(p):
        assert len(a)<=p,(len(a),p)
        a.extend(bytes(p-len(a)))
    def x(h): a.extend(bytes.fromhex(h))
    def b(n): a.append(n)
    def w(n): a.extend(struct.pack('<H',n))
    def op(hexcode,addr):
        x(hexcode)
        if type(addr)==str:refs.append((len(a),addr));w(0)
        else:w(addr)
    # Inline, contiguous mixer. Phase registers HL, IX, IY. PUSH IX/IY,
    # POP DE reads the high bytes using documented instructions. A high byte AND F8 selects the
    # row directly, so we pay no phase shifts per sample.
    m=bytearray()
    steps=[];levels=[]
    def mx(h):m.extend(bytes.fromhex(h))
    for j,prefix in enumerate(('','dd','fd')):
        steps.append(0x720+len(m)+1)
        mx('11 00 00 '+prefix+' 19')
        mx(prefix+' e5 d1 7a' if prefix else '7c')
        # For bass the low bits select 8, 4 or 2 waveforms.
        # Only this AND immediate changes. The timings stay fixed.
        mx('e6')
        m.append(256-256//bass_points if j==1 else 0xf8)
        levels.append(0x720+len(m)+1)
        mx('f6 00 5f 16 '+('05' if j==1 else '06')+' 1a') # wave[phase,level]
        if j==1:
            volume=0x720+len(m)
            mx('00 00 00 00')                # logical volume via SRA / NOP / XOR
        if j:mx('81')                           # add a,c
        if j<2:mx('4f')                         # ld c,a
    mx('ee 80')                              # signed sum to offset binary
    head=0x720+len(m)+1
    mx('11 80 07 12 1c cb b3 7b 32')           # (DE)=sample, INC E, RES 6,E
    m+=struct.pack('<H',head)                    # publish only after the store
    mx('10');m.append((-len(m)-1)&255)           # DJNZ mixer
    mx('c9')
    assert len(m)<=96
    # Start muted. Establish the signature and ISR bank before EI.
    x('f3 ed 56 31 fc 07 21 5a a5 22 00 07')  # DI, IM1, SP, magic
    x('af 32 00 80 3e 80 d3 00 32 10 07')      # gain 0, DAC midpoint, tail=80
    x('06 ff 10 fe 3e 01 32 00 80')            # settle, gain 1
    x('21 0f 1d 11 80 07 0e 80 d9 3e');b(div);x('08') # seed, tail, last, A'
    op('c3','init')
    # IM1. A' counts down at 22,740 Hz. DE'=consumer, C'=last DAC,
    # HL'=checksum of bytes *actually output*. No foreground checksum.
    org(0x38)
    x('08 3d');op('c2','retirq')                # EX AF, DEC A, JP NZ
    x('d9');op('3a',head);x('bb');op('ca','starve')
    x('1a d3 00 4f')                            # DAC and last value
    x('29 30 01 2c 85 6f 30 01 24')            # rol16(HL,1) + sample
    x('1c cb b3 7b 32 10 07')                  # advance/publish tail
    mark('reload');x('d9 3e');b(div)
    mark('retirq');x('08 fb ed 4d')            # restore main A/F, EI, RETI
    mark('starve');x('3e e6 32 12 07');op('c3','reload') # sticky underrun
    mark('init')
    op('21','mix');x('11 20 07 01');w(len(m));x('ed b0')
    x('21 00 03 22 08 07')                     # next event
    x('21 00 00 dd 21 00 00 fd 21 00 00')
    mark('event')
    x('e5 2a 08 07 16 02')                     # save lead phase, DE=pitch ptr
    # A non-rest enables that instrument's envelope bits. C4 is a rest.
    # The low three bits in the shape select the bass timbre.
    x('0e 00')                                 # C = mask
    for j,addr in enumerate(steps):
        x('5e 23 7b fe c4 28 04 79 f6');b((0xe0,0x1c,0x03)[j]);x('4f')
        x('1a');op('32',addr);x('1c 1a');op('32',addr+1)
    x('79 32 0a 07 7e 23 22 08 07')            # mask, shape|bass-zone
    x('47 e6 70 32 0b 07 78 e6 07');op('32',levels[1])
    x('e1')
    mark('slice')
    x('e5 3a 0b 07 6f 26 02 11 f8 ff 19 3a 0a 07 a6 4f')   # envelope byte & mask
    x('07 07 07 e6 07');op('32',levels[0])     # lead table
    x('79 e6 03');op('32',levels[2])           # reply steps 0..3
    x('79 e6 0c f6 c0 6f 26 07');op('11',volume);x('01 04 00 ed b0')
    x('e1 3e');b(bursts);x('32 0d 07')
    mark('chunk')
    # Wait until at least length slots are free. Occupancy = (head-tail)&63.
    # A stale tail is conservative, as the reader advances towards head.
    x('e5 21 10 07 11 00 40')
    mark('space')
    op('3a',head);x('96 e6 3f fe');b(64-length);op('da','room')
    x('1b 7a b3');op('c2','space');op('c3','timeout')
    mark('room')
    x('e1 3a 12 07 b7');op('c2','error')
    x('06');b(length);x('cd 20 07 fb')         # fill first chunk before EI
    x('3a 0d 07 3d 32 0d 07');op('c2','chunk')
    op('c3','beat')
    org(0x149)
    mark('beat')
    x('3a 0b 07 3c 32 0b 07 e6 0f');op('c2','slice')
    x('3a 0e 07 3c 32 0e 07 47 3a 48 01 b8');op('ca','full')
    x('3a 03 07 fe c3');op('c2','event')
    x('3e e5');op('c3','drain')
    mark('full');x('3e 3c')
    mark('drain');x('4f 21 10 07 11 00 40')   # wait for played samples
    mark('poll');op('3a',head);x('be');op('ca','empty')
    x('1b 7a b3');op('c2','poll')
    mark('timeout');x('3e e7');op('c3','error')
    mark('empty');x('f3 3a 12 07 b7');op('c2','error');x('79')
    mark('error');x('f3 32 13 07 d9 22 04 07 3a 0e 07 32 02 07') # DI, checksum, count
    # Same gradual ramp as the earlier engine, one code per step.
    x('79 fe 80 28 0f 38 03 0d 18 01 0c 79 d3 00 06 ff 10 fe 18 ec')
    x('0e 80 0d 79 d3 00 06 ff 10 fe 79 b7 20 f4')
    x('0e 10 06 ff 10 fe 0d 20 f9 af 32 00 80')
    x('3a 13 07 4f af 21 07 07 06 12 77 2c 10 fc') # clear 707..718
    x('2e 1a 06 a6 77 2c 10 fc 2e d0 06 30 77 2c 10 fc') # keep 7c0..7cf
    x('79 32 06 07 18 fe')                     # terminal marker last
    assert len(a)<=0x1f8
    org(0x278)
    mark('mix');a.extend(m)
    # Reserve file offset 148h for the event count consumed by the 68000.
    print('size',len(a),labels) if __name__=='__main__' else None
    for i,label in refs:struct.pack_into('<H',a,i,labels[label])
    assert len(a)<=0x2c4,len(a)
    return a

if __name__=='__main__':code(3,6,20)
