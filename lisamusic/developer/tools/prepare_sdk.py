"""Stage five authorized LOS source files in a new local-only directory."""
from pathlib import Path
import argparse
import re
from link import encode

FILES = {
    'DRIVERDEFS':'LDPBDEFS', 'DRIVERSUBS':'LDPBSUBS', 'DRIVERMAIN':'LDPBMAIN',
    'DRIVERASM':'LDPBASM', 'OSINTPASLIB':'LDPBLIB',
}

def unique(folder, stem):
    names = {stem+suffix for suffix in ('.TEXT','.TEXT.UNIX.TXT','.TEXT.TXT','.TXT')}
    hits = [p for p in folder.rglob('*') if p.name.upper() in names and p.is_file()]
    if len(hits) != 1:
        raise SystemExit(f'Expected exactly one {stem} source. Found {len(hits)}. '
                         'Point the command at a narrower folder or stage the five inputs together.')
    return hits[0]

def convert(name, data):
    if data.endswith(b'\xff'):
        data = data[:-1]
    data = data.replace(b'\r\n',b'\n').replace(b'\r',b'\n')
    if name=='DRIVERDEFS':
        for key in (b'DEBUG1',b'TWIGGYBUILD'):
            pattern = rb'(\$SETC\s+' + key + rb'\s*:=\s*)(TRUE|FALSE)\b'
            data,n = re.subn(pattern, rb'\g<1>FALSE',data,flags=re.I)
            if n != 1:
                raise SystemExit('Check the build flags in DRIVERDEFS. Expected one '+key.decode())
    elif name=='DRIVERSUBS':
        # Redirect the unit reference, leaving all other declarations intact.
        data,n = re.subn(rb'\$U[^*}\r\n]*(?:DRIVERDEFS|LDPBDEFS)(?:\.OBJ)?[ \t]*(?=\*|\})',
                         b'$ULDPBDEFS.OBJ',data,flags=re.I)
        if n != 1:
            raise SystemExit('Review the DRIVERDEFS unit path in DRIVERSUBS.')
    return encode(data)

def stage(source, output):
    files = {alias+'.TEXT':convert(name,unique(source,name).read_bytes())
             for name,alias in FILES.items()}
    output.mkdir(parents=True,exist_ok=False)
    for name,data in files.items():
        (output/name).write_bytes(data)
        print(name,len(data),'bytes')
    print('Staged five local inputs. Keep them and generated Apple objects out of Git.')

if __name__ == '__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source',type=Path,help='folder with the five plain-text LOS support sources')
    cli.add_argument('output',type=Path,help='new private directory outside the repository')
    args=cli.parse_args()
    if args.output.exists():
        cli.error('Choose an unused output path')
    stage(args.source,args.output)
