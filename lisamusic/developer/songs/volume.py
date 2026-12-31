from pathlib import Path
import sys
from hashlib import sha256
here=Path(__file__).resolve().parent
def lookup():
    """Nearest unsigned sample at -16, -12, -8, -4 and 0 dB. Midpoint stays fixed."""
    result=bytearray()
    for db in (-16,-12,-8,-4,0):
        gain=10**(db/20)
        plane=bytes(128+round((i-128)*gain) for i in range(256))
        assert plane[128]==128 and list(plane)==sorted(plane)
        assert all(abs(y-128)<=abs(x-128) for x,y in enumerate(plane))
        result.extend(plane)
    assert result[-256:]==bytes(range(256))
    return bytes(result)

def consumer():
    """Relocate the sample step into unused SRAM. Z80 runs on its own timing source.
    On every output keep the raw sample for the prefix checksum and the emitted
    sample in AF' for the existing shutdown ramp. Interrupts use the same stack.
    The live counter E, FIFO token B, target C and page cursor HL survive lookup.
    """
    m=bytearray(stream_image())
    assert len(m)==2048 and sha256(m).hexdigest()=='84685300a046ce5756e4d7d332404264bebf6b1dd9acabb92841d591c626dbf1'
    assert m[0x15a:0x15d]==bytes.fromhex('ca 66 01')
    assert m[0x166:0x16d]==bytes.fromhex('7e d3 00 08 7e 08 f3')
    assert m[0x16c:0x17c]==bytes.fromhex('f3 d9 4f 29 ed 4a d9 fb 00 2c ca 91 01 c3 50 02')
    assert not any(m[0x290:0x400])
    m[0x15a:0x15d]=bytes.fromhex('ca 90 02') # JP Z, emit
    # PUSH BC / LD C,(HL) / LD B,$03 / LD A,(BC) / POP BC
    # OUT (0),A / EX AF,AF' / LD A,(HL)
    step=bytes.fromhex('c5 4e 06 03 0a c1 d3 00 08 7e')+m[0x16c:0x17c]
    m[0x290:0x290+len(step)]=step
    # Reserved at 0300..03ff. The driver writes and checks one immutable table.
    # A second boot must not start again with two stale page buffers.
    assert m[0x5c:0x5f]==bytes.fromhex('210007')
    m[0x5c:0x5f]=bytes.fromhex('c36800')
    guard=bytes.fromhex('210007 7e b7 ca5f00 af 320080 d300 216996 222207 3ed2 321307 320307 18fe')
    assert not any(m[0x68:0x68+len(guard)])
    m[0x68:0x68+len(guard)]=guard
    return bytes(m)

def stream_image():
    """Adapt the project’s LisaVox XL PCM agent to the Lisa Office System mailbox."""
    from agent import b
    from meter import metered
    a = bytearray(b[:768].ljust(768, b'\0'))
    assert a[:3] == bytes.fromhex('c3 54 00')
    # Report final status in SRAM. The Mac XL completion path is never entered.
    a[0x240:] = bytes(len(a) - 0x240)
    a[0x240:0x24d] = bytes.fromhex('3a 13 07 b7 20 02 3e 3c 32 03 07 18 fe')
    start = 0x75 + a[0x74]
    assert a[start:start+4] == bytes.fromhex('af 32 00 80')
    a[0x65:start] = bytes(start - 0x65)
    a[0x65:0x68] = bytes([0xc3, start, 0])
    # The driver fills in a track-specific page count at playback.
    a[0x1a7] = a[0x1ac] = 0
    m = bytearray(2048)
    m[:768] = metered(a, fast=False)
    m[0x703], m[0x70b], m[0x70c], m[0x719] = 0xa1, 1, 2, 3
    return bytes(m)
