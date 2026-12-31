"""Host test only. Pass the rebuilt LMDRIVER path, your Free Pascal compiler path and any -Fu options.
Extracts unmodified setup control flow, replacing OS calls and CRC primitive.
No calls into the system, Desktop Manager, or real hardware under test."""
from pathlib import Path
import tempfile,re,sys,subprocess,shutil
if not __debug__ or len(sys.argv)<2:raise SystemExit('python3 tests/test_setup.py build/LMDRIVER [fpc ...]')
here=Path(__file__).resolve().parent
s=(here.parent/'player'/'ULMSND.TEXT').read_text()
s=s[s.index('FUNCTION CheckDriver('):s.index('PROCEDURE SetPos(')]
s=re.sub(r'EXIT\(\w+\)','EXIT',s.replace('ORD(@','ptrintx(@'))
program=(here/'setup_stub.inc').read_text().replace('{IMPLEMENTATION}',s)
with tempfile.TemporaryDirectory(prefix='KitTest-') as d:
    p=Path(d)
    (p/'setup.pas').write_text(program)
    shutil.copyfile(Path(sys.argv[1]).resolve(),p/'LMDRIVER')
    c=subprocess.run([*(sys.argv[2:] or ['fpc']),'setup.pas'],cwd=p,capture_output=True,text=True)
    if c.returncode:raise SystemExit(c.stdout+c.stderr)
    for expected,cases in enumerate(['copy good','cancel playing','failedcopy onfloppy',
        'source damaged race shortwrite shortread noopen badclose rename full destfault',
        'bad stale occupied midchange lookup','wrongboot']):
        for case in cases.split():
            subprocess.run([str(p/'setup'),case,str(expected)],cwd=p,check=True)
    subprocess.run([str(p/'setup'),'busy','2'],cwd=p,check=True)
