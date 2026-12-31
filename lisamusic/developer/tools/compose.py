"""Compose the exact P06A2 driver from a known base and two sparse sections.

File offsets include the Lisa executable header. Do not generalize this
layout to a new driver. An ordinary driver needs only the native link.
"""
from hashlib import sha256
from pathlib import Path
import re
import shutil
import struct
import subprocess
import zlib

ROOT = Path(__file__).resolve().parents[1]
BASE = 'c4fd9d8b16ec9e22c742e08f1c94ec428a5861a0a14f92082472de54b4774b23'
FINAL = 'a841cd8a5969de66a2fb25350dd951eaa267d130d35178cddfd6792b2946ffc7'
MAIN = [(0x8a,0x8e),(0xa0c,0xa0e),(0x1b64,0x1b66),(0x1b68,0x1b6a),
        (0x1d04,0x1d06),(0x3fe,0x406),(0x1018,0x1020),(0x11c4,0x14f6),
        (0x1616,0x161c),(0x16dc,0x16e4),(0x1724,0x1728),(0x173e,0x1742),
        (0x18ba,0x18d2),(0x18fe,0x1902),(0x1924,0x192a),(0x196a,0x1986),
        (0x19ae,0x19b6),(0x1a0e,0x1a14),(0x2050,0x5200)]
OPEN = [(0xde0,0xde4),(0x17ce,0x17d2),(0x2400,0x2478)]

def extend(src):
    if sha256(src).hexdigest() != BASE:
        raise SystemExit('Unexpected base link. Check LDP3ONE.MAP and the support kit.')
    # Increase the segment and the corresponding executable record by $3200.
    # Move the terminator by the same amount and keep 512-byte file alignment.
    d = bytearray(42*512)
    d[:0x204c] = src[:0x204c]
    d[0x524c:0x5258] = src[0x204c:0x2058]
    for pos, old in [(0x50,0x1fca),(0x84,0x1fca),(0x5252,0x1fc2)]:
        assert struct.unpack_from('>H',d,pos)[0] == old
        struct.pack_into('>H',d,pos,old+0x3200)
    # Permit running phase 9 and retire the old one-word bench operation.
    assert d[0x7dd] == 8
    d[0x7dd] = 9
    for pos in (0xe04,0xfa6,0x18b2):
        assert d[pos:pos+4] == b'WORD'
        d[pos:pos+4] = b'PLAY'
    d[0x1f80:0x2042] = bytes(194)
    return d

def assemble(wd, prefix, name, expected):
    subprocess.run([prefix+'as','-m68000','-o',name+'.o',name+'.s'],cwd=wd,check=True)
    subprocess.run([prefix+'objcopy','-O','binary','-j','.text',name+'.o',name+'.bin'],
                   cwd=wd,check=True)
    data = (wd/(name+'.bin')).read_bytes()
    assert len(data) == expected, name
    return data

def make(wd, prefix, src, native):
    d = extend(src) if native else bytearray(src)
    if not native and sha256(d).hexdigest() != FINAL:
        raise SystemExit('Expected the unmodified P06A2 driver resource.')
    for p in (ROOT/'driver').iterdir():
        if p.is_file():
            shutil.copy(p,wd)
    # Clear both sparse regions even in the supplied-beta comparison path.
    for a,b in MAIN + OPEN:
        d[a:b] = bytes(b-a)
    for name, size, spans in [('driver',0x5200,MAIN),('reopen',0x2478,OPEN)]:
        code = assemble(wd,prefix,name,size)
        for a,b in spans:
            d[a:b] = code[a:b]
        assert all(not value or value == d[i] for i,value in enumerate(code)), name
    if sha256(d).hexdigest() != FINAL:
        raise SystemExit('Unexpected driver bytes. No disk will be made.')
    # The application verifies a signed CRC32 value for each 512-byte block.
    entries = re.findall(r'want\[(\d+)\] := (-?\d+);',(ROOT/'player/ULMSND.TEXT').read_text())
    assert len(entries) == 42
    for k,(block,crc) in enumerate(entries):
        assert int(block) == k and zlib.crc32(d[k*512:(k+1)*512]) == int(crc)&0xffffffff
    return bytes(d)
