"""Run the independently supplied Lisa Pascal cross tools in a throwaway directory."""
from pathlib import Path
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
APPLE = 'LDPBDEFS LDPBSUBS LDPBMAIN LDPBASM LDPBLIB'.split()
SUPPORT = 'INTRINSIC.LIB SYSCALL.OBJ TKLIB.OBJ TK2LIB.OBJ SYS1LIB.OBJ SYS2LIB.OBJ IOSPASLIB.OBJ SYSTEM.UNPACK TK/PABC.TEXT'.split()

def encode(data):
    """Translate LF text to Workshop pages without splitting a line."""
    data = data.replace(b'\r\n',b'\n').replace(b'\r',b'\n')
    if b'\0' in data:
        raise ValueError('Expected plain text without NUL')
    buf = bytearray(1024)
    for line in data.split(b'\n')[:-1 if data.endswith(b'\n') else None]:
        if len(line) > 126:
            raise ValueError('Long Workshop source line '+repr(line[:30]))
        if len(buf)%1024 + len(line)+1 > 1024:
            buf.extend(bytes(-len(buf)%1024))
        buf.extend(line+b'\r')
    buf.extend(bytes(-len(buf)%1024))
    return bytes(buf)

def supplied(path):
    src = path.read_bytes()
    # Keep Workshop pages intact. The vendor PABC may contain non-ASCII characters.
    if len(src) >= 2048 and len(src)%1024 == 0 and b'\0' in src[:1024]:
        return src
    return encode(src)

class Tools:
    def __init__(self, compiler, wd, sdk):
        self.tc, self.wd, self.sdk = compiler, wd, sdk
        self.boot = wd/'boot'
        libs = compiler/'libs/workshop3.0'
        table = {p.relative_to(libs).as_posix().upper():p for p in libs.rglob('*')}
        for name in SUPPORT:
            if name not in table:
                raise SystemExit('Missing Workshop 3.0 library '+name+' in '+str(libs))
            dst = self.boot/name
            dst.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(table[name], dst)
        for p in ['pascal/PASERRS.ERR','assembler/N68K.OPCODES']:
            shutil.copy(compiler/p,self.boot)
        if sdk and (sdk/'PABC.TEXT').is_file():
            (self.boot/'TK/PABC.TEXT').write_bytes(supplied(sdk/'PABC.TEXT'))

    def run(self, name, *args):
        cmd = [sys.executable,'-B',str(self.tc/name),*args]
        env = dict(os.environ,LISA_BOOT=str(self.boot),PYTHONDONTWRITEBYTECODE='1')
        p = subprocess.run(cmd, env=env, cwd=self.wd, input=b'', stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=180)
        log = p.stdout.decode('latin1')
        if p.returncode:
            raise SystemExit(log[-2200:])
        return log

    def module(self, unit, assembly=False):
        if assembly:
            log = self.run('assembler/assembler.py',unit,'',unit)
            ok = any(line.split() == ['0', 'Errors'] for line in log.splitlines())
        else:
            log = self.run('pascal/lpc.py','--3.0',unit,'',unit)
            ok = 'no errors found' in log
        obj = self.wd/(unit+'.OBJ')
        if not ok or not obj.is_file() or not obj.stat().st_size:
            raise SystemExit(log[-1800:])

    def link(self, name, order, driver=False):
        args = ['-w','3.0','-o',name,'-m',name+'.MAP']
        if driver:
            args.append('--no-osdata')
        log = self.run('linker/lisalinker.py',*args,*order.split())
        if not (self.wd/(name+'.OBJ')).is_file():
            raise SystemExit(log[-1600:])
        lines = (self.wd/(name+'.MAP')).read_text().splitlines()
        for line in lines:
            if line.startswith('segment ') or 'main program globals' in line:
                print(name,line)
        if driver:
            if not any('main program globals 0 bytes' in l for l in lines):
                raise SystemExit('Unexpected global storage in '+name)
        return (self.wd/(name+'.OBJ')).read_bytes()

    def support(self):
        if not self.sdk:
            raise SystemExit('The native lab and full base link require --sdk. See BUILD.md.')
        for name in APPLE:
            src = self.sdk/(name+'.TEXT')
            obj = self.sdk/(name+'.OBJ')
            if src.is_file():
                (self.wd/src.name).write_bytes(supplied(src))
                self.module(name, name in ('LDPBASM','LDPBLIB'))
            elif obj.is_file():
                shutil.copy(obj,self.wd)
            else:
                raise SystemExit('Supply '+src.name+' or '+obj.name+' in '+str(self.sdk))

    def lab(self):
        for unit in ['HELLO','CLIENT']:
            src = ROOT/'lab'/(unit+'.TEXT')
            (self.wd/src.name).write_bytes(encode(src.read_bytes()))
            self.module(unit)
        return self.link('HELLODRV','LDPBASM LDPBMAIN HELLO LDPBLIB',True)

    def base(self):
        order = 'LDPBASM LDPBMAIN LDPSD LDPSB LDP3S LDP3Q LDP3L LDP3K LDP3G LDPRL LDPBLIB'
        for n in 'LDP3S LDP3Q LDP3L LDP3K LDP3G LDPRL LDPSB LDPSD'.split():
            src = ROOT/'driver/base'/(n+'.TEXT')
            (self.wd/src.name).write_bytes(encode(src.read_bytes()))
            self.module(n,n not in ('LDPSB','LDPSD'))
        return self.link('LDP3ONE',order,True)

    def player(self):
        for p in (ROOT/'player').glob('*.TEXT'):
            (self.wd/p.name).write_bytes(encode(p.read_bytes()))
        self.run('alert/alert.py','PMUSIC.TEXT','{T571}')
        self.module('LMCHECK',True)
        for name in ['ULMSND','UMUSIC','MMUSIC']:
            self.module(name)
        self.link('LMPLAYER','LMCHECK ULMSND UMUSIC MMUSIC TKLIB TK2LIB SYS1LIB IOSPASLIB')
