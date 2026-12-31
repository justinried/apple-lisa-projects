program KitTest;
{$mode tp}{$H-}{$assertions on}
type e_name=string[32]; pathname=string[100]; ptrintx=qword;
     Q_Info=record size:longint;etype,nwriters:integer;DTC,DTM:longint end;
     access=(dread,dwrite); mset=set of access;
     TLMBlock=record buf:array[0..511] of byte; ck:longint end;
const fileentry=3;sequential=1;lmReady=0;
var
 flag:string; files:array[1..3,0..21503] of byte; len,posn:array[1..3] of longint;
 opened:array[1..3] of boolean;
 writes,creates,renames,lmState,lmErr,lmStep,lmSetup:integer;
 siteOK,lmDisk,lmWait,inCall:boolean;
 fileMade,fileEdit:longint;
procedure LMSpare; begin end;
procedure LMCheck(var b:TLMBlock);
var c:cardinal;i,j:integer;
begin
 c:=$ffffffff;
 for i:=0 to 511 do begin
  c:=c xor b.buf[i];
  for j:=1 to 8 do if odd(c) then c:=(c shr 1) xor $edb88320 else c:=c shr 1
 end;
 b.ck:=longint(not c)
end;
function filenum(n:pathname):integer;
begin
 if n='-#BOOT-{T571}DAC' then filenum:=1
 else if n='-#BOOT-{T571}STAGE' then filenum:=2
 else if n='-#BOOT-SYSTEM.CD_LMUS6A' then filenum:=3
 else filenum:=0
end;
procedure OSBOOTVOL(var e:integer;var b:e_name);
begin e:=0;b:='#11';if flag='wrongboot' then b:='#2#1' end;
procedure QUICK_LOOKUP(var e:integer; var name:pathname; var q:Q_Info);
var i:integer;
begin
 e:=0;q.etype:=fileentry;q.size:=1024;q.nwriters:=0;q.DTC:=3;q.DTM:=4;
 i:=filenum(name);
 if i=0 then begin
  if name='-#BOOT-{T571}SONGS' then q.size:=69120
  else if name='-#BOOT-{T571}ICON' then q.size:=814
  else assert((name='-#BOOT-{T571}OBJ')or(name='-#BOOT-{!Catalog}')or(name='-#BOOT-{T571}PHRASE'));
  if ((flag='failedcopy')and(name='-#BOOT-{T571}SONGS'))or((flag='onfloppy')and(name='-#BOOT-{T571}OBJ')) then e:=972
 end else begin
  if (i=3) and (flag='race') and (writes>0) then len[3]:=100;
  if len[i]<0 then e:=972 else q.size:=len[i];
  if (i=1)and(flag='busy') then q.nwriters:=1;
  if (i=3)and(flag='lookup') then e:=889
 end
end;
procedure MAKE_FILE(var e:integer;var name:pathname;unused:integer);
begin
 assert((filenum(name)=2) and (len[2]=-1));inc(creates);
 if flag='full' then begin e:=881;exit end;
 len[2]:=0;e:=0
end;
procedure OPEN(var e:integer;var name:pathname;var n:integer;m:mset);
begin
 n:=filenum(name);assert((n<>0) and not opened[n] and (len[n]>=0));
 assert((m=[dread])or((n=2)and(m=[dread,dwrite])and(len[n]=0)));
 if (flag='noopen') and (n=2) then begin e:=881;exit end;
 opened[n]:=true;posn[n]:=0;e:=0
end;
procedure READ_DATA(var e:integer;n:integer;a:ptrintx;l:longint;var got:longint;m:integer;p:longint);
begin
 assert(opened[n]and(l=512)and(posn[n]+l<=len[n]));
 move(files[n,posn[n]],pointer(a)^,l);inc(posn[n],l);got:=l;e:=0;
 if (flag='damaged')and(n=2)then pbyte(a)^:=pbyte(a)^ xor 1;
 if (flag='shortread')and(n=1)and(creates>0)then dec(got)
end;
procedure WRITE_DATA(var e:integer;n:integer;a:ptrintx;l:longint;var got:longint;m:integer;p:longint);
begin
 assert((n=2)and opened[2]and(l=512)and(len[n]+512<=21504));
 move(pointer(a)^,files[n,len[n]],l);inc(writes);inc(len[n],l);got:=l;e:=0;
 if (flag='shortwrite') and (writes=9) then dec(got)
end;
procedure CLOSE_OBJECT(var e:integer;n:integer);
begin
 assert(opened[n]);opened[n]:=false;e:=0;
 if (flag='badclose') and(n=2)then e:=881
end;
procedure RENAME_ENTRY(var e:integer;var name:pathname;var leaf:e_name);
begin
 assert((filenum(name)=2) and(leaf='SYSTEM.CD_LMUS6A')and(len[3]<0)and(len[2]=21504) and not opened[2]);
 if flag='rename' then begin e:=882;exit end;
 inc(renames);len[3]:=len[2];len[2]:=-1;files[3]:=files[2];e:=0;
 if flag='destfault' then files[3,21300]:=files[3,21300] xor 1
end;
{IMPLEMENTATION}
var f:file;ok,w:integer;
begin
 flag:=paramstr(1);val(paramstr(2),ok,w);assert(w=0);
 assign(f,'LMDRIVER');reset(f,1);assert(filesize(f)=21504);blockread(f,files[1],21504);close(f);
 len[1]:=21504;len[2]:=-1;len[3]:=-1;siteOK:=true;
 if flag='source' then files[1,2010]:=files[1,2010] xor 1;
 if (flag='good')or(flag='bad')then begin len[3]:=21504;files[3]:=files[1] end;
 if flag='bad' then files[3,21001]:=files[3,21001] xor 1;
 if flag='stale' then len[2]:=77;
 if flag='occupied' then len[3]:=101;
 InspectKit;assert((creates+writes+renames)=0);
 if flag='midchange' then len[3]:=99;
 if flag='playing' then lmState:=1;
 if flag<>'cancel' then LMInstall;
 assert(lmSetup=ok);
 assert(not opened[1] and not opened[2] and not opened[3]);
 if flag='copy' then begin
  assert((creates=1)and(writes=42)and(renames=1)and(len[3]=21504)and(len[2]=-1));
  for w:=0 to 21503 do assert(files[3,w]=files[1,w]);
  InspectKit; LMInstall;
  assert((lmSetup=0)and(creates=1)and(writes=42)and(renames=1))
 end else if flag='destfault' then assert(renames=1)
 else begin
  assert(renames=0);
  if (lmSetup<>3) or (flag='source')then assert(creates=0);
  if flag='occupied' then assert(len[3]=101)
 end;
 writeln('PASS ',flag,'   setup=',lmSetup,'  step=',lmStep,'  created=',creates,'  writes=',writes,'  published=',renames)
end.
