"""Assemble the five original scores. Each CSV row is one event.
Pitches are MIDI numbers with zero for rest. Envelope is the high nibble.
"""
import csv
import struct
from pathlib import Path
from functools import lru_cache
import player
from timbres import WAVES, MAILBOX, ENVELOPES, LANTERNS

def signed(v):
    return (v+128)%256-128

titles=['Night Flight','Glass Coast','Afterglow','Blue Heron','Lanterns']
# Count * length is samples per envelope slice at 7,580 Hz.
specs={1:(5,24),2:(5,26),3:(5,25),4:(6,26),5:(8,17)}

def rows(n):
    with Path(__file__).with_name(f'song{n}.csv').open() as f:
        records = csv.reader(f)
        assert next(records) == ['lead','bass','reply','envelope']
        for row in records:
            yield tuple(map(int, row))

def zone(k):
    # The original high zone covers the top octave of the older bass parts.
    return 0 if k<=35 else 1 if k<=42 else 2 if k<=47 else 3

@lru_cache(None)
def firmware(n=1):
    assert n in specs
    p = bytearray(2048)
    p[0x1f8:0x278] = LANTERNS if n == 5 else ENVELOPES
    p[0x500:0x700] = WAVES
    p[0x700:] = MAILBOX
    code=player.code(3,*specs[n],bass_points=64)
    p[:0x1f8]=code[:0x1f8]
    p[0x278:len(code)]=code[0x278:]
    score=list(rows(n))
    p[328]=len(score)
    keys=sorted(set(k for row in score for k in row[:3])|{0})
    assert len(keys)<=30
    p[0x2c4:0x500]=bytes(0x500-0x2c4)
    for i,k in enumerate(keys):
        step=3*round(440*2**((k-69)/12)*65536/22740) if k else 0
        struct.pack_into('<H',p,0x2c4+i*2,step)
    for j,(a,b,c,e) in enumerate(score):
        assert 0<=e<=0x70 and e%16==0 and (b==0 or 33<=b<=57)
        p[768+4*j:772+4*j]=bytes([0xc4+2*keys.index(k) for k in (a,b,c)]+[e|zone(b)])
    assert len(p)==2048 and p[0x719]==3 and p[0x290]==0xfc
    return bytes(p)

@lru_cache(None)
def reference(page):
    # Independent integer accumulator model. The only bass mixer change
    # is an AND mask, so there is no additional per-sample instruction.
    div=page[0x719]
    width=256-page[0x290]
    assert width in (2,4,8)
    bursts,length=page[270],page[310]
    assert bursts and 0<length<=31
    phases=[0]*3
    pcm=bytearray();seals=bytearray();check=0x1d0f
    for j in range(page[328]):
        *index,shape=page[0x300+j*4:0x304+j*4]
        steps=[struct.unpack_from('<H',page,0x200+k)[0] for k in index]
        assert shape&7<width
        for env in page[0x1f8+(shape&0x70):0x208+(shape&0x70)]:
            g=[env>>5 if steps[0] else 0,(env>>2)&3 if steps[1] else 0,env&3 if steps[2] else 0]
            for _ in range(bursts*length):
                for k in range(3):phases[k]=(phases[k]+steps[k])&65535
                lead=signed(page[0x600+(phases[0]>>11)*8+g[0]])
                reply=signed(page[0x600+(phases[2]>>11)*8+g[2]])
                low=signed(page[0x500+(phases[1]//(256*width))*width+(shape&7)])
                v=128+lead+reply+(low>>(3-g[1]) if g[1] else 0)
                pcm.append(v)
                check=(((check<<1)|(check>>15))+v)&65535
        seals.extend(struct.pack('<H',check))
    return bytes(pcm),bytes(seals)

def bank():
    return b''.join(p+reference(p)[1].ljust(256,b'\0') for p in map(firmware,range(1,6)))
