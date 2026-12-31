"""Exercise Draw, Refresh and ButtonAt in a host QuickDraw command recorder.
Pass an FPC compiler path and any -Fu options. No real windows or hardware.
"""
from pathlib import Path
import subprocess,re,sys,tempfile
if not __debug__:raise SystemExit('Run with assertions')
root=Path(__file__).resolve().parent
d=(root.parent/'player/UMUSIC2.TEXT').read_text()
e=(root.parent/'player/UMUSIC3.TEXT').read_text()
l=(root.parent/'player/ULMSND.TEXT').read_text()
s=d[d.index('  PROCEDURE TLMView.Draw;'):]
# Skip art during a clipped control redraw as on a ToolKit update.
s=s[:s.index('    VAR b: Rect;',s.index('FUNCTION LMVisible('))]+'    BEGIN LMVisible:=FALSE END;\n'+s[s.index('    PROCEDURE Box('):]
s+=e[e.index('  PROCEDURE TLMView.Refresh('):e.index('  PROCEDURE TLMView.MousePress(')]
s=s.replace('TLMView.','').replace('SELF.panel.InvalLRect','damage').replace('SELF.SecondsFor','SecondsFor').replace('SELF.','slf.')
s=re.sub(r'EXIT\(\w+\)','EXIT',s)
assert 'IF (lmState = lmDone) OR (lmState = lmStop) THEN SELF.Refresh(1)' in e
assert 'SELF.Refresh(0);\n        SELF.panel.window.Update(TRUE);\n        LMStart(SELF.track);' in e
const=l[l.index('  lmReady ='):l.index('TYPE\n')]
p=(root/'choices_stub.inc').read_text().replace('{LMSCONST}',const).replace('{PLAYER}',s)
with tempfile.TemporaryDirectory() as tmp:
    q=Path(tmp)
    (q/'choices.pas').write_text(p)
    c=subprocess.run([*(sys.argv[1:] or ['fpc']),'choices.pas'],cwd=q,capture_output=True,text=True)
    if c.returncode:raise SystemExit(c.stdout+c.stderr)
    subprocess.run([str(q/'choices')],cwd=q,check=True)
