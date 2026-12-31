"""Lisa Office System 3 icon strike. Rows have four 48-bit cells."""
from pathlib import Path

def make_icon():
    # Left bearing, cell geometry, strike length, location and width tables.
    header=bytes.fromhex('00030000000200300000ffe000300020018a000000200000000c')
    tail=bytes.fromhex('000000300060009000c00030003000300030ffff')
    def ink(x,y):
        for a,b in ((13,25),(30,20)):
            # Slanted note head.
            if ((x-a)+(y-b)*0.65)**2/6.6**2 + (y-b)**2/3.35**2 <= 1: return True
        if 16<=x<=18 and 8<=y<=25: return True
        if 33<=x<=35 and 3<=y<=20: return True
        if 16<=x<=35 and 0<=19*(y-8)+5*(x-16)<85: return True
        return False
    def echo(x,y):
        if x>=38 and 6<=y<=17:
            return (4.3<=((x-35)**2+0.65*(y-11.5)**2)**.5<=5.8 and 8<=y<=15
                    or 8.3<=((x-35)**2+0.65*(y-11.5)**2)**.5<=9.7)
        return False
    rows=bytearray()
    for y in range(32):
        doc=sum(1<<(47-x) for x in range(48) if ink(x,y))
        tool=doc|sum(1<<(47-x) for x in range(48) if echo(x,y))
        # Desktop Manager highlights a no-document tool with data XOR mask.
        # Use a rounded 3 x 2 pixel margin around the music and sound waves.
        # The 48 by 32 character advance, normal graphic and document stay as before.
        def backed(x,y):
            return any(ink(u,v) or echo(u,v)
                       for v in range(max(0,y-2),min(32,y+3))
                       for u in range(max(0,x-3),min(48,x+4))
                       if 4*(u-x)**2+9*(v-y)**2<=40)
        mask=sum(1<<(47-x) for x in range(48) if backed(x,y))
        assert tool & ~mask == 0
        for m in (doc,tool,mask):
            rows.extend(m.to_bytes(6,'big'))
        rows.extend(bytes([0x55 if y%2 else 0xaa])*6)
    out=header+rows+tail
    assert len(out)==814
    return out

if __name__=='__main__':
    Path(__file__).with_name('LMICON').write_bytes(make_icon())
