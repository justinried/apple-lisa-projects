"""Run HELLO under Free Pascal, without hardware or Lisa software."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
src = (here/'HELLO.TEXT').read_text()
body = src.split('(*$X-*)',1)[1].rsplit('END.',1)[0]
# Make the interface explicit and point a validated address at host memory.
for before, after in (
        ('FUNCTION Driver;', 'FUNCTION Driver(parameters: param_ptr): INTEGER;'),
        ('m := POINTER(addr);', 'm := @packet;')):
    if body.count(before) != 1:
        raise SystemExit('Update the harness for the changed declaration or mapping')
    body = body.replace(before, after)
body = re.sub(r'EXIT\((Answer|Control|Driver)\)', 'EXIT', body)
client = (here/'CLIENT.TEXT').read_text().split('IMPLEMENTATION',1)[1].rsplit('END.',1)[0]
client = client.replace('FUNCTION Ping;', 'FUNCTION Ping(device: pathname; VAR err: INTEGER): BOOLEAN;')
client = client.replace('EXIT(Ping)', 'EXIT')
with tempfile.TemporaryDirectory() as t:
    ulm = (here.parent/'player/ULMSND.TEXT').read_text()
    logic = ulm[ulm.index('PROCEDURE SetPos('):ulm.index('PROCEDURE WipePkt(')]
    logic = re.sub(r'EXIT\((Connect|IsOurs)\)', 'EXIT', logic)
    for name, text in [('demo',(here/'host.inc').read_text().replace('{DRIVER}',body).replace('{CLIENT}',client)),
                       ('register',(here/'connect.inc').read_text().replace('{CONNECT}',logic))]:
        (Path(t)/(name+'.pas')).write_text(text)
        try:
            subprocess.run([*(sys.argv[1:] or ['fpc']), name+'.pas'], cwd=t, check=True)
        except FileNotFoundError:
            raise SystemExit('Install Free Pascal or pass the absolute path to fpc.')
        subprocess.run([str(Path(t)/(name+('.exe' if sys.platform=='win32' else '')))],
                       cwd=t, check=True)
