"""Create a local tagged, single-sided 400K test volume from the supplied blank."""
from pathlib import Path
import base64
import json
import struct
import media

def u(b,i,n=2):
    return int.from_bytes(b[i:i+n],'big')

def maker(blank):
    template = Path(__file__).resolve().parents[1]/'maker/Disk_Maker.template.html'
    html = template.read_text(encoding='utf-8')
    assert html.count('__LOS_TEMPLATE__') == 1
    parts = []
    for i in range(0,len(blank),512):
        chunk = blank[i:i+512].rstrip(b'\0')
        if chunk:
            parts.append([i,base64.b64encode(chunk).decode('ascii')])
    return html.replace('__LOS_TEMPLATE__',json.dumps(parts,separators=(',',':'))).encode()

def install(tools, resources, blank):
    run, wd = tools.run, tools.wd
    b=bytearray(blank)
    # Like the tested Disk Maker, refresh the stale duplicate volume descriptor.
    base=84+28*512
    mirror=base+270*512
    b[mirror:mirror+512]=b[base:base+512]
    for p in (0,270):
        m=84+(p+28)*512
        b[m+6:m+10]=bytes.fromhex('4c4d3602')
        b[m+12:m+45]=b'\x06LM06A2'.ljust(33,b'\0')
    struct.pack_into('>I',b,72,media.dc(b[84:409684]))
    img=wd/'LM06A2.IMG';img.write_bytes(b)
    orig=media.read(img)
    assert len(orig)==3 and all(n.startswith('{!') for n in orig)
    ft='file-system-tools/LisaFileSystemToolPerFile.py'
    for name,path in resources.items():
        log=run(ft,'add',img,path,name)
        print('Added',name, path.stat().st_size)
    result=run('installtool/installtool.py','N',img,'571','N','Y','48','40','672','316','LisaMusic Beta 2')
    print(result.strip()[-450:])
    b=bytearray(img.read_bytes())
    from label import label_desktop
    label_desktop(b)
    labeled=bytes(b)
    label_desktop(b)
    assert b==labeled
    print('PASS idempotent desktop name and disk rectangle')
    # The template includes its backup descriptor in the reported free count.
    # The bitmap has it allocated. Use the same convention as Disk Maker.
    bm=b[base+512:base+1024]
    used={i for i in range(772) if bm[i>>3]&(1<<(i&7))}
    # 22 sectors used before installation. Each resource adds a file descriptor and payload.
    assert 270 in used and len(used)==22+sum(1+(p.stat().st_size+511)//512 for p in resources.values())
    assert u(b,base+186,4) in [772-len(used),773-len(used)]
    struct.pack_into('>I',b,base+186,772-len(used))
    print('PASS allocation map and mirrored free sectors', 772-len(used))
    b[mirror:mirror+512]=b[base:base+512]
    struct.pack_into('>I',b,72,media.dc(b[84:409684]))
    img.write_bytes(b)
    listing=run('file-system-tools/LisaFileSystemTool.py','list-los',img)
    print(listing.split('File system version')[-1].strip())
    assert 'LisaMusic Beta 2' in listing and '571' in listing and 'LisaMusic Beta 2 Paper' not in listing
    assert listing.count('LisaMusic Beta')>=2 and 'Diskette          micro disk' not in listing
    snap=img.read_bytes()
    assert snap[:72]==blank[:72] and snap[80:84+28*512]==blank[80:84+28*512]
    out=media.read(img)
    assert set(out)==set(resources)|set(orig)
    for k,path in resources.items():
        assert out[k]==path.read_bytes(),k
        host=wd/('copy'+k)
        run(ft,'get-binary',img,k,host)
        assert path.read_bytes()==host.read_bytes()
    assert img.read_bytes()==snap
    print('PASS DC42 header and both checksums, catalog, sector tags, two readbacks, stock boot area')
    return snap
