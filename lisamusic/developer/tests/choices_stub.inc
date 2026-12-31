program choices;
{$mode objfpc}
{$assertions on}
{$rangechecks on}
type Rect=record l,t,r,b:integer end; LRect=Rect; LPoint=record h,v:integer end;
     style=(bold);styles=set of style;
const gray=1;patBic=2;srcOr=3;
      leftpos:array[0..7] of integer=(185,340,144,226,251,276,301,326);
      keys:array[0..7] of integer=(30,31,20,21,22,23,24,25);
      {LMSCONST}
var slf:record checking,compact,setDone:boolean;
        hot,firstRow,track,barFill,barStep,seconds,action,bgTicks,inSet:integer end;
    lmList:array[1..12] of record name:string[31]; bytes,seal,pages:longint;split:boolean end;
    lmSet,lmDisk,lmWait,lmTimed,lmReuse:boolean;
    lmState,lmVolume,lmStep,lmSetup,lmCode,lmErr,lmSaved,lmReadMS,lmWriteMS,lmTestMS,lmProofMS,lmMeter:integer;
    pen,pattern,affected,ncases:integer;
    last:array[1..4] of Rect;
    frames,shades,marks,inverts:array[0..7] of integer;
    source,check:boolean;vol,st,i,xx,yy,want:integer;
function SecondsFor(j:integer):integer;begin result:=24 end;
function LMTotal:integer;begin if lmSet then result:=6 else result:=1 end;
function LMMore:boolean;begin result:=false end;
function LMSlot(j:integer):boolean;begin result:=(j>=1)and(j<=LMTotal) end;
function LMWidth(a,b,c:integer):integer;begin result:=0 end;
procedure GStatus(a:integer);begin end;
procedure SetRect(var rec:Rect;l,t,r,b:integer);
begin rec.l:=l;rec.t:=t;rec.r:=r;rec.b:=b end;
procedure SetLRect(var rec:Rect;l,t,r,b:integer);begin SetRect(rec,l,t,r,b) end;
procedure damage(rec:Rect);begin inc(affected);last[affected]:=rec end;
procedure PenNormal;begin pen:=0;pattern:=0 end;
procedure PenPat(p:integer);begin pattern:=p end;
procedure PenMode(m:integer);begin pen:=m end;
procedure TextFont(n:integer);begin end;
procedure TextMode(n:integer);begin end;
procedure TextFace(s:styles);begin end;
procedure MoveTo(x,y:integer);begin end;
procedure DrawString(s:shortstring);begin assert((pen=0)and(pattern=0)) end;
procedure DrawChar(c:char);begin end;
function StringWidth(s:shortstring):integer;begin result:=length(s)*7 end;
procedure EraseRect(r:Rect);begin end;
procedure EraseOval(r:Rect);begin end;
procedure PaintOval(r:Rect);begin end;
procedure FrameRoundRect(r:Rect;a,b:integer);begin end;
procedure InvertRoundRect(r:Rect;a,b:integer);begin end;
function top(j:integer):integer;begin if j<2 then result:=14 else result:=232 end;
function indexOf(b:Rect):integer;
var j:integer;
begin
 for j:=0 to 7 do
  if (b.l=leftpos[j])and(b.t=top(j))and(b.r=b.l+17)and(b.b=b.t+11)then exit(j);
 result:=-1
end;
procedure FrameRect(b:Rect);var k:integer;
begin k:=indexOf(b);if k>=0 then inc(frames[k]);assert((pen=0)and(pattern=0)) end;
procedure InvertRect(b:Rect);var k:integer;
begin k:=indexOf(b);if k>=0 then inc(inverts[k]) end;
procedure PaintRect(b:Rect);
var k:integer;
begin
 k:=indexOf(b);
 if k>=0 then begin assert((pen=patBic)and(pattern=gray)); inc(shades[k]);exit end;
 for k:=0 to 7 do if (b.t>top(k))and(b.t<top(k)+10)and(b.l>leftpos[k])and(b.l<leftpos[k]+16)then
 begin assert((b.r-b.l=2)and(b.b-b.t=1)and(pen=0)); inc(marks[k]) end
end;
{PLAYER}
function pick(x,y:integer):integer;var pt:LPoint;
begin pt.h:=x;pt.v:=y;result:=ButtonAt(pt) end;
procedure verify;
var j:integer;allowed,selected,absent:boolean;
begin
 fillchar(frames,sizeof(frames),0);fillchar(marks,sizeof(marks),0);
 fillchar(shades,sizeof(shades),0);fillchar(inverts,sizeof(inverts),0);
 Draw;inc(ncases);
 allowed:=not slf.checking and not (lmState in [lmRun,lmFail,lmHold]);
 for j:=0 to 7 do begin
   absent:=slf.compact or lmDisk or ((j>=2)and(lmState in [lmFail,lmHold]));
   selected:=((j=0)and lmSet)or((j=1)and not lmSet)or(j-2=lmVolume);
   assert(frames[j]=ord(not absent));
   assert(shades[j]=ord(not absent and not allowed));
   assert(marks[j]=18*ord(not absent and selected));
   assert(inverts[j]=ord(not absent and allowed and (slf.hot=keys[j])));
   if not absent then assert(pick(leftpos[j]+8,top(j)+5)=keys[j]*ord(allowed))
 end;
 assert((pen=0)and(pattern=0))
end;
begin
 slf.track:=1;slf.action:=1;lmList[1].name:='Track';lmList[1].pages:=2968;
 for source:=false to true do for check:=false to true do
  for st:=lmReady to lmShort do for vol:=0 to 5 do begin
   lmSet:=source;slf.checking:=check;lmState:=st;lmVolume:=vol;
   slf.hot:=0;verify;
   for i:=0 to 7 do begin slf.hot:=keys[i];verify end;
   slf.hot:=0;
   for xx:=180 to 464 do for yy:=8 to 31 do begin
     want:=0;
     if (not check)and not(st in [lmRun,lmHold,lmFail])and(yy>=10)and(yy<29)then begin
        if (xx>=182)and(xx<331)then want:=30;
        if (xx>=336)and(xx<461)then want:=31
     end;
     assert(pick(xx,yy)=want)
   end;
   affected:=0;Refresh(1);
   if st=lmRun then assert(affected=1) else begin
     assert(affected=3);assert(indexOf(last[1])=0);assert(indexOf(last[2])=1)
   end;
   assert((last[affected].t=163)and(last[affected].b=250));
   slf.compact:=true;verify;affected:=0;Refresh(1);
   assert((affected=1)and(last[1].r=224)and(last[1].b=98));
   slf.compact:=false;lmDisk:=true;verify;lmDisk:=false
  end;
 writeln('PASS ',ncases,' host draws for both collections, checking, all eight player states, six volume settings, hot controls, compact and disk views');
 writeln('PASS 1,313,280 source pointer checks and exact gray mask, X stroke and frame commands');
 writeln('PASS return to idle repaints the two marks and lower panel. Active and compact refresh bounds remain unchanged.')
end.
