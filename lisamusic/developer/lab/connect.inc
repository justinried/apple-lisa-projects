program SetupLab;
{$mode objfpc}
{$H-}
function IntToStr(v:integer):shortstring;
var t:shortstring;
begin str(v,t); IntToStr:=t end;
{ Exercise the real Connect branch. Field names and synthetic replies only.
  No OS calls, no card access, no disk activity. }
const
  idMusic=$4C4D0509;
  seqdev=1; device_t=2;
type
  cd_position = record slot,chan,dev:integer end;
  cd_infobuf = record
    cd_driverid:longint; cd_drvrname:string;
    cd_perm:boolean; cd_devt:integer
  end;
  e_name = string;
  pathname = string;
  slot_array = array[1..3] of integer;
  fs_info = record
    name:string;
    otype,slot_no,iochannel,devicenumb,devt:integer;
    blockstructured,mounted:boolean
  end;
  dctype=array[1..44] of byte;
  TLMPack=array[1..52] of byte;
  TLMBlock=array[1..516] of byte;
var
  lmStep,lmErr,registrations,reads,n:integer;
  scenario,trace:string;
  live:boolean;
procedure OSBOOTVOL(var err:integer;var boot:e_name);
begin
  trace:='BOOT'; boot:='#11'; err:=0;
  if scenario='wrong boot' then boot:='#12'
end;
function GoodFile:boolean;
begin
  trace:=trace+' FILE'; lmStep:=11; GoodFile:=(scenario<>'bad file')
end;
procedure VerifyPos(pos:cd_position);
begin
  if (pos.slot<>1) or (pos.chan<>0) or (pos.dev<>0) then halt(3)
end;
procedure CDINFO(var err:integer;pos:cd_position;var meta:cd_infobuf);
begin
  VerifyPos(pos); inc(reads);
  if (scenario='race') and (reads=2) then live:=true;
  if (scenario='other error') then err:=999
  else if not live then err:=751
  else begin
    err:=0;
    meta.cd_driverid:=idMusic; meta.cd_drvrname:='#1';
    meta.cd_perm:=false; meta.cd_devt:=seqdev;
    if (scenario='foreign') or (scenario='bad recheck') then meta.cd_driverid:=0;
    if scenario='permanent' then meta.cd_perm:=true;
    if scenario='old name' then meta.cd_drvrname:='LMUS6A'
  end;
  trace:=trace+' INFO('+IntToStr(err)+')'
end;
procedure LOOKUP(var err:integer;var path:pathname;var fs:fs_info);
begin
  if path<>'-#1' then halt(4);
  if not live then err:=971 else err:=0;
  if scenario='path taken' then err:=0;
  if scenario='path changed' then path:='-#2';
  fs.name:='#1'; fs.slot_no:=1; fs.devicenumb:=0; fs.iochannel:=0;
  fs.otype:=device_t; fs.devt:=seqdev;
  fs.blockstructured:=false; fs.mounted:=(scenario='mounted');
  trace:=trace+' LOOKUP('+IntToStr(err)+')'
end;
procedure CARDS_EQUIPPED(var err:integer;var ids:slot_array);
begin
  if live then halt(5);
  trace:=trace+' CARDS'; err:=0; ids[1]:=128; ids[2]:=2; ids[3]:=0;
  if scenario='wrong card' then ids[1]:=7;
  if scenario='other layout' then ids[2]:=0;
  if scenario='scan error' then err:=999
end;
procedure CDMAKE(var err:integer;pos:cd_position;meta:cd_infobuf);
begin
  VerifyPos(pos);
  if live or (reads<>2) or (meta.cd_driverid<>idMusic)
    or (meta.cd_drvrname<>'LMUS6A') or meta.cd_perm
    or (meta.cd_devt<>seqdev) then halt(6);
  inc(registrations);
  if scenario='make error' then err:=999
  else begin err:=0; live:=true end;
  trace:=trace+' MAKE('+IntToStr(err)+')'
end;
{CONNECT}
procedure test(name:string; occupied,success:boolean; step,makes:integer);
var resultOK:boolean;
begin
  inc(n); scenario:=name; registrations:=0; reads:=0; live:=occupied;
  resultOK:=Connect;
  if (resultOK<>success) or (lmStep<>step) or (registrations<>makes) then
    begin writeln('FAIL ',name,' step ',lmStep,'  ',trace); halt(1) end;
  writeln(name,' | ',resultOK,' | ',lmStep,' | ',registrations,' | ',trace)
end;
begin
  n:=0;
  writeln('scenario | accepted | last step | CDMAKE calls | observed calls');
  test('empty',false,true,15,1);
  test('reuse',true,true,12,0);
  test('foreign',true,false,12,0);
  test('permanent',true,false,12,0);
  test('old name',true,false,12,0);
  test('mounted',true,false,12,0);
  test('wrong boot',false,false,10,0);
  test('bad file',false,false,11,0);
  test('other error',false,false,12,0);
  test('path taken',false,false,12,0);
  test('path changed',false,false,12,0);
  test('wrong card',false,false,13,0);
  test('other layout',false,false,13,0);
  test('scan error',false,false,13,0);
  test('race',false,false,14,0);
  test('make error',false,false,14,1);
  test('bad recheck',false,false,15,1);
  writeln('PASS ',n,' registration cases')
end.
