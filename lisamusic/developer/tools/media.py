"""Read fresh Disk Maker volumes, verify extents, checks and audio. No writes."""
import struct,zlib,hashlib,sys
from pathlib import Path
def dc(data):
    v=0
    for w, in struct.iter_unpack('>H',data):
        v=(v+w)&0xffffffff
        v=(v>>1)|((v&1)<<31)
    return v
def read(path):
    b=Path(path).read_bytes()
    assert len(b)==419284
    assert struct.unpack_from('>5I',b,64)==(409600,9600,dc(b[84:409684]),dc(b[409696:]),0x20100)
    def u(x,n,l=2):return int.from_bytes(x[n:n+l],'big')
    def page(n,k=1):return b[84+(28+n)*512:84+(28+n+k)*512]
    md=page(0)
    assert u(md,0)==17 and md==page(270) and u(md,120,4)==800
    sl,cat=page(u(md,148,4)),page(u(md,302,4),4)
    out={}
    for i in range(u(cat,2036)-1):
        a=u(cat,2032-2*i)
        fid=u(cat,a+38)
        size=u(cat,a+48,4)
        m=page(u(sl,fid*14,4))
        name=m[1:m[0]+1].decode('ascii')
        assert cat[a+3:a+3+m[0]]==name.encode() and size==u(sl,fid*14+8,4)
        chain=[]
        for j in range(u(m,134)):
            p,c=struct.unpack_from('>IH',m,136+6*j)
            chain+=range(p,p+c)
        assert len(chain)==(size+511)//512
        for r,p in enumerate(chain):
            t=409684+(28+p)*12
            assert (u(b,t+4),u(b,t+6))==(fid,r)
        out[name]=b''.join(map(page,chain))[:size]
    return out
def crc(t,i):return zlib.crc32(t[:i]+bytes(4)+t[i+4:])
def join(x,y):
    full=b''
    for i,b in enumerate([x,y],1):
        a,k,n,total,off,l,c,s,h=struct.unpack_from('>4sHH6I',b)
        assert a==b'LMP0' and i==k and n==2 and off==len(full)==(i-1)*372704
        assert len(b)==l+32 and l==min(total-off,372704) and crc(b,28)==h
        full+=b[32:]
        assert (total,c,s)==(576+2*int.from_bytes(full[6:8],'big')+int.from_bytes(full[12:16],'big'),int.from_bytes(full[60:64],'big'),int.from_bytes(full[8:12],'big'))
    assert len(full)==total
    return full
def decode(t):
    a,rate,n,s,r,z,l=struct.unpack_from('>4sHHIIHB',t)
    assert a==b'LMT0' and rate==7580 and 2<=n<=4095 and n==max(2,(s+255)//256) and s
    assert r<=524288 and len(t)==576+2*n+r and crc(t,60)==int.from_bytes(t[60:64],'big')
    assert 1<=l<=31 and not any(t[19+l:60]) and all(32<=x<=126 for x in t[19:19+l])
    u=bytearray(t[64:576])
    h=0x1d0f
    p=576+2*n
    for i in range(n):
        if i>=2:
            end=p+161+t[p]
            lit=p+161
            val=128
            for j in range(p+1,p+161,5):
                for m in range(8):
                    d=((t[j+1+m//2]>>(4-4*(m%2)))&15) - ((t[j]>>(7-m))&1)*16
                    if d==-16:
                        assert lit<end
                        val=t[lit];lit+=1
                    else:val+=d
                    u.append(val)
            assert lit==end
            p=end
        for v in u[i*256:i*256+256]:h=(((h<<1)|(h>>15))+v)&65535
        assert h==struct.unpack_from('>H',t,576+i*2)[0]
    assert h==z and p==len(t) and not any(v!=128 for v in u[s:])
    print(t[19:19+l].decode(),'bytes',len(t),'samples',s,'pages',n,'packed',r,'sum %04X CRC %08X'%(h,crc(t,60)))
    return bytes(u)
