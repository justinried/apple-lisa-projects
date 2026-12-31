"""Build the native driver lab, player, or all five beta resources offline."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import argparse
import hashlib
import shutil
import tempfile

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT/'tools'),str(ROOT/'songs')]
from link import Tools
import compose, icon, media, image, songs, volume

BLANK = '6f9b948a3bc67702d063f80ba2bc38a37be33fa52576fb2eeb29db4e941d78a1'
BETA = 'cff8af499b757a2f90da697cd322de5a8e44059a3b60c7aac0d3adbf9cfc46b2'
HASHES = {n:h for h,n in (l.split() for l in (ROOT/'RESOURCES.sha256').read_text().splitlines())}

def digest(b):
    return hashlib.sha256(b).hexdigest()

def checked(path, h):
    data = path.read_bytes()
    if digest(data) != h:
        raise SystemExit('Unexpected input '+str(path)+'\nNeed SHA-256 '+h)
    return data

def build(a, work):
    tools = Tools(a.compiler,work,a.sdk)
    if a.target == 'lab':
        tools.support()
        tools.lab()
        return ['HELLODRV.OBJ','HELLODRV.MAP','CLIENT.OBJ']
    if a.target == 'driver':
        tools.support()
        base = tools.base()
    if a.target in ('player','all'):
        tools.player()
        if a.target == 'player':
            print('Development link only. ToolKit alert wording depends on PABC.TEXT.')
            return ['LMPLAYER.OBJ','LMPLAYER.MAP','{T571}PHRASE']
        if a.sdk:
            tools.support()
            base = tools.base()
        else:
            checked(a.beta,BETA)
            ref = media.read(a.beta)
            base = ref['{T571}DAC']
            (work/'{T571}PHRASE').write_bytes(ref['{T571}PHRASE'])
            print('Comparison build. Reusing base bytes and PHRASE from the supplied beta.')
    print('Assembling 30 song records, the Z80 consumer and the two 68000 sections.')
    data, crc = songs.make()
    for name,b in [('bank.bin',volume.consumer()),('levels.bin',volume.lookup()),('songs.crc',crc)]:
        (work/name).write_bytes(b)
    driver = compose.make(work,a.prefix,base,bool(a.sdk))
    (work/'LMDRIVER').write_bytes(driver)
    print('PASS driver,',len(driver),'bytes and 42 application checks')
    if a.target == 'driver':
        return ['LMDRIVER','LDP3ONE.MAP']
    (work/'LMICON').write_bytes(icon.make_icon())
    (work/'LMISONGS').write_bytes(data)
    resources = {'{T571}'+k:work/v for k,v in [
        ('OBJ','LMPLAYER.OBJ'),('PHRASE','{T571}PHRASE'),('ICON','LMICON'),
        ('SONGS','LMISONGS'),('DAC','LMDRIVER')]}
    assert resources.keys() == HASHES.keys()
    for name,path in resources.items():
        h = digest(path.read_bytes())
        if h != HASHES[name]:
            raise SystemExit('Resource mismatch '+name+' '+h+'. See BUILD.md before packaging.')
        print('PASS',name,h)
    files = [p.name for p in resources.values()]+['LMPLAYER.MAP']
    if a.sdk:
        files.append('LDP3ONE.MAP')
    if a.blank:
        blank = checked(a.blank,BLANK)
        (work/'Disk_Maker.html').write_bytes(image.maker(blank))
        disk = image.install(tools,resources,blank)
        assert (work/'LM06A2.IMG').read_bytes() == disk
        files += ['Disk_Maker.html','LM06A2.IMG']
    return files

def main():
    if not __debug__:
        raise SystemExit('Remove -O and PYTHONOPTIMIZE. Checks must run.')
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('target',choices=['lab','player','driver','all'])
    cli.add_argument('--compiler',type=Path,required=True,help='LisaPascalCrossCompiler root')
    group = cli.add_mutually_exclusive_group()
    group.add_argument('--sdk',type=Path,help='separately supplied support files')
    group.add_argument('--beta',type=Path,help='optional comparison mode using the tested LM06A2.IMG')
    cli.add_argument('--blank',type=Path,help='also build disk and Disk Maker, all only')
    cli.add_argument('--prefix',default='m68k-linux-gnu-',help='GNU binutils command prefix')
    cli.add_argument('--out',type=Path,required=True,help='new directory')
    a = cli.parse_args()
    if a.out.exists():
        cli.error('Choose a new output directory')
    if (a.beta or a.blank) and a.target != 'all':
        cli.error('--beta and --blank require all')
    if a.target in ('driver','lab') and not a.sdk:
        cli.error('Supply --sdk. See BUILD.md.')
    if a.target == 'all' and not (a.beta or a.sdk):
        cli.error('Choose --sdk for the full link or --beta for a comparison build')
    if a.target == 'all' and a.sdk and not (a.sdk/'PABC.TEXT').is_file():
        cli.error('Exact rebuilds need the original PABC.TEXT in --sdk. See BUILD.md.')
    if a.target in ('driver','all'):
        for tool in ['as','objcopy']:
            if not shutil.which(a.prefix+tool):
                cli.error('Missing '+a.prefix+tool)
    with tempfile.TemporaryDirectory(prefix='lisamusic-') as t:
        wd = Path(t)
        files = build(a,wd)
        a.out.mkdir(parents=True)
        for name in files:
            shutil.copyfile(wd/name,a.out/name)
        print('Output',a.out)

if __name__ == '__main__':
    main()
