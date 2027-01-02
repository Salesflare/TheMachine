// The Machine's robot: one body, any pose. robot <pose.txt> <out> <pictures a unit> <samples a side> <what: 0 picture, 1 parts, 2 numbers>
// A unit is a pixel of the 240 by 228 picture; the canvas is 320 by 268 (40 of room left, right and above). The pose is plain
// numbers (pose.py), so poses can be blended. The body's own sizes are numbers too (P below; body.json has the fitted ones).
#include <cmath>
#include <cstdio>
#include <cstdlib>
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
static F soft(F x,F k){return x<-k?0:x>k?x:sq(x+k)/(4*k);} // 0 below, x above, a bend of 2k between
struct M{V a,b,c;V operator*(V p)const{return{dot(a,p),dot(b,p),dot(c,p)};}M t()const{return{{a.x,b.x,c.x},{a.y,b.y,c.y},{a.z,b.z,c.z}};}M operator*(M n)const{M q=n.t();return{{dot(a,q.a),dot(a,q.b),dot(a,q.c)},{dot(b,q.a),dot(b,q.b),dot(b,q.c)},{dot(c,q.a),dot(c,q.b),dot(c,q.c)}};}};
static M RX(F d){F c=cosf(d*.0174533f),s=sinf(d*.0174533f);return{{1,0,0},{0,c,-s},{0,s,c}};}static M RY(F d){F c=cosf(d*.0174533f),s=sinf(d*.0174533f);return{{c,0,s},{0,1,0},{-s,0,c}};}static M RZ(F d){F c=cosf(d*.0174533f),s=sinf(d*.0174533f);return{{c,-s,0},{s,c,0},{0,0,1}};}
static F corner(F a,F b,F r){a+=r;b+=r;return(a>0&&b>0?h2(a,b):max(a,b))-r;}
static F rect(F x,F y,F w,F t,F r){return corner(fabsf(x)-w,fabsf(y)-t,r);}static F cyl(F rad,F along,F r,F half,F round){return corner(rad-r,fabsf(along)-half,round);}
static F oval(V p,V r){F k0=len({p.x/r.x,p.y/r.y,p.z/r.z}),k1=len({p.x/sq(r.x),p.y/sq(r.y),p.z/sq(r.z)});return k0<1e-4f?-min({r.x,r.y,r.z}):k0*(k0-1)/k1;}
static F cone(V p,V a,V b,F r0,F r1){V d=b-a;F t=sat(dot(p-a,d)/(dot(d,d)+1e-6f));return len(p-a-d*t)-mix(r0,r1,t);}
static F block(V p,V h,F r){V q{fabsf(p.x)-h.x+r,fabsf(p.y)-h.y+r,fabsf(p.z)-h.z+r};return len({max(q.x,0.f),max(q.y,0.f),max(q.z,0.f)})+min(max(q.x,max(q.y,q.z)),0.f)-r;}
static map<string,F*>&body(){static map<string,F*> m;return m;}struct Reg{Reg(const char*n,F*p){body()[n]=p;}};
#define P(n,v) static F n=v;static Reg reg_##n(#n,&n);
// the case: how far it goes left, right, up and down at the front, and how that falls off to the back
P(cl,82.5)P(cr,83.5)P(ct,82.8)P(cb,83.2) P(cl1,.04)P(cr1,.04)P(ct1,.335)P(cb1,.10) P(clz,10)P(ctz,14)P(cbz,10) P(back,54) P(bowx,.0005)P(bowt,.0008)P(bowb,.0008) P(fx,.00042)P(fy,.00032)
P(rtl,20)P(rtr,20)P(rbr,20)P(rbl,20)P(rback,24)P(rbb,24)P(lcut,0)P(cl2,0)P(bsl,2.4)P(cfl,8)P(clk,3)P(cfz,8)P(cfb,10)P(cfy,8)P(ct2,0) P(el,8.5)P(er,9.5)P(et,9)P(eb,9)P(eback,16)
// the cream frame, the glass
P(fox,1.7)P(foy,10)P(fow,70.3)P(foh,53.2)P(forr,13)P(fsl,0)P(sgp,.35)P(scn,0)P(soll,0)P(solb,.0055)P(solw,.68)P(spread,-16)P(klip,2)P(plh,.3)P(kgap,1.2)P(shh,3.6)P(kt,0)P(tw,0)P(two,60)P(twr,110)P(rbrb,18)P(cfs,20)P(ringr,8.6)P(fobx,0)P(foby,0) P(gx,3.4)P(gy,13.4)P(gw,58.2)P(gh,44.1)P(gr,10.5)P(gbx,.0011)P(gby,.0008) P(bev,2.8)P(gap,1.0)P(bevd,5.5)
// what sits in the front
P(sx,-43.4)P(sy,-57.65)P(slen,16.5)P(sgap,4.7)P(sh,2.12) P(hx,34.5)P(hy,-55.9)P(hr,5.1) P(bx,58.5)P(by,-56)P(br,9.8)
// and in his left side
P(ky,-6.1)P(kz,-9.2)P(kr,13.5)P(kring,22.3)P(kout,11.6)P(kd,2.1) P(s1y,38.2)P(s1z,-5.8)P(s1r,3.9)P(s2y,-64.2)P(s2z,34)P(s2r,4.5)
// shoes
P(shx,24.5)P(shz,31.8)P(shu,28.8)P(shl,24)P(shy,13)P(shc,5)P(sht,.2)P(she,2.15)P(sheu,2.05)P(shel,2.7)P(shb,5) P(dy,22.6)P(dz,5.5)P(dr,7.5)P(dw,.4)P(dcx,0)
P(m0,8.2)P(m1,18.6)P(m2,-2.2)P(m3,4.9)P(m4,15.5)P(m5,.055)P(m6,-15)P(m7,.045) P(ly,30)P(lz,-9)P(lr,13.8)
// arms and hands
P(ary,-41.5)P(arz,14.5)P(ar0,10.5)P(ar1,15.5)P(ring,14)P(rh,5.5)P(ringy,1)P(ringz,-3) P(ha,17.9) P(gr1,13)P(gr2,11)P(grh,13.3)
#undef P
map<string,vector<F>> N;static F num(string k,int i=0,F d=0){auto f=N.find(k);return f==N.end()||(int)f->second.size()<=i?d:f->second[i];}static V vec(string k,V d={}){return{num(k,0,d.x),num(k,1,d.y),num(k,2,d.z)};}
enum{MINT,CREAM,GLASS,BRASS,DARK,HOLE,LINE,SOLE,STEEL,ORANGE,COVER,GAP,RED,PAGE,BLUE,KEYS,YELLOW,STEM,PLUG,GLOW,BAND,HEART,SILVER,LOGO,DECK,PAINT,NONE};
struct Hit{int t=0;F so=0;F d=1e5f;int m=NONE;F c=0,b=0;void add(F f,int i){if(f<d){d=f;m=i;}}};
static F beside(F e,F w=1.3f){return e<0?1:expf(-sq(e/w));} // how close to an inset part: its soft dark rim
struct Cell{F x,y,w,h;int red;F on;};vector<Cell> cells;
M toCase,fromCase;V at;F glowAll=1;
struct Foot{V p;M in;F k=1;bool flip=false;}foot[2];struct Leg{V a,b;}leg[2];
struct Arm{V s,e,w,dir;M hand;F thumb,grip,cuff;V c;V nub;F two,band,fro;V s0;F off=0;}arm[2];
// --- the case, in its own space: x right, y up, z to where he looks
static F front(F x,F y){return 44-fx*x*x-fy*y*y;}
static F glass(F x,F y){x-=gx;y-=gy+fsl*.8f*x;return rect(x,y,gw-gbx*y*y,gh-gby*x*x,gr);}
static F frame(F x,F y){x-=fox;y-=foy+fsl*x;return rect(x,y,fow-fobx*y*y,foh-foby*x*x,forr);}
static F shellOnly(V a){F x=a.x,y=a.y,z=a.z,k=z-front(x,y);
 F L=cl-cl1*soft(clz-z,12)*(1-tw*smooth(two,two-twr,y))-cl2*.001f*sq(soft(clz-z,12))-bowx*y*y-cfl*soft(z-cfz,cfs)/(44-cfz)-clk*soft(-y,30)/83,R=cr-cr1*soft(clz-z,12)-bowx*y*y,T=ct-ct1*soft(ctz-z,12)-ct2*.001f*sq(soft(ctz-z,12))-bowt*x*x,B=cb+bsl*x/83-cb1*soft(cbz-z,12)-bowb*x*x-cfb*soft(z-cfy,cfs)/(44-cfy);
 F u=max(x-R,-L-x),v=max(y-T,-B-y),bk=smooth(20,-50,z),r=mix(y>0?(x>0?rtr:rtl):(x>0?rbr:rbl),y>0?rback:x>0?rbrb:rbb,bk),edge=corner(u,v,r);
 F re=mix(mix(eb,et,smooth(-20,20,y)),mix(el,er,smooth(-20,20,x)),smooth(-14,14,u-v));
 return max(corner(edge,k,re),corner(edge,-z-back,eback));}
static V screw[2],screwN[2];
static thread_local bool calm=false;static Hit shell(V a){F x=a.x,y=a.y,z=a.z,k=z-front(x,y);Hit o;o.add(shellOnly(a)*.86f,MINT);
 if(z>6&&y>-60){F outer=frame(x,y),g=glass(x,y);
  o.d=smax(max(o.d,-corner(outer+2,-k-15,1)),-max(outer-.45f,-k-1.3f),.5f);if(outer>-3&&outer<.5f&&k<-.2f)o.m=LINE;if(outer<6)o.c=max(o.c,.18f*beside(outer-.3f,1.3f));
  F rim=corner(outer+.1f,k-.5f,1.3f);rim=smax(rim,-(g-bev*(1+k/bevd))*.8f,2.5f);{F f=max(rim,-k-16);if(f<o.d){o.d=f;o.m=CREAM;o.c=g<8?beside(g-.3f,1.6f):0;o.b=g<14?beside(g,4.5f):0;o.c=max(o.c,.25f*beside(-outer-.2f,.8f));}}
  F crt=k+bevd+1.9f*sq((x-gx)/60)+1.35f*sq((y-gy)/43);o.add(max(crt,outer+3),GLASS);}
 if(y<-36&&z>20){F slot=rect(x-sx,fabsf(y-sy)-sgap,slen,sh,sh-.02f),hole=h2(x-hx,y-hy)-hr;
  F fl=slot<hole?3.6f:5.9f,c=min(slot,hole);o.d=smax(o.d,-max(c,-k-fl),.7f);if(c<.2f&&k<-fl+.35f)o.m=HOLE;
  F kn=calm?99:h2(x-bx,y-by);if(kn<br+2){o.d=smax(o.d,-max(kn-br-gap,-k-2.2f),.5f);if(kn<br+gap+.1f&&k<-.35f)o.m=GAP;}if(kn<br+6){o.c=max(o.c,.75f*beside(kn-br-gap,.9f));}if(kn<br+12)o.b=max(o.b,.10f*beside(kn-br-gap,3));if(!calm){F u=k+.5f*sq(kn/br);o.add(smax(cyl(kn,u-2.1f,br,3.7f,1.0f),(kn-br+2.1f)*.68f+(u-5.8f)*.73f,1.1f),BRASS);}}
 if(x<-52){F q0=-x-cl+.5f-kout,q=q0+kt*(y-ky)+kout,r=h2(y-ky-kt*q0,z-kz);F c=cyl(r,q-kout+12,kring,12,ringr);{F e=c-o.d;if(c<o.d){o.m=MINT;o.d=c;}if(fabsf(e)<.5f)o.m=LINE;if(r<kring+8){o.c=max(o.c,.5f*beside(fabsf(e)-.3f,1.5f));o.b=max(o.b,.7f*beside(fabsf(e),4));}}
  F well=max(r-kr-kgap-.2f,kout-2.6f-q);if(o.d<2&&!calm){o.d=smax(o.d,-well,klip);if(well<.25f&&q<kout-.4f)o.m=GAP;if(q>kout-4.5f){o.c=max(o.c,beside(r-kr-kgap,1.6f));o.b=max(o.b,.15f*beside(r-kr-kgap,4));}}if(!calm)o.add(cyl(r,q-kout-kd+3.1f+1.2f*sq(r/kr)-.5f,kr,3.4f,2.1f),BRASS);
  for(int i:{0,1}){V e=a-screw[i];if(dot(e,e)<120&&r>kring){F rs=i?s2r:s1r,hh=dot(e,screwN[i]);V sv=unit(V{0,1,0}-screwN[i]*screwN[i].y),su=cross(screwN[i],sv);V g{hh,dot(e,sv),dot(e,su)};F k=rs/br,rr=h2(g.y,g.z),h=g.x/k,kn=rr/k,sd=o.d;if(calm)continue;o.d=smax(o.d,-max(rr-rs-sgp,-g.x-1.f),.25f);if(rr<rs+sgp+.1f&&sd<-.2f)o.m=GAP;o.c=max(o.c,.8f*beside(rr-rs-sgp,.7f));F ob=smax(cyl(kn,h+3.7f-shh,br,3.7f,1.0f),(kn-br+2.1f)*.68f+(h-shh)*.73f,1.1f)*k;o.add(ob,BRASS);}}}
 return o;}
// --- a shoe: p from the middle of its sole, y up, z to the toe
static V discP,discN,discU,discV;static bool discOn=false; // the disc lies on the shoe's own slope
static Hit shoe(V p){Hit o;if(len(p-V{0,20,4})>86){o.d=len(p-V{0,20,4})-52;return o;}
 F up=p.y-shy,zz=(p.z-shc+sht*up)/shz,f=powf(powf(fabsf(p.x)/shx,she)+powf(fabsf(zz),she),1/she),m=up>0?sheu:shel;
 F d=(powf(powf(f,m)+powf(fabsf(up)/(up>0?shu:shl),m),1/m)-1)*23;d=smax(d,soll>0?solb*(sq(p.x)+sq(p.z-shc))-p.y:-p.y,shb);
 F qx=p.x/shx,qz=(p.z-shc)/shz,ph=atan2f(.77f*qx+.64f*qz,.77f*qz-.64f*qx),u=29*(fabsf(ph)<1.5708f?sinf(ph):(ph>0?1:-1)*(1+.5f*sq(fabsf(ph)-1.5708f))),w0=0;auto lim=[](F x){return x/sqrtf(sqrtf(1+sq(sq(x/11))));};auto seam=[&](F u){return m0+m1/(1+expf(-(u-m2)/m3))-lim(m5*sq(max(u-m4,0.f)))+lim(m7*sq(max(m6-u,0.f)));};w0=seam(u);if(fabsf(ph)>2.2f)w0=mix(w0,.5f*(w0+seam(-u)),smooth(2.2f,3.1416f,fabsf(ph)));F w=p.y-w0;
 F g=expf(-sq(w/.5f));o.add(d+.35f*g,(soll>0?f<.88f&&up<0&&p.y<6:p.y<1.2f)?SOLE:fabsf(w)<.30f?LINE:w>0?MINT:CREAM);o.so=smooth(solw+.06f,solw-.07f,f);
 if(discOn&&!calm&&p.x<0){V e=p-discP;F h=dot(e,discN)-dcx,r=h2(dot(e,discU),dot(e,discV)),q=r-dr;if(h>-12){if(q<5){F pad=cyl(r,h+dcx+3+plh,dr+gap+1.1f,3,.9f);if(o.m==MINT)o.d=smin(o.d,pad,1.6f);}if(q<2){o.d=smax(o.d,-max(q-gap,-h-2.5f),.5f);if(q<gap+.1f&&d<-.3f)o.m=GAP;}
  if(q<6)o.c=max(o.c,beside(q-gap));if(q<14)o.b=max(o.b,.15f*beside(q-gap,4.f));o.add(cyl(r,h+.25f*sq(r/dr)-.1f,dr,2.5f,1.3f),BRASS);}}
 return o;}
static F tube(V p,V a,V b,F r,F rd){V d=b-a;F L=len(d);d=d*(1/L);F t=dot(p-a,d);return cyl(len(p-a-d*t),t-L*.5f,r,L*.5f,rd);}
// one bent sleeve from a by b to c, its thickness r0, r1, r2 on the way
static F sleeve(V p,V a,V b,V c,F r0,F r1,F r2){F best=1e9,bt=0;V u=b*2-(a+c)*.5f;auto f=[&](F t){V q=a*((1-t)*(1-2*t))+u*(0)+b*(4*t*(1-t))+c*(t*(2*t-1));F r=r0*(1-t)*(1-2*t)+r1*4*t*(1-t)+r2*t*(2*t-1);return len(p-q)-r;};
 for(int i=0;i<=8;i++){F v=f(i/8.f);if(v<best){best=v;bt=i/8.f;}}F s=.0625f;for(int i=0;i<5;i++){for(F t:{bt-s,bt+s})if(t>=0&&t<=1){F v=f(t);if(v<best){best=v;bt=t;}}s*=.5f;}return best;}
static Hit limb(V a,const Arm&A,int i){Hit o;V c=(A.s+A.c)*.5f;F far=len(a-c)-max(len(A.s-A.c)*.5f+46,len(A.e-c)+34);if(far>32){o.d=far;return o;}
 V q=A.hand*(a-A.c);
 if(A.fro<.99f)o.add(cyl(h2(a.y-A.s0.y-ringy,a.z-A.s0.z-ringz),fabsf(a.x)-83.5f,ring*(1-.6f*A.fro),rh*(1-.6f*A.fro),1.8f),DARK);
 F r1=mix(ar1,gr1,A.grip),r2=mix(ha-.15f,gr2,A.grip);F d=sleeve(a,A.s,A.e,A.grip>.5f?A.w:A.c,ar0,r1,r2)*.9f;if(A.two>0){V h=A.band>0?A.w:A.c;F up=cone(a,A.s,A.e,14.f,14.6f),fo=cone(a,A.e,h,16.9f,A.band>0?17.5f:r2);if(A.fro>0){F f=A.fro;up=cone(a,A.s+(A.e-A.s)*(A.two>1.01f?0:.28f*f+A.off),A.e,mix(14.f,14.6f,f),mix(14.6f,15.8f,f));fo=cone(a,A.e,h,mix(16.9f,15.8f,f),mix(17.5f,16.8f,f));}d=mix(d,smin(up,fo,1.6f),min(A.two,1.f));if(A.fro>.01f&&A.two<1.01f)o.add(len(a-A.s)-14.6f,BAND);}F whole=d;V r=a-A.w;F al=dot(r,A.dir),rad=len(r-A.dir*al);bool egg=A.grip<.01f&&A.thumb<.01f&&A.cuff<.5f&&A.band<.01f;F nub=1e5f;if(len(A.nub)>1)nub=cone(q,A.nub*.45f,A.nub,11.f,8.4f);if(A.grip<.5f)d=smax(d,al,.5f);if(A.band>0){F e=min(A.band,1.f),t=5.9f*e,R=A.grip>.5f?15.2f:mix(18.2f,18.f,min(A.two,1.f));d=smax(whole,al,.8f);o.add(d,MINT);o.add(cyl(rad,al-t*.5f,R-.5f,t*.5f+.8f,.9f),BAND);F b=max(len(q)-ha,t-.3f-al);if(nub<1e4f)b=smin(b,nub,3.2f);if(A.grip<=.01f&&A.thumb<=.01f){o.add(b,CREAM);return o;}}
 if(egg){F bl=len(q)-ha;o.add(smin(d,bl,1.5f),al>0?CREAM:al>-.5f&&bl<.3f?LINE:MINT);if(al<0)o.c=max(o.c,.75f*beside(bl,1.1f)*beside(-al-.5f,1.3f));if(nub<1e4f){F k=smin(bl,nub,3.f);if(k<o.d-.02f){o.d=k;o.m=CREAM;}}return o;}o.add(d,MINT);
 if(al>-.5f&&o.m==MINT&&A.grip<.5f)o.m=whole>-.7f?LINE:A.cuff>.5f?DARK:MINT;if(A.cuff>.5f)o.add(cyl(rad,al+1.5f,r2-1.9f,3,1),DARK);
 F palm=len(q)-ha;if(nub<1e4f)palm=smin(palm,nub,3.f);F hand=palm;
 if(A.thumb>0){F k=mix(9,22,smooth(-14,8,q.x));F f=smin(oval(q-V{0,7.2f,0},{16.2f,12,16}),oval(q-V{-.4f,-7.4f,0},{15,11.8f,15}),k);f=smin(f,oval(q-V{2.6f,-.4f,-1},{13.6f,18.4f,15}),4);
  if(q.z>0)f+=.5f*expf(-sq((q.y-.1f-.004f*sq(q.x+6))/.95f))*smooth(4,-3,q.x)*smooth(-17,-13,q.x);
  F t=min(1.f,A.thumb);V h=q;h.z=(h.z+3.5f)*1.2f;F th=cone(h,{-4.1f,4,0},{-3.6f,9+19.7f*t,0},9.2f,8.8f)*.85f;f=smin(f,th,.8f);hand=mix(palm,f,sat(A.thumb*1.6f));}
 if(A.grip>0){F f=len(q-V{2,-1,4})-grh;f=min(f,len(A.nub)>1?cone(q,{-6,1,-9},A.nub,6.6f,6.2f):cone(q,{-9,2,-9},{-8.6f,-.5f,-10},6.2f,6.f));hand=mix(hand,f,A.grip);}
 if(A.grip>0&&o.m==MINT){o.c=max(o.c,A.grip*beside(hand,2.5f));o.b=max(o.b,A.grip*beside(hand,9));}if(hand<o.d&&A.grip>.5f&&len(q-V{2,-1,4})-grh>.3f){o.d=hand;o.m=CREAM;o.c=.12f;o.b=.5f;return o;}if(hand<o.d)o.c=o.b=0;o.add(hand,CREAM);return o;}
struct Prop{int kind;V p;M in;F s;};vector<Prop> props;
// a loose thing is made of simple parts in any color (day.py): 0 egg, 1 block, 2 cone, 3 cylinder, 4 ring, 5 cup, 6 umbrella, 7 headband, 8 triangle
struct Bit{int kind;bool own;V p;M in;F a,b,c,r;V col;F far;};vector<Bit> bits;
static F part(const Bit&B,V q){switch(B.kind){case 0:return oval(q,{B.a,B.b,B.c})*.9f;case 1:return block(q,{B.a,B.b,B.c},B.r);case 2:return cone(q,{0,0,0},{0,B.a,0},B.b,B.c)*.9f;case 3:return cyl(h2(q.x,q.z),q.y,B.a,B.b,B.r);
  case 4:return h2(h2(q.x,q.y)-B.a,q.z)-B.b;case 5:{F r=h2(q.x,q.z);return smax(cyl(r,q.y,B.a,B.b,B.r),-max(r-B.a+B.c,-B.b+2*B.c-q.y),.8f);}
  case 6:{F r=h2(q.x,q.z),an=atan2f(q.z,q.x),k=1-.045f*fabsf(cosf(an*4))*smooth(.3f,1,r/B.a);V v{q.x,q.y*B.a/B.b,q.z};F d=(fabsf(len(v)-B.a*k)-1.6f)*B.b/B.a*.9f;return smax(d,-q.y+3*fabsf(sinf(an*4)),.8f);}
  case 7:{F d=h2(rect(q.x,q.y,B.a,B.b,B.r),q.z)-B.c;return q.y<0?h2(h2(fabsf(q.x)-B.a,q.z),q.y)-B.c:d;}
  default:{F x=fabsf(q.x),L=h2(B.b,2*B.a),d=max((x*2*B.a+(q.y-B.a)*B.b)/L,-q.y-B.a);return corner(d,fabsf(q.z)-B.c,.5f);}}}
static thread_local bool lit=false;
static Hit thing(V w){Hit o;for(auto&P:props){bool own=P.kind==3;V q=P.in*((own?toCase*(w-at):w)-P.p)*(1/P.s);Hit h;
  if(P.kind==1){for(int i:{-1,1}){F X=i*q.x,W=i<0?57.f:43.7f;V v{X-W*.5f,q.y+(i<0?.064f:-.292f)*X,q.z+.42f*X};h.add(block(v,{W*.5f,22.8f,1.6f},1.1f)*.85f,RED);h.add(block(v-V{-.6f,.45f,-2.6f},{W*.5f-1.6f,22.8f,1.3f},.8f)*.85f,PAGE);}}
  else if(P.kind==2){q.x/=.92f;h.add(block(q,{46,17,3},2),BLUE);if(h.d<8){for(int r=0;r<3;r++)for(int i=0;i<7;i++){if(r==2&&i>1&&i<5)continue;h.add(block(q-V{-36.f+12*i,10.f-10*r,3.6f},{4.8f,3.9f,1.7f},1),KEYS);}h.add(block(q-V{0,-10,3.6f},{16.7f,3.9f,1.7f},1),KEYS);}}
  else if(P.kind==3){h.add(block(q,{13,10.5f,9},4.5f),PLUG);for(int i:{-1,1})h.add(block(q-V{i*6.f,16,0},{1.9f,7.5f,3},1),PAGE);{static const V C[]={{1.5f,-9,0},{2.9f,-15,0},{4.2f,-21,0},{2.3f,-32,0},{-6.4f,-42,0},{-19,-39,0}};for(int i=0;i<5;i++)h.add(cone(q,C[i],C[i+1],3.3f,3.3f),STEM);}}
  else if(P.kind==8){auto side=[&](F s){V a{11.3f*s,8.6f,0},b{.6f*s,-15.5f,0},d=b-a,w=V{q.x,q.y,0}-a;F L2=dot(d,d),L=sqrtf(L2),c=(13.6f-4.f)/L,t=dot(w,d)/L2,r=len(w-d*t);t=sat(t-r/L*c/sqrtf(1-c*c));return len(w-d*t)-mix(13.6f,4.f,t);};
   F f2=smin(smin(side(-1),side(1),1.5f),len(V{q.x,q.y+1,0})-14.f,1.5f+6*smooth(14,2,q.y)),dome=smin(oval(q-V{-8.5f,1.5f,0},{24,28,15}),oval(q-V{8.5f,1.5f,0},{24,28,15}),9);h.add(smax(f2,dome,9)*.8f,HEART);}  // the big heart
  else if(P.kind==9){F v=(q.y-.167f*q.x)/(66-.167f*17),u=q.x-17*v;V l{u-40.5f,(v-.5f)*60,q.z+.35f*(v*60)+.1f*u};l.x+=.9f*l.z;l.y-=.25f*l.z;F lid=corner(rect(l.x,l.y,40.5f,30,7),fabsf(l.z)-3.4f,2.2f)*.62f;h.add(lid,SILVER);
   if(h.d<4&&l.z>2.6f){static const char*FACE[]={"..#....#..","..##..##..",".########.",".########.",".#.####.#.","##########","##########",".########.",".######..."};int c=(int)floorf((l.x-.9f*l.z+8*(v-.5f)+12.5f)/2.5f),w=(int)floorf((11.2f-l.y)/2.5f);if(c>=0&&c<10&&w>=0&&w<9&&FACE[w][c]=='#')h.m=LOGO;}
      F t=-(q.z+4);V c{q.x+36.5f*(t/46),q.y-.167f*(q.x+36.5f*(t/46))-8.5f*(t/46),t};F base=block({c.x-40.5f,c.y+4,c.z-23},{40.5f,3.6f,23},2.2f)*.75f;if(base<h.d){h.d=base;h.m=c.y>-.9f&&c.x>5&&c.x<76&&c.z>6&&c.z<40&&fmodf(c.x+100,8)>1.3f&&fmodf(c.z+100,7)>1.3f?DECK:SILVER;}}
  else if(P.kind==7){F R=h2(q.x,q.z),g=smin(len(q-V{0,18.5f,0})-17.4f,cone(q,{0,6,0},{0,1,0},10,8.6f),3);h.add(g,GLOW);h.add(cyl(R,q.y+4,8.7f+.6f*sinf(q.y*1.7f),5.6f,1.6f),BRASS);h.add(cyl(R,q.y+10,4.2f,2,1.2f),BRASS);}
  else if(P.kind==6){h.add(block(q-V{0,9,0},{6.2f,15,5},1.6f),YELLOW);h.add(block(q-V{0,-14.5f,0},{6.2f,5.6f,5},1.6f),YELLOW);}

  else if(P.kind==4){F z=fabsf(q.z);F bar=rect(q.x,q.y+1,5.9f+.02f*fabsf(q.y),24,4.5f);F head=h2(q.x,q.y-29)-16.5f;V n=RZ(13)*V{q.x,q.y-29,0};F jaw=rect(n.x,n.y-13,5.6f,13,4);head=smax(head,-jaw,2.5f);F end=smax(h2(q.x,q.y+25)-8.8f,-(h2(q.x,q.y+25.5f)-3.6f),1.5f);F d=smin(smin(bar,head,6),end,4);F e=corner(d,z-5,2.4f);h.add(e,STEEL);}
  else if(P.kind==5){F r=h2(q.x,q.y-44),z=q.z;h.add(cone(q,{0,-9.5f,0},{0,18,0},4.3f,4.3f),DARK);F d=corner(r-29,fabsf(z)-4.6f,3.8f);h.add(smax(d,-max(r-22.2f,-(z-2.6f)),1.2f),COVER);h.add(corner(r-22.6f,fabsf(z)-3.1f,1),CREAM);
   static const int C[][4]={{49,0,57,9},{42,8,64,17},{7,16,15,25},{35,16,57,25},{0,24,21,33},{28,24,49,33},{7,32,48,36},{7,35,41,39},{13,38,41,44},{18,43,32,51}};if(z>2&&r<23)for(auto&c:C){F X=(q.x/.475f)+32.7f,Y=23.6f-(q.y-44)/.475f;if(X>c[0]&&X<c[2]&&Y>c[1]&&Y<c[3]&&h.m==CREAM)h.m=ORANGE;}}
  if(h.d*P.s<o.d){o.d=h.d*P.s;o.m=h.m;}}
 if(bits.size()){V a=toCase*(w-at);for(size_t i=0;i<bits.size();i++){auto&B=bits[i];V q=(B.own?a:w)-B.p;F l=len(q)-B.far;if(l>=o.d)continue;if(l>6){o.d=l;o.m=PAINT;o.t=i;continue;}F d=part(B,B.in*q);if(d<o.d){o.d=d;o.m=PAINT;o.t=i;}}}return o;}
static thread_local bool bare=false;
static Hit scene(V w){Hit o;V a=toCase*(w-at);F box=block(a,{102,88,58},10);if(box>32)o.d=box<70?box:box-52;else o=shell(a);
 if(box<125)for(int i:{0,1}){Hit l=limb(a,arm[i],i);if(l.d<14&&l.d>o.d){o.c=max(o.c,beside(l.d,1.8f));o.b=max(o.b,.6f*beside(l.d,6));}if(l.d<2&&l.m!=DARK)l.d=max(l.d,.15f-o.d);if(l.d<o.d){if(o.d<14&&l.m!=CREAM){l.c=max(l.c,beside(o.d,1.5f));l.b=max(l.b,beside(o.d,9));}o=l;}}
 for(int i:{0,1}){F sk=foot[i].k;V f=foot[i].in*(w-foot[i].p)*(1/sk);if(foot[i].flip)f.x=-f.x;Hit s=shoe(f);s.d*=sk;if(s.d<o.d)o=s;F l=tube(w,leg[i].a,leg[i].b,lr,3.2f);F sh=box<32?shellOnly(a):99;if(box<32)l=smax(l,-sh-1,1);if(l<30&&o.m!=DARK){F on=box<32&&sh<3?smooth(-74,-86,a.y):1;o.c=max(o.c,on*beside(l,1.8f));o.b=max(o.b,on*(sh<3?1.5f:.35f)*beside(l,9));}if(l<o.d){o.d=l;o.m=DARK;F e=min(max(sh,0.f),max(s.d,0.f));o.c=beside(e,1.5f);o.b=beside(e,5);}}
 if((props.size()||bits.size())&&!bare){Hit p=thing(w);if(p.d<o.d)o=p;}return o;}
static V normal(V p){F e=.07f;V n{};for(V k:{V{1,-1,-1},V{-1,-1,1},V{-1,1,-1},V{1,1,1}})n=n+k*scene(p+k*e).d;return unit(n);}
#include "light.h"
int main(int n,char**v){if(n<6)return 2;ifstream f(v[1]);string line;while(getline(f,line)){istringstream s(line);string k;if(!(s>>k))continue;vector<F> q;F x;while(s>>x)q.push_back(x);if(k=="cell")cells.push_back({q[0],q[1],q[2],q[3],(int)q[4],q[5]});else if(k=="prop"){if(q[7]>.01f)props.push_back({(int)q[0],{q[1],q[2],q[3]},(RZ(q[6])*RY(q[5])*RX(q[4])).t(),q[7]});}else if(k=="bit")bits.push_back({(int)q[0],q[1]>0,{q[2],q[3],q[4]},{{q[5],q[6],q[7]},{q[8],q[9],q[10]},{q[11],q[12],q[13]}},q[14],q[15],q[16],q[17],{q[18],q[19],q[20]},q[21]});else if(body().count(k))*body()[k]=q[0];else N[k]=q;}
 F S=atof(v[3]);int A=atoi(v[4]),what=atoi(v[5]),W=lroundf(320*S),H=lroundf(268*S);V r=vec("turn");fromCase=RZ(r.z)*RY(r.y)*RX(r.x);toCase=fromCase.t();at=vec("at");glowAll=num("glow",0,1);F pitch=num("pitch",0,4),zoom=num("zoom",0,1);
 for(int i:{0,1}){string c=i?"R":"L";V p=vec("foot"+c),t=vec("toe"+c);foot[i]={p,(RY(t.y)*RX(t.x)*RZ(t.z)).t(),num("size"+c,0,1),num("flip"+c)>.5f};V up=unit(foot[i].in.t()*V{0,1,0}+V{0,.8f,0});leg[i].b=p+foot[i].in.t()*V{0,ly,lz}*foot[i].k;leg[i].a=leg[i].b+up*num("leg",0,34);
  Arm&q=arm[i];q.s={i?80.f:-80.f,ary,arz};q.c=vec("hand"+c);q.dir=unit(vec("dir"+c,{0,-1,0}));q.w=q.c-q.dir*num("wrist"+c);q.e=vec("elbow"+c);V hr=vec("rot"+c);q.hand=(RZ(hr.z)*RY(hr.y)*RX(hr.x)).t()*fromCase;q.thumb=num("thumb"+c);q.grip=num("grip"+c);q.cuff=num("cuff"+c);q.nub=vec("nub"+c);q.two=num("two"+c);q.band=num("band"+c);q.s0=q.s;q.fro=sat(num("fro"+c));q.off=num("off"+c);if(q.fro>0)q.s=q.s+(vec("sho"+c)-q.s)*q.fro;}
 F ox=num("ox",0,160),oy=num("oy",0,265),D=num("far",0,1400);V eye{0,sinf(pitch*.0174533f),cosf(pitch*.0174533f)},up{0,cosf(pitch*.0174533f),-sinf(pitch*.0174533f)},mid{0,110,0};F my=oy-dot(mid,up);
 {V e{-60,dy,dz};for(int i=0;i<200;i++)e.x+=max(.005f,.5f*shoe(e).d);V n{};for(V k:{V{1,-1,-1},V{-1,-1,1},V{-1,1,-1},V{1,1,1}})n=n+k*shoe(e+k*3.f).d;discP=e;discN=unit(unit(n)+V{0,0,dw});discU=unit(cross({0,1,0},discN));discV=cross(discN,discU);discOn=true;}
 for(int i:{0,1}){F y=i?s2y:s1y,z=i?s2z:s1z,x=-110;while(x<-40&&shellOnly({x,y,z})>.01f)x+=max(.01f,.7f*shellOnly({x,y,z}));screw[i]={x,y,z};V e{x,y,z},n{};for(V k:{V{1,-1,-1},V{-1,-1,1},V{-1,1,-1},V{1,1,1}})n=n+k*shellOnly(e+k*1.5f);screwN[i]=unit(n);}{V m=unit(screwN[0]+screwN[1]);for(V&q:screwN)q=unit(q*(1-scn)+m*scn);}
 const F near=what==1?.12f:.045f,pace=what==1?1.12f:1;lampFrom();const bool cut=N.count("clip");const int C=what==2?24:what==1?5:4;vector<F> out(size_t(W)*H*C);
 #pragma omp parallel for schedule(dynamic,4)
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){if(cut&&(i<num("clip",0)*S||i>num("clip",2)*S||j<num("clip",1)*S||j>num("clip",3)*S))continue;F sum[24]={0};int hit=0;for(int b=0;b<A;b++)for(int a=0;a<A;a++){F sx=((i+(a+.5f)/A)/S-ox)/zoom,sy=oy-(my+((j+(b+.5f)/A)/S-my)/zoom);V o=V{sx,0,0}+up*sy;V c=mid+eye*D;V dir=unit(o-c);F t=D-190,end=D+190;Hit q;V p;bool got=false;for(int k=0;k<1200&&t<end;k++){p=c+dir*t;q=scene(p);if(q.d<near){got=true;break;}t+=q.d*(q.d<2?.55f:.85f)*pace;}if(!got)got=t<end;if(!got)continue;hit++;
   if(what==1){int m=q.m;if(m==MINT||m==COVER){sum[0]+=1;V e=toCase*(p-at);if(m==MINT&&shellOnly(e)<.6f)sum[4]+=smooth(.5f,.86f,(toCase*normal(p)).z);}else if(m==CREAM||m==SOLE||m==ORANGE)sum[1]+=1;else if(m==BRASS)sum[2]+=1;sum[3]+=1;}
   else if(what==2){F g[24];numbers(p,q,dir*-1,g);for(int e=0;e<24;e++)sum[e]=g[e];}
   else{V s=shade(p,q,dir*-1);sum[0]+=s.x;sum[1]+=s.y;sum[2]+=s.z;sum[3]+=255;}}
  F*q=&out[(size_t(j)*W+i)*C];if(what==2){if(!hit)sum[0]=-1;for(int e=0;e<24;e++)q[e]=sum[e];}else{F al=sum[3]/(A*A);for(int e=0;e<3;e++)q[e]=what==1?sum[e]/(A*A):hit?sum[e]/hit:0;q[3]=al;if(what==1)q[4]=sum[4]/(A*A);}}
 FILE*g=fopen(v[2],"wb");fwrite(out.data(),4,out.size(),g);return fclose(g);}
