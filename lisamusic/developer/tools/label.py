"""Apply the Lisa Office System desktop label and window bounds to a clean P06A install disk.

Only applies to this single-disk P06A layout. The final build pass recalculates
the DC42 data checksum. The internal volume name and sector tags stay intact.
"""
import struct

def label_desktop(image):
    if not __debug__:
        raise RuntimeError('Enable validation for the image build')
    assert isinstance(image, bytearray) and len(image) == 419284
    W = struct.Struct('>H')
    data = memoryview(image)[84:409684]
    tags = memoryview(image)[409684:]
    # The setup template has five pages in {!CATALOG}, file ID 5.
    pages = {}
    for i in range(800):
        fid, page = struct.unpack_from('>HH', tags, 12*i + 4)
        if fid == 5:
            assert page not in pages
            pages[page] = data[512*i:512*i+512]
    assert sorted(pages) == list(range(5))
    header = pages[0]
    assert bytes(header[:4]) == b'\x99\x99\x01\x00'
    page = bytearray(b''.join(pages[k] for k in (1, 2, 3, 4)))
    end = 2036
    count, check = struct.unpack_from('>HH', page, end)
    assert (count, check) == (5, 0x9999)
    indices = [end - 2*(i+1) for i in range(count+1)]
    offsets = [W.unpack_from(page, p)[0] for p in indices]
    assert offsets[0] == 0 and offsets == sorted(set(offsets))
    orig, label = b'Diskette', b'LisaMusic Beta'
    # Identify the disk by ID and kind, independently of its title.
    disk = []
    for j, start in enumerate(offsets[:-1]):
        size, prefix, record_id, kind = struct.unpack_from('>HHIH', page, start+4)
        assert prefix == 56 and offsets[j+1]-start == (size+prefix+1)//2*2
        assert W.unpack_from(page, start+54)[0] == size+prefix
        if (record_id, kind) == (1, 25):
            disk.append(j)
    assert len(disk) == 1
    j = disk[0]
    start, tail = offsets[j:j+2]
    old = bytes(page[start+56:tail])
    if old != label:
        assert old == orig and W.unpack_from(header, 4)[0] == 2
        delta = len(label)-len(orig)
        limit = offsets[-1]
        assert limit+delta <= min(indices)
        assert page[limit:limit+delta] == b'\xff'*delta
        page[tail+delta:limit+delta] = page[tail:limit]
        page[start+56:tail+delta] = label
        W.pack_into(page, start+4, len(label))
        W.pack_into(page, start+54, 56+len(label))
        for k in range(j+1, len(offsets)):
            W.pack_into(page, indices[k], offsets[k]+delta)
        # Match the LIBDB header update in the owner's native LOS 3 rename.
        W.pack_into(header, 4, 3)
    else:
        assert W.unpack_from(header, 4)[0] == 3
    # Desktop Manager TcatRec.openRect, stored as top, left, bottom, right.
    # Two 120-pixel icon columns plus space for the scroll controls. Keep the origin.
    saved = struct.unpack_from('>hhhh', page, start+18)
    wanted = (40, 10, 136, 306)
    assert saved in ((40, 10, 290, 640), wanted)
    struct.pack_into('>hhhh', page, start+18, *wanted)
    for k in range(4):
        pages[k+1][:] = page[k*512:(k+1)*512]
