"""P04K Z80 meter. Keep P04I timing intact for the reference. For the
two-interrupt path separate meter merge, sequence update, and tag probes."""
def metered(z,fast=False):
    a=bytearray(z)
    assert a[0x179:0x17f]==bytes.fromhex('7d fe 80 c2 21 01')
    assert not any(a[0x250:]) and len(a)==768
    a[0x179:0x17f]=bytes.fromhex('c3 50 02 00 00 00')
    code=bytearray()
    labels={}
    fixes=[]
    def emit(h): code.extend(bytes.fromhex(h))
    def label(name): labels[name]=len(code)
    def jr(h,name):
        emit(h+' 00')
        fixes.append((len(code)-1,name))
    if fast:
        # Advance C by exactly two on every sample. Do not patch the
        # deadline path from SRAM runtime parameters on this variant.
        assert a[0xb1:0xb7]==bytes.fromhex('3a 19 07 32 22 01')
        a[0xb1:0xb7]=bytes(6)
        a[0x121:0x12b]=bytes.fromhex('0c 0c 16 00 c3 58 01 00 00 00')
        emit('7d e6 07 c2 21 01')        # LD A,L / AND 7 / JP NZ,next
        emit('cb 5d')                    # BIT 3,L
        jr('28','probe')                # multiples of 16
        emit('7d fe 78 ca 7f 01')       # at 120 only, advance B and poll cancel
        emit('fe 08 c2 21 01')          # at 8 only, merge previous meter
    else:
        emit('7d e6 0f c2 21 01 7d fe 10')
        jr('20','probe')
    emit('3a 20 07 6f 3a 21 07 bd')     # compare peak with previous late point
    jr('30','clear')
    emit('7d 32 21 07')
    label('clear')
    emit('af 32 20 07')                 # reset local meter
    emit('2e 08 c3 21 01' if fast else '2e 10')
    label('probe')
    emit('cb 44')                       # BIT 0,H
    jr('20','odd')
    emit('3a 0c 07')
    jr('18','check')
    label('odd')
    emit('3a 0b 07')
    label('check')
    emit('b7')
    if fast: emit('c2 21 01')
    else: jr('20','resume')
    emit('7d 32 20 07')
    label('resume')
    emit('c3 21 01' if fast else '7d fe 80 c2 21 01 c3 7f 01')
    for i,name in fixes:
        assert 0<labels[name]-i-1<128
        code[i]=labels[name]-i-1
    assert len(code)<0xb0
    a[0x250:0x250+len(code)]=code
    return a
