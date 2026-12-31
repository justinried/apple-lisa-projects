"""Offline tests for the Disk Maker in the developer release. Python 3, Node 18+ and r2 media.py."""
import sys,subprocess,tempfile
from pathlib import Path
if not __debug__ or len(sys.argv)!=2: raise SystemExit('python3 test_maker.py Disk_Maker.html')
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import media
s=Path(sys.argv[1]).read_text().split('<script>')[1].split('</script>')[0]
with tempfile.TemporaryDirectory() as d:
 p=Path(d)
 subprocess.run(['node','--check'],input=s,text=True,check=True,cwd=d)
 script=s.split("$('suffix').onchange=")[0]+r"""
const fs=require('fs'),assert=require('assert').strict;
(async ()=>{
 const sil=sec=>new Uint8Array(7580*sec).fill(128);
 const trials=[['single',15,1],['split',95,2]];
 for(const [name,seconds,num] of trials){
  const raw=sil(seconds);
  for(let j=3;j<raw.length;j+=257)raw[j]=232;
  const q=await readOne({arrayBuffer:async()=>pcmWav(raw).buffer,size:44+raw.length,name:name+'.wav'});
  checkPlaybackLimit(q);
  assert(identical(q.raw,raw));
  const tracks=[q.data], images=partition(tracks);
  testSet(images,tracks); assert.equal(images.length,num);
  const files=images.flatMap(img=>diskFiles(img.bytes));
  assert(identical(num===2?joinParts([...files].reverse()):files[0].data,q.data));
  if(num===2)assert.throws(()=>joinParts(files.slice(0,1)));
  images.forEach((m,i)=>{fs.writeFileSync(name+i+'.img',m.bytes);const bad=m.bytes.slice();bad[80000]^=64;assert.throws(()=>diskFiles(bad))});
  fs.writeFileSync(name+'.bin',raw);
  fs.writeFileSync(name+'.lmt',q.data);
  console.log('PASS',name,'native WAV, images',num,'recover, corruption checks');
 }
 const list=Array.from({length:12},(_,i)=>encode(sil(1),'File '+i).file);
 const mult=partition(list);testSet(mult,list);assert.equal(mult.length,1);
 fs.writeFileSync('multi.img',mult[0].bytes);
 const huge=sil(140);
 const invalid=fromTrack(encode(huge,'Long').file,'test');
 assert.throws(()=>render([invalid]),/too large/);
 const rough=sil(85);
 for(let j=0;j<rough.length;j+=4)rough[j]=228;
 const big=fromTrack(encode(rough,'Packed').file,'test');assert(long(big.data,12)>CAP&&word(big.data,6)<=4095);
 assert.throws(()=>render([big]),/too large/);
 console.log('PASS twelve tracks, page and packed size limits, incomplete set');
})().catch(e=>{console.error(e);process.exitCode=1})
"""
 subprocess.run(['node'],input=script,text=True,cwd=d,check=True)
 for name in ['single','split']:
  files={k:v for img in sorted(p.glob(name+'*.img')) for k,v in media.read(img).items() if not k.startswith('{!')}
  t=files['TRACK01.LMT'] if name=='single' else media.join(files['PART01.LMP'],files['PART02.LMP'])
  assert (p/(name+'.lmt')).read_bytes()==t
  raw=(p/(name+'.bin')).read_bytes()
  assert media.decode(t)[:len(raw)]==raw
 assert {n for n in media.read(p/'multi.img') if not n.startswith('{!')}=={f'TRACK{i:02}.LMT' for i in range(1,13)}
 print('PASS Python readback of both image layouts, checksums, sectors, tracks and samples')
