// The Machine's robot: one body, any pose. robot <pose.txt> <out.rgba> <pictures a unit> <samples a side>
// A unit is a pixel of the 240 by 228 picture; the canvas is 320 by 268 (40 of room left, right and above). The pose is plain numbers (pose.py), so poses can be blended.
#include <cmath>
#include <cstdio>
#include <cstring>
#include <algorithm>
#include <fstream>
#include <sstream>
#include <map>
#include <string>
#include <vector>
using namespace std; using F=float;
struct V{F x=0,y=0,z=0;V operator+(V b)const{return{x+b.x,y+b.y,z+b.z};}V operator-(V b)const{return{x-b.x,y-b.y,z-b.z};}V operator*(F k)const{return{x*k,y*k,z*k};}V operator*(V b)const{return{x*b.x,y*b.y,z*b.z};}};
static F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static F len(V a){return sqrtf(dot(a,a));}static V unit(V a){return a*(1/(len(a)+1e-9f));}static V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static F sat(F x){return min(1.f,max(0.f,x));}static F sq(F x){return x*x;}static F h2(F a,F b){return sqrtf(a*a+b*b);}static F smooth(F a,F b,F x){F t=sat((x-a)/(b-a));return t*t*(3-2*t);}static F mix(F a,F b,F t){return a+(b-a)*t;}static V mix(V a,V b,F t){return a+(b-a)*t;}
static F smin(F a,F b,F k){F t=max(k-fabsf(a-b),0.f)/k;return min(a,b)-t*t*k*.25f;}static F smax(F a,F b,F k){return -smin(-a,-b,k);}
struct M{V a,b,c;V operator*(V p)const{return{dot(a,p),dot(b,p),dot(c,p)};}M t()const{return{{a.x,b.x,c.x},{a.y,b.y,c.y},{a.z,b.z,c.z}};}M operator*(M n)const{M q=n.t();return{{dot(a,q.a),dot(a,q.b),dot(a,q.c)},{dot(b,q.a),dot(b,q.b),dot(b,q.c)},{dot(c,q.a),dot(c,q.b),dot(c,q.c)}};}};
static M RX(F d){F c=cosf(d*.0174533f),s=sinf(d*.0174533f);return{{1,0,0},{0,c,-s},{0,s,c}};}static M RY(F d){F c=cosf(d*.0174533f),s=sinf(d*.0174533f);return{{c,0,s},{0,1,0},{-s,0,c}};}static M RZ(F d){F c=cosf(d*.0174533f),s=sinf(d*.0174533f);return{{c,-s,0},{s,c,0},{0,0,1}};}
static F corner(F a,F b,F r){a+=r;b+=r;return(a>0&&b>0?h2(a,b):max(a,b))-r;}
static F rect(F x,F y,F w,F t,F r){return corner(fabsf(x)-w,fabsf(y)-t,r);}static F cyl(F rad,F along,F r,F half,F round){return corner(rad-r,fabsf(along)-half,round);}
static F oval(V p,V r){F k0=len({p.x/r.x,p.y/r.y,p.z/r.z}),k1=len({p.x/sq(r.x),p.y/sq(r.y),p.z/sq(r.z)});return k0<1e-4f?-min({r.x,r.y,r.z}):k0*(k0-1)/k1;}
static F cone(V p,V a,V b,F r0,F r1){V d=b-a;F t=sat(dot(p-a,d)/(dot(d,d)+1e-6f));return len(p-a-d*t)-mix(r0,r1,t);}
static F block(V p,V h,F r){V q{fabsf(p.x)-h.x+r,fabsf(p.y)-h.y+r,fabsf(p.z)-h.z+r};return len({max(q.x,0.f),max(q.y,0.f),max(q.z,0.f)})+min(max(q.x,max(q.y,q.z)),0.f)-r;}
map<string,vector<F>> N;static F num(const char*k,int i=0,F d=0){auto f=N.find(k);return f==N.end()||(int)f->second.size()<=i?d:f->second[i];}static V vec(string k,V d={}){return{num(k.c_str(),0,d.x),num(k.c_str(),1,d.y),num(k.c_str(),2,d.z)};}
enum{MINT,CREAM,GLASS,BRASS,DARK,HOLE,SEAM,LINE,SOLE,STEEL,YELLOW,ORANGE,NIGHT,KEYS,PAPER,COVER,PINK,NONE};
struct Hit{F d=1e5f;int m=NONE;void add(F f,int i){if(f<d){d=f;m=i;}}};
struct Cell{F x,y,w,h;int red;F on;};vector<Cell> cells;
M toCase,fromCase,camM,camT;V at;F glowAll=1;
struct Foot{V p;M in;}foot[2];struct Leg{V a,b;}leg[2];
struct Arm{V s,e,w,dir;M hand;F kind,thumb,grip;V c;}arm[2];
// --- the case, in its own space: x right, y up, z to where he looks
static F front(F x,F y){return 44-.00042f*x*x-.00032f*y*y;}
static Hit shell(V a){F x=a.x,y=a.y,z=a.z,u=fabsf(x),k=z-front(x,y);Hit o;
 F bk=smooth(25,-60,z),side=smooth(-40,40,x),hw=mix(78.2f+7.6f*smooth(46,-8,z),82.8f+1.2f*smooth(30,-10,z),side);
 F edge=rect(x-.5f,y+.2f+5*bk,hw-.00055f*y*y-2.5f*smooth(-10,-60,z),83.f-.0008f*x*x-9.5f*bk,20+10*bk);o.add(max(corner(edge,k,mix(15,10,side)),corner(edge,-z-54,32))*.88f,MINT);
 if(z>6&&y>-58){F v=y-10,outer=rect(x-1.7f,v,70.3f,53.2f,13),inner=rect(x-3.4f,v-3.4f,58.2f-.0011f*v*v,44.1f-.0008f*sq(x-3.4f),10.5f);
  o.d=max(o.d,-corner(outer+2,-k-15,1));if(outer>-3&&outer<.55f&&k>-3)o.m=LINE;
  F rim=corner(outer+.05f,k-.7f,1.5f);rim=smax(rim,-(inner-2.6f-.60f*k),3.f);o.add(max(rim,-k-16),CREAM);
  F crt=k+5.0f+1.9f*sq(x/60)+1.35f*sq(v/43);o.add(max(crt,outer+3),GLASS);}
 if(y<-40&&z>20){F slot=rect(x+43.4f,fabsf(y+57.65f)-4.7f,16.5f,2.12f,2.1f),hole=h2(x-34.5f,y+55.9f)-5.1f;
  F fl=slot<hole?2.9f:4.2f,c=min(slot,hole);o.d=smax(o.d,-max(c,-k-fl),.7f);if(c<.2f&&k<-fl+.35f)o.m=HOLE;
  F kn=h2(x-58.5f,y+56);if(kn<10.3f&&kn>9)o.m=LINE;o.add(smax(cyl(kn,k-1.5f,9.7f,2.6f,2.3f),-max(h2((x-58.5f)*.6f,y+55.7f)-.7f,3.7f-k),.5f),BRASS);}
 if(x<-56){F r=h2(y+6.1f,z+9.2f),q=-x-82;F c=cyl(r+.24f*max(q,0.f),q-2,22.3f,9.6f,4.5f)*.95f;if(c<o.d){if(o.d-c<.55f)o.m=LINE;else o.m=MINT;o.d=c;}else if(c-o.d<.35f)o.m=LINE;
  F well=max(r-14.4f,9.8f-q);if(o.d<2){o.d=max(o.d,-well);if(well<.25f&&q<11.5f)o.m=LINE;}o.add(cyl(r,q-10.6f,13.5f,3.1f,1.9f),BRASS);
  for(V P:{V{-84.5f,38.2f,-5.8f},V{-78.6f,-64.6f,30.5f}}){F rv=len(a-P);if(rv<5&&r>24){F sd=o.d;if(rv<4.2f)o.m=LINE;o.add(smax(sd-1.3f,rv-3.7f,1.8f),BRASS);}}}
 return o;}
// --- a shoe: p from the middle of its sole, y up, z to the toe
static Hit shoe(V p){Hit o;if(len(p-V{0,20,4})>86){o.d=len(p-V{0,20,4})-52;return o;}
 F up=p.y-12,zz=p.z-5+.20f*up;F d=(powf(powf(fabsf(p.x)/26,2.3f)+powf(fabsf(up)/28,2.3f)+powf(fabsf(zz)/33.5f,2.3f),1/2.3f)-1)*24;d=smax(d,-p.y,8);
 F u=.77f*p.x+.64f*p.z,w=p.y-(8.5f+17.f/(1+expf(-(u+.5f)/4.8f))-.014f*sq(max(u-14,0.f)));
 F g=expf(-sq(w/.5f));o.add(d+.35f*g,p.y<.8f?SOLE:fabsf(w)<.32f?LINE:w>0?MINT:CREAM);
 F r=h2(p.y-21.5f,p.z-2.5f),q=r-7.3f;if(fabsf(p.x)>8){if(q>0&&q<.6f)o.m=LINE;o.add(smax(d-1.6f,q,1.6f),BRASS);}
 return o;}
static F tube(V p,V a,V b,F r,F rd){V d=b-a;F L=len(d);d=d*(1/L);F t=dot(p-a,d);return cyl(len(p-a-d*t),t-L*.5f,r,L*.5f,rd);}
// --- an arm in the case's space: a dark ring in the shoulder, one sleeve that gets a little wider, a dark ring at the wrist, a hand
static Hit limb(V a,const Arm&A,int i){Hit o;V c=(A.s+A.c)*.5f;F far=len(a-c)-len(A.s-A.c)*.5f-46;if(far>32){o.d=far;return o;}
 V q=A.hand*(a-A.c);F side=i?1:-1;V out{side,0,0};
 F sr=h2(a.y-A.s.y,a.z-A.s.z);o.add(cyl(sr,fabsf(a.x)-81,12.6f,4.6f,1.2f),DARK);
 // upper arm and hand are one egg; where the arm is raised the same shape bends from the ring to the wrist
 F rw=mix(19.3f,14.2f,A.grip),re=mix(18.3f,15.5f,A.grip);F d=smin(cone(a,A.s,A.e,10.5f,re),cone(a,A.e,A.c,re,rw),6);F cutW=dot(a-A.w,A.dir);F whole=d;d=smax(d,cutW,.9f);o.add(d,MINT);V r=a-A.w;F al=dot(r,A.dir),rad=len(r-A.dir*al);if(al>-.55f&&o.m==MINT)o.m=whole>-.7f?LINE:DARK;(void)rad;
o.add(cyl(rad,al+1.5f,rw-1.9f,3,1),DARK);
 // the hand, in its own axes: y along the thumb, z to us
 F palm=len(q)-18.9f;
 F hand=palm;
 if(A.thumb>0){F k=mix(9,22,smooth(-14,8,q.x));F f=smin(oval(q-V{0,7.2f,0},{16.2f,12,16}),oval(q-V{-.4f,-7.4f,0},{15,11.8f,15}),k);f=smin(f,oval(q-V{2.6f,-.4f,-1},{13.6f,18.4f,15}),4);
  if(q.z>0)f+=.5f*expf(-sq((q.y-.1f-.004f*sq(q.x+6))/.95f))*smooth(4,-3,q.x)*smooth(-17,-13,q.x);
  F t=min(1.f,A.thumb);V h=q;h.z=(h.z+3.5f)*1.2f;F th=cone(h,{-4.1f,4,0},{-3.6f,9+19.7f*t,0},9.2f,8.8f)*.85f;f=smin(f,th,.8f);hand=mix(palm,f,sat(A.thumb*1.6f));}
 if(A.grip>0){F f=len(q-V{2,-1,4})-14.4f;f=min(f,cone(q,{-10.5f,2,-8},{-10,-2,-9},6.8f,6.6f));hand=mix(hand,f,A.grip);}
 o.add(hand,CREAM);return o;}
// --- what he holds. Each in the hand's axes or, for what floats, in the picture's
struct Prop{int kind;V p;M in;F s,t;};vector<Prop> props;
static thread_local bool lit=false; // asked for light: what floats beside him throws no shadow
static Hit thing(V w){Hit o;for(auto&P:props){V q=P.in*(w-P.p)*(1/P.s);Hit h;
  if(P.kind==4){F z=fabsf(q.z);F bar=rect(q.x,q.y+5,5.2f+.02f*fabsf(q.y),27,4.5f);F head=h2(q.x,q.y-31)-16.5f;V n=RZ(-14)*V{q.x,q.y-31,0};F jaw=rect(n.x,n.y-13,6.2f,13,4);head=smax(head,-jaw,2.5f);F end=smax(h2(q.x,q.y+33)-9.5f,-(h2(q.x,q.y+33.5f)-4.2f),1.5f);F d=smin(smin(bar,head,6),end,4);F g=rect(q.x,q.y+3,2,16,1.9f);F e=corner(d,z-5,2.4f);e=smax(e,-max(g,-(z-4)),1);h.add(e,STEEL);}
  else if(P.kind==5){F r=h2(q.x,q.y-44),z=q.z;h.add(cone(q,{0,-16,0},{0,18,0},4.3f,4.3f),DARK);F d=corner(r-29,fabsf(z)-4.6f,3.8f);h.add(smax(d,-max(r-23,-(z-2.6f)),1.2f),COVER);h.add(corner(r-23.4f,fabsf(z)-3.1f,1),CREAM);
   static const int C[][4]={{49,0,57,9},{42,8,64,17},{7,16,15,25},{35,16,57,25},{0,24,21,33},{28,24,49,33},{7,32,48,36},{7,35,41,39},{13,38,41,44},{18,43,32,51}};if(z>2&&r<23)for(auto&c:C){F X=(q.x/.475f)+31,Y=22-(q.y-44)/.475f;if(X>c[0]&&X<c[2]&&Y>c[1]&&Y<c[3]&&h.m==CREAM)h.m=ORANGE;}}
  if(h.d*P.s<o.d){o.d=h.d*P.s;o.m=h.m;}}return o;}
static Hit scene(V w){Hit o;V a=toCase*(w-at);F box=block(a-V{0,0,0},{100,86,50},10);if(box>32)o.d=box;else o=shell(a);
 if(box<70)for(int i:{0,1}){Hit l=limb(a,arm[i],i);if(l.d<2&&l.m!=DARK)l.d=max(l.d,.15f-o.d);if(l.d<o.d)o=l;}
 for(int i:{0,1}){V f=foot[i].in*(w-foot[i].p);Hit s=shoe(f);if(s.d<o.d)o=s;o.add(tube(w,leg[i].a,leg[i].b,13.2f,2.5f),DARK);}
 if(props.size()){Hit p=thing(w);if(p.d<o.d)o=p;}return o;}
static V normal(V p){F e=.07f;V n{};for(V k:{V{1,-1,-1},V{-1,-1,1},V{-1,1,-1},V{1,1,1}})n=n+k*scene(p+k*e).d;return unit(n);}
static F noise(V p){unsigned a=(int(floorf(p.x))*37112341u)^(int(floorf(p.y))*43712391u)^(int(floorf(p.z))*8311201u);a^=a>>16;a*=0x7feb352d;a^=a>>15;a*=0x846ca68b;a^=a>>16;return a*(1.f/4294967296.f)-.5f;}
static V screen(V a){F x=a.x-3.4f,y=a.y-13.4f;F d=rect(x,y,58.2f-.0011f*y*y,44.1f-.0008f*x*x,10.5f);V c=V{57,60,54}+V{1,1,.95f}*(.10f*y+.05f*x);c=c*(1-.62f*expf(min(0.f,d)*.22f));
 F Y=99,R=99;for(auto&q:cells)if(q.on>0){F ux=fabsf(x-q.x)-q.w*.5f,uy=fabsf(y-q.y)-q.h*.5f,u=max(ux,uy)>0?h2(max(ux,0.f),max(uy,0.f)):max(ux,uy);(q.red?R:Y)=min(q.red?R:Y,u);}
 auto glow=[](F u){u=max(u,0.f);return .8f*expf(-u*u/2.2f)+.2f*expf(-u*u/16);};
 c=c+V{104,58,2}*(glow(Y)*.62f*glowAll)+V{92,24,0}*(glow(R)*.45f*glowAll);c=mix(c,{254,222,74},smooth(.22f,-.12f,Y-.12f));c=mix(c,{248,122,42},smooth(.22f,-.12f,R));
 // the window in the glass, upper right
 {F ex=x-38.5f,ey=y-23.5f,rr=h2(ex,ey)/10.5f,an=atan2f(ey,ex);F w=(rr>1?expf(-sq((rr-1)/.09f)):expf(-sq((1-rr)/.42f)))*smooth(1.0f,.1f,fabsf(an-.80f))*smooth(.1f,.5f,rr);c=c+V{1,.98f,.92f}*(w*120);}c=c+V{1,1,.95f}*(11*smooth(18,46,y+.25f*x)*smooth(0,-5,d));return c;}
static const V KEY=unit({-.10f,.36f,.92f}),FILL=unit({-.05f,.30f,.95f});
static V shade(V p,Hit hit,V eye){int m=hit.m;if(m==YELLOW||m==ORANGE){V n=normal(p);F l=.90f+.12f*sat(n.y*.6f+n.z*.5f);return(m==YELLOW?V{255,192,14}:V{240,132,20})*min(1.f,l+.03f);}
 V n=normal(p);V a=toCase*(p-at);struct L{L(){lit=true;}~L(){lit=false;}}dark;
 F ao=0,wt=0;bool inner=m==CREAM&&fabsf(a.x)<72&&a.z>20&&a.z<front(a.x,a.y)-.2f&&a.y>-44;for(F t:{1.2f,3.f,7.f,14.f,26.f}){F k=1/(1+t*.05f);ao+=k*sat(scene(p+n*t).d/t);wt+=k;}ao/=wt;ao=ao*(.45f+.55f*ao);ao=mix(ao,1,.18f);if(inner)ao=mix(ao,1,.75f);
 F sh=1;{F t=1.5f;for(int i=0;i<26&&t<95;i++){F d=scene(p+n*.8f+KEY*t).d;sh=min(sh,sat(.5f+5.5f*d/t));if(sh<.02f)break;t+=max(1.6f,d*.9f);}sh=sh*sh*(3-2*sh);if(inner)sh=mix(sh,1,.8f);}
 if(m==GLASS){V c=screen(a);return c*(.72f+.28f*ao);}
 F nl=dot(n,KEY),key=sat(nl*.82f+.18f),fill=sat(dot(n,FILL)*.7f+.3f),sky=.5f+.5f*n.y,ndv=sat(dot(n,eye)),rim=powf(1-ndv,3);V h=unit(KEY+eye);F sp=sat(dot(n,h));
 V al{206,222,192};F gloss=4,tight=10;switch(m){case CREAM:al={250,228,201};gloss=4;break;case BRASS:al={226,172,98};break;case DARK:al={86,77,68};gloss=10;tight=12;break;case HOLE:al=a.x>0?V{78,68,62}:V{54,51,43};gloss=0;break;case SEAM:case LINE:al={126,124,94};gloss=0;break;case SOLE:al={222,192,154};gloss=1;break;case COVER:al={176,193,164};gloss=4;break;case STEEL:al={168,152,142};break;}
 F light=.585f*(.42f+.58f*ao)*(.36f+.92f*(sky<.5f?sky:.5f-.22f*(sky-.5f)))*(.62f+.38f*fill)+.20f*fill*(.4f+.6f*ao)+.50f*key*(.44f+.56f*sh)*(.64f+.36f*ao);
 light*=(1-.25f*smooth(.35f,.95f,-n.x))*(1-.10f*smooth(.55f,.95f,n.y))*(1-(a.y<-88?.14f:hit.m==MINT&&fabsf(a.x)<80?.46f:.20f)*smooth(.1f,.85f,-n.y));
 if(inner)light=mix(light,.84f,.6f);
 if(m==SOLE)light=mix(light,.80f,.75f*smooth(0,.4f,n.z));light=smax(light,.50f,.34f);
 if(light>.87f)light=.87f+(light-.87f)/(1+6*(light-.87f)); // a soft end to what is bright
 V c=al*light;c.z*=1-.16f*sat(.85f-light);c.x*=1+.05f*sat(.85f-light);c=c+al*al*(1/255.f)*((1-light)*.10f*ao);                     // light that wanders in the plastic
 if(m==BRASS||m==STEEL){V r=n*(2*dot(n,eye))-eye;F b=smooth(-.5f,.95f,r.y*.55f+r.z*.55f+r.x*.25f);c=al*((.70f+.32f*b)*(1+(a.x<-88?.005f*(a.y+6):0)))*(.55f+.45f*ao)*(.8f+.2f*sh);c=c+V{1,.9f,.7f}*(powf(sp,26)*85*sh);}
 else c=c+V{1,.96f,.86f}*((powf(sp,tight)*gloss*1.6f+rim*9*sky)*sh*ao);
 V q=m==MINT||m==CREAM?a:p;if(m==MINT||m==CREAM||m==SOLE){c=c*(1+.012f*noise(q*1.7f)+.010f*noise(q*.8f));}
 if(m==MINT&&a.z>25&&a.y<-40){F x=a.x,y=a.y;F s=rect(x+43.4f,fabsf(y+57.65f)-4.7f,16.5f,2.12f,2.1f),h=h2(x-34.5f,y+55.9f)-5.1f;bool up=y+57.65f>0;F below=s<h?smooth(-.5f,-2.f,y+57.65f-(up?4.7f:-4.7f)):smooth(1,-4,y+55.9f-(x-34.5f)*-.4f);F e=min(s,h);c=c+V{34,30,32}*(below*expf(-sq((e-.75f)/.55f))*(e>-.1f));}
 return c;}
int main(int n,char**v){if(n<5)return 2;ifstream f(v[1]);string line;while(getline(f,line)){istringstream s(line);string k;if(!(s>>k))continue;vector<F> q;F x;while(s>>x)q.push_back(x);if(k=="cell")cells.push_back({q[0],q[1],q[2],q[3],(int)q[4],q[5]});else if(k=="prop"){if(q[7]>.01f)props.push_back({(int)q[0],{q[1],q[2],q[3]},(RZ(q[6])*RY(q[5])*RX(q[4])).t(),q[7],0});}else N[k]=q;}
 F S=atof(v[3]);int A=atoi(v[4]),W=lroundf(320*S),H=lroundf(268*S);V r=vec("turn",{0,22.6f,12.7f});fromCase=RZ(r.z)*RY(r.y)*RX(r.x);toCase=fromCase.t();at=vec("at",{0,126,0});glowAll=num("glow",0,1);F pitch=num("pitch",0,8.6f);
 for(int i:{0,1}){string c=i?"R":"L";V p=vec("foot"+c),t=vec("toe"+c);foot[i]={p,(RY(t.y)*RX(t.x)*RZ(t.z)).t()};leg[i].b=p+foot[i].in.t()*V{0,29,-9}+V{0,0,-17};V hip=vec("hip"+c,{i?40.f:-36.f,-74,-2});leg[i].a=at+fromCase*hip;
  Arm&q=arm[i];q.s=vec("shoulder"+c,{i?86.f:-86.f,-44,10});q.c=vec("hand"+c);q.dir=unit(vec("dir"+c,{0,-1,0}));q.w=q.c-q.dir*num(("wrist"+c).c_str(),0,13);q.e=vec("elbow"+c);V hr=vec("rot"+c);q.hand=toCase*(RZ(hr.z)*RY(hr.y)*RX(hr.x));q.hand=q.hand.t();q.thumb=num(("thumb"+c).c_str());q.grip=num(("grip"+c).c_str());}
 // what stands "in the hand": props with a place relative to the right hand
 M cam=RX(pitch),inv=cam.t();V eye=inv.t()*V{0,0,1};eye=RX(pitch)*V{0,0,1};V up=RX(pitch)*V{0,1,0};F ox=num("ox",0,160),oy=num("oy",0,265),D=num("far",0,1400);(void)cam;
 // looking a little down on him: eye is above
 eye={0,sinf(pitch*.0174533f),cosf(pitch*.0174533f)};up={0,cosf(pitch*.0174533f),-sinf(pitch*.0174533f)};V mid{0,110,0};
 vector<unsigned char> out(W*H*4);
 #pragma omp parallel for schedule(dynamic,4)
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){V sum{};int hit=0;for(int b=0;b<A;b++)for(int a=0;a<A;a++){F sx=(i+(a+.5f)/A)/S-ox,sy=oy-(j+(b+.5f)/A)/S;V o=V{sx,0,0}+up*sy;V c=mid+eye*D;V dir=unit(o-c);F t=D-190,end=D+190;Hit q;V p;bool got=false;for(int k=0;k<300&&t<end;k++){p=c+dir*t;q=scene(p);if(q.d<.045f){got=true;break;}t+=q.d*(q.d<2?.55f:.85f);}if(!got)got=t<end;if(got){V s=shade(p,q,dir*-1);sum=sum+s;hit++;}}
  if(hit){unsigned char*q=&out[(j*W+i)*4];V c=sum*(1.f/hit);q[0]=lroundf(min(255.f,max(0.f,c.x)));q[1]=lroundf(min(255.f,max(0.f,c.y)));q[2]=lroundf(min(255.f,max(0.f,c.z)));q[3]=lroundf(255.f*hit/(A*A));}}
 FILE*g=fopen(v[2],"wb");fwrite(out.data(),1,out.size(),g);return fclose(g);}
