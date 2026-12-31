"""P05E, selection 6. Traditional melody, Jean Elouis, 1806, printed p. 3.
Public-domain source https://archive.org/details/AuldLangSyne29577
Vocal line simplified to a sixteenth grid, ornaments omitted. New bass,
answer and dynamics for the 64-point P04H mixer. No recorded samples.
"""
from pathlib import Path
import struct
# One digit = one or more sixteenths, in the original key of F.
# A pickup + 15 full measures + six slots at the final cadence.
tune = [
 'c2',
 'f3 f1 f2 a2','g3 f1 g2 a2','f1 f3 a2 C2','D6 D2',
 'C3 a1 a2 f2','g3 f1 g2 a2','f3 d1 d2 c2','f6 C2',
 'C1 a3 a1 f3','g3 f1 g2 a2','C1 a3 a3 C1','D6 F2',
 'C2 a2 a2 f2','g3 f1 g2 a2','f1 d3 d3 c1','f6']
pitch=dict(c=60,d=62,f=65,g=67,a=69,C=72,D=74,F=77)

# Eight slots per measure, pairs of (root, two successive answer notes).
# Sparse pickup, moving inner line on the repeat, a softer last cadence.
parts=[
 [(0,0,0)],
 [(41,0,57),(48,0,57),(41,60,57),(45,60,0)],
 [(48,55,0),(43,58,0),(48,52,55),(48,58,55)],
 [(41,57,0),(48,60,57),(45,60,57),(41,57,60)],
 [(46,53,58),(53,62,58),(46,53,58),(50,58,0)],
 [(45,57,60),(48,53,0),(41,60,57),(45,60,57)],
 [(48,52,55),(43,58,55),(48,52,55),(45,53,60)],
 [(46,58,53),(41,58,53),(48,55,58),(48,52,55)],
 [(41,53,57),(48,60,57),(41,53,0),(48,57,60)],
 [(41,57,60),(48,65,60),(45,60,57),(41,60,57)],
 [(48,55,58),(43,58,55),(48,52,55),(45,53,60)],
 [(41,57,60),(45,65,60),(48,57,60),(41,65,57)],
 [(46,58,62),(53,65,62),(46,58,62),(50,65,62)],
 [(45,60,65),(48,65,60),(41,57,60),(45,60,57)],
 [(48,52,55),(43,58,55),(48,52,55),(45,53,60)],
 [(46,58,62),(41,58,53),(48,55,58),(48,52,55)],
 [(41,53,57),(48,60,57),(41,60,60)]]
# Each envelope is 16 slices. Articulate the start and end separately.
# Lead uses a 3-bit level, bass and reply use 2 bits each.
env=[
 ('2456777766666666','1222222222221111','0123333322221100'), # attack
 ('6666666666666655','0111111111111110','0123322222211000'), # legato
 ('5555555555544321','1222222222211100','0123333322221100'), # release
 ('2456777766655431','0111111111111110','0123322222211000'), # short
 ('6666666666666555','1222222222211100','0123333322221100'), # sustained pulse
 ('5555555555444321','0111111111111110','0123322222211000'), # soft release
 ('5555555444444333','1111111111111110','0122222211111000'), # final diminuendo
 ('3333322221110000','1111110000000000','1111000000000000')]
def rows():
    assert len(tune)==len(parts)==17
    out=[]
    for bar,(line,band) in enumerate(zip(tune,parts)):
        beat=[(b,z) for b,x,y in band for z in (x,y)]
        i=0
        for k,d in line.split():
            for j in range(int(d)):
                a=pitch[k]
                b,c=beat[i]
                if int(d)==1: e=3
                elif not j: e=0
                elif j==int(d)-1: e=5 if i%2 else 2
                else: e=1 if i%2 else 4
                if bar==16 and i>=4:e=i+2
                out.append((a,b,c,e))
                i+=1
        assert i==len(beat),bar
    assert len(out)==128
    return out

def newpage(first):
    # Lift proven mix/ISR and table addresses from the verified first page.
    p=bytearray(first)
    assert len(p)==2048 and [p[i] for i in (270,288,310,328)]==[5,40,24,96]
    # 6 bursts x 24 samples, so the length and free space test stay intact.
    p[270],p[328]=6,128
    notes=rows()
    keys=sorted(set(k for row in notes for k in row[:3])|{0})
    assert len(keys)<=30
    p[0x2c4:0x500]=bytes(0x23c)
    for i,k in enumerate(keys):
        hz=440*2**((k-69)/12) if k else 0
        struct.pack_into('<H',p,0x2c4+2*i,3*round(hz*65536/22740))
    for i,(a,b,c,e) in enumerate(notes):
        zone=0 if b<=35 else 1 if b<=42 else 2 if b<=47 else 3
        p[768+4*i:772+4*i]=bytes([0xc4+2*keys.index(k) for k in (a,b,c)]+[16*e+zone])
    for i,(a,b,c) in enumerate(env):
        assert len(a)==len(b)==len(c)==16
        p[504+16*i:520+16*i]=bytes(int(x)*32+int(y)*4+int(z) for x,y,z in zip(a,b,c))
    return bytes(p)

def render(p):
    pos=[0,0,0]
    pcm=bytearray(); seals=bytearray()
    s=0x1d0f
    def value(i):return (p[i]+128)%256-128
    for row in range(768,768+4*p[328],4):
        inc=[int.from_bytes(p[512+i:514+i],'little') for i in p[row:row+3]]
        pat=p[row+3]
        for sl in range(16):
            env=p[504+(pat&112)+sl]
            l,b,r=(env>>5 if inc[0] else 0,(env>>2)&3 if inc[1] else 0,env&3 if inc[2] else 0)
            for _ in range(p[270]*p[310]):
                for i in range(3):pos[i]=(pos[i]+inc[i])&65535
                y=128+value(1536+(pos[0]>>11)*8+l)+value(1536+(pos[2]>>11)*8+r)
                if b:y+=value(1280+(pos[1]>>10)*4+(pat&3))>>(3-b)
                pcm.append(y)
                s=((s<<1)+(s>>15)+y)&65535
        seals.extend(struct.pack('<H',s))
    return bytes(pcm),bytes(seals)

def guarded(q):
    """Z80 reset entry for a freshly uploaded or already armed page.
    Preserve IM 1, stack, waveform data, ISR timing and the normal exit.
    The power-on path is invoked only after a verified full-page upload.
    """
    r=bytearray(q)
    def patch(addr,old,new):
        a,b=bytes.fromhex(old),bytes.fromhex(new)
        assert len(a)==len(b) and r[addr:addr+len(a)]==a
        r[addr:addr+len(a)]=b
    assert r[:6].hex()=='f3ed5631fc07' and r[9:12].hex()=='220007'
    assert r[0x700:0x707].hex()=='000000a1000000'
    assert r[0x1d6:0x1dc].hex()=='af2107070612' and r[0x1f0:0x1f6].hex()=='7932060718fe'
    patch(6,'215aa5','c3d007')  # DI IM1 LD SP,$7fc then JP $7d0
    # Guard above all four 4-byte mixer patches, below the stack. Cold entry loads HL
    # with the original cookie and resumes at the original store.
    patch(0x7d0,'00'*14,'2a0007 7d b4 c22f00 215aa5 c30900')
    # Both cold and warm entries have interrupts off. On a warm entry
    # disable gain before changing the DAC and never run the mixer again.
    patch(0x02f,'00'*9,'af 320080 d300 c3de07')
    # Preserve any previously published terminal marker (including errors).
    # Otherwise publish count zero, complement bytes and D2. Reuse the
    # original scratch scrub so D2 is written last, then spin with DI.
    patch(0x7de,'00'*21,'3a0607 b7 c2f401 320207 216996 220407 0ed2 c3d601')
    patch(0x1e8,'2ed00630','2ef4060c')
    return bytes(r)

def pack(driver):
    # Six $700 entries, followed by one common $200 pair of wave tables.
    # Each entry is the private prefix, mailbox page, then prefix checksums.
    pages=[driver[i:i+2304] for i in range(0x2500,0x5200,2304)]
    p=newpage(pages[0][:2048])
    pages.append(p+render(p)[1])
    pages=[guarded(q) for q in pages]
    waves=pages[0][0x500:0x700]
    assert all(len(q)==2304 and q[0x500:0x700]==waves for q in pages)
    bank=b''.join(q[:0x500]+q[0x700:] for q in pages)+waves
    assert len(bank)==0x2c00
    return bank+bytes(256)
