program DriverLab;
{$mode objfpc}
{ Host-only branch selectors and fields. Never use as Lisa OS definitions. }
const dinit=101; ddown=102; dcontrol=103; seqdev=104;
type
  dc_rec = packed record
    dversion, dcode: smallint;
    ar10: array[0..9] of longint
  end;
  pathname = string[40];
  dctype = packed record
    dcversion, dccode: smallint;
    dcdata: array[0..9] of longint
  end;
  ptrdevrec = ^testdev;
  testdev = record
    devt: smallint;
    permanent, blockstructured: boolean;
    required_drvr: pointer
  end;
  param_ptr = ^request;
  request = record
    configptr: ptrdevrec;
    fnctn_code: smallint;
    parptr: longint
  end;
var p: request; d: testdev; packet, original: dc_rec;
    n, i, conversions, mode, alteration, replyCode: integer;
procedure CVT_BUFF_ADDR(var err:integer; rw:boolean; addr, size:longint;
                        var seg, off:longint);
begin
  inc(conversions);
  if not rw or (size<>44) or (addr<>p.parptr) then halt(3);
  err:=0; seg:=1; off:=0;
  case mode of 1:err:=999; 2:seg:=0; 3:off:=-1 end
end;
{DRIVER}
{ Copy between host records without pretending to model Lisa memory or byte order. }
procedure DEVICE_CONTROL(var err:integer;var path:pathname;var m:dctype);
begin
  move(m,packet,44);
  err:=Driver(@p);
  move(packet,m,44);
  case alteration of
    1:path:='changed';
    2:err:=777;
    3:m.dcdata[2]:=0;
    4:m.dcdata[8]:=1;
    5:m.dcversion:=0;
    6:m.dcdata[9]:=0
  end
end;
{CLIENT}
procedure resetCase;
begin
  fillchar(d,sizeof(d),0);
  d.devt:=seqdev;
  p.configptr:=@d; p.fnctn_code:=dcontrol; p.parptr:=$00f60004;
  fillchar(packet,sizeof(packet),0);
  packet.dversion:=3; packet.dcode:=$4c42;
  packet.ar10[0]:=$4c414231; packet.ar10[1]:=$50494e47;
  packet.ar10[9]:=$454e4421; mode:=0; conversions:=0
end;
procedure expect(req:param_ptr; code, maps:integer; reply:boolean);
var ret:integer;
begin
  inc(n); original:=packet;
  if reply then original.ar10[2]:=$504f4e47;
  ret:=Driver(req);
  if (ret<>code) or (conversions<>maps) or
     (compareByte(packet,original,sizeof(packet))<>0) then begin
    writeln('FAIL case ',n,' status ',ret,' mappings ',conversions); halt(1)
  end;
  resetCase
end;
begin
  if sizeof(dc_rec)<>44 then halt(2);
  n:=0; resetCase;
  p.fnctn_code:=dinit; expect(@p,0,0,false); writeln('dinit      OK');
  expect(@p,0,1,true); writeln('dcontrol   LAB1 PING -> PONG, only ar10[2] changed');
  p.fnctn_code:=ddown; expect(@p,0,0,false); writeln('ddown      OK');
  expect(nil,656,0,false);
  p.configptr:=nil; expect(@p,656,0,false);
  p.fnctn_code:=-1; expect(@p,656,0,false);
  d.devt:=0; expect(@p,656,0,false);
  d.blockstructured:=true; expect(@p,656,0,false);
  d.permanent:=true; expect(@p,656,0,false);
  d.required_drvr:=@d; expect(@p,656,0,false);
  p.parptr:=$00f5fffe; expect(@p,656,0,false);
  p.parptr:=$00f60001; expect(@p,656,0,false);
  p.parptr:=$00f7ffd6; expect(@p,656,0,false);
  p.parptr:=$00f60000; expect(@p,0,1,true);
  p.parptr:=$00f7ffd4; expect(@p,0,1,true);
  for i:=1 to 3 do begin mode:=i; expect(@p,656,1,false) end;
  packet.dcode:=0; expect(@p,656,1,false);
  packet.dversion:=0; expect(@p,656,1,false);
  for i:=0 to 9 do begin
    packet.ar10[i]:=packet.ar10[i] xor 1; expect(@p,656,1,false)
  end;
  writeln('PASS ',n,' cases. Rejected packets stayed byte-for-byte intact.');
  if sizeof(dctype)<>44 then halt(4);
  for alteration:=0 to 6 do begin
    resetCase;
    if Ping('host-only',replyCode)<>(alteration=0) then halt(5);
    if conversions<>1 then halt(6)
  end;
  writeln('PASS 7 client round trips. One reply accepted, six alterations rejected.')
end.
