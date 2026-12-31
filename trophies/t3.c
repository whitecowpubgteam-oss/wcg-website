#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
#define v(a,b,c) ((V){a,b,c})
static inline V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V sb(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V ml(V a,float s){return v(a.x*s,a.y*s,a.z*s);}static inline V mm(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V nm(V a){return ml(a,1/sqrtf(dt(a,a)));}
static __thread unsigned rs;static inline float rn(){rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;return (rs>>8)*(1.f/16777216.f);}
#define GX 420
#define GY 1000
#define GS (1.f/300)
static float P[GX*GY],H[GX*GY];int T,ST;
typedef struct{float a,b;}Q;
static Q pts[4000];static int np;
static void cr(const float*c,int n,int closed){np=0;for(int i=0;i<n-1;i++){Q p[4];for(int k=0;k<4;k++){int j=i-1+k;if(j<0)j=0;if(j>n-1)j=n-1;p[k].a=c[2*j];p[k].b=c[2*j+1];}
 for(int s=0;s<14;s++){float t=s/14.f,t2=t*t,t3=t2*t;Q q;
 #define C(f) .5f*(2*p[1].f+(p[2].f-p[0].f)*t+(2*p[0].f-5*p[1].f+4*p[2].f-p[3].f)*t2+(3*p[1].f-p[0].f-3*p[2].f+p[3].f)*t3)
 q.a=C(a);q.b=C(b);if(q.a<0)q.a=0;pts[np++]=q;}}pts[np].a=c[2*n-2];pts[np++].b=c[2*n-1];}
static void grid(float*G,int sg){for(int j=0;j<GY;j++)for(int i=0;i<GX;i++){float x=i*GS,y=j*GS,m=1e9;int in=0;int N=sg?np:np-1;for(int k=0;k<N;k++){Q a=pts[k],b=pts[(k+1)%np];
 int axis=sg&&a.a<1e-4&&b.a<1e-4;float ex=b.a-a.a,ey=b.b-a.b,wx=x-a.a,wy=y-a.b,l=ex*ex+ey*ey;float t=l>0?(wx*ex+wy*ey)/l:0;t=t<0?0:t>1?1:t;float dx=wx-t*ex,dy=wy-t*ey,d=dx*dx+dy*dy;if(!axis&&d<m)m=d;
 if(sg&&((a.b>y)!=(b.b>y))&&(x<(b.a-a.a)*(y-a.b)/(b.b-a.b)+a.a))in=!in;}m=sqrtf(m);G[j*GX+i]=in?-m:m;}}
static inline float gs(const float*G,float x,float y){x*=300;y*=300;float ox=0;if(x<0)x=0;if(y<0){ox=-y/300;y=0;}if(x>GX-1.01f){ox+=(x-GX+1.01f)/300;x=GX-1.01f;}if(y>GY-1.01f){ox+=(y-GY+1.01f)/300;y=GY-1.01f;}int i=x,j=y;x-=i;y-=j;const float*g=G+j*GX+i;return (g[0]*(1-x)+g[1]*x)*(1-y)+(g[GX]*(1-x)+g[GX+1]*x)*y+ox;}
static V F[32];static float FW[32];
static void ico(){float g=1.6180339887f;int n=0;for(int s=0;s<4;s++){float a=s&1?1:-1,b=s&2?g:-g;F[n++]=v(0,a,b);F[n++]=v(a,b,0);F[n++]=v(b,0,a);}for(int i=0;i<12;i++){F[i]=nm(F[i]);FW[i]=1/2.327f;}
 int m=12;for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)for(int k=j+1;k<12;k++)if(dt(F[i],F[j])>.4f&&dt(F[j],F[k])>.4f&&dt(F[i],F[k])>.4f){F[m]=nm(ad(F[i],ad(F[j],F[k])));FW[m++]=1/2.267f;}
 float c=cosf(.35f),s=sinf(.35f),c2=cosf(.5f),s2=sinf(.5f);for(int i=0;i<m;i++){V p=F[i];p=v(p.x*c-p.y*s,p.x*s+p.y*c,p.z);F[i]=v(p.x*c2-p.z*s2,p.y,p.x*s2+p.z*c2);}}
static inline float ball(V p,float r,int*pent){float l=sqrtf(dt(p,p));if(l-r>.06f)return l-r-.02f;V n=ml(p,1/l);float a=-9,b=-9;int ia=0;for(int i=0;i<32;i++){float d=dt(n,F[i])*FW[i];if(d>a){b=a;a=d;ia=i;}else if(d>b)b=d;}if(pent)*pent=ia<12;float e=(a-b)*2.3f;float g=e/.05f;if(g>1)g=1;g=1-g;return l-r+.035f*g*g*r*2;}
static inline float box(V p,V b,float r){float x=fabsf(p.x)-b.x+r,y=fabsf(p.y)-b.y+r,z=fabsf(p.z)-b.z+r;float o=sqrtf(fmaxf(x,0)*fmaxf(x,0)+fmaxf(y,0)*fmaxf(y,0)+fmaxf(z,0)*fmaxf(z,0));return o+fminf(fmaxf(x,fmaxf(y,z)),0)-r;}
static inline float star(float x,float y,float r,float rf){const float k1x=.809016994f,k1y=-.587785252f;x=fabsf(x);float d=2*fmaxf(k1x*x+k1y*y,0);x-=d*k1x;y-=d*k1y;d=2*fmaxf(-k1x*x+k1y*y,0);x-=-d*k1x;y-=d*k1y;x=fabsf(x);y-=r;float bx=rf*.587785252f,by=rf*.809016994f-1;float h=(x*bx+y*by)/(bx*bx+by*by);h=h<0?0:h>r?r:h;float dx=x-bx*h,dy=y-by*h;return sqrtf(dx*dx+dy*dy)*(y*bx-x*by>0?1:-1);}
/* ids:1 metal A 2 metal B 3 plinth 4 plate */
static float FN,FA,FT,FY0,FY1,HR;static float bY=9,bR;static float sY=9;
static int RT=0;static inline float sph(V p,float x,float y,float z,float r){float a=fabsf(p.x)-x,b=p.y-y,c=p.z-z;return sqrtf(a*a+b*b+c*c)-r;}
static float map(V p,int*id){float r=sqrtf(p.x*p.x+p.z*p.z);float d=gs(P,r,p.y);int I=1;
 if(p.y>FY0&&p.y<FY1&&d<.15f){float th=atan2f(p.z,p.x);float m=fminf((p.y-FY0)/.12f,(FY1-p.y)/.12f);m=m>1?1:m;m=m*m*(3-2*m);float c=cosf(FN*th+FT*p.y);d+=FA*m*(.5f+.5f*c)*(.5f+.5f*c);}

 if(RT==1){if(d<.12f){float th=atan2f(p.x,p.z);float se=.7853982f;float a=th-se*roundf(th/se),u=a*r;
   #define RG(U,Y,A,B,W,HT) {float ex=(U)/(A),ey=(p.y-(Y))/(B);float e=fabsf(sqrtf(ex*ex+ey*ey)-1)*(A)/(W);if(e<1){e=1-e;e=e*e*(3-2*e);d-=HT*e;}}
   RG(u,2.02f,.135f,.36f,.022f,.016f) RG(u,1.93f,.062f,.17f,.02f,.014f) float a2=th-se*(floorf(th/se)+.5f);RG(a2*r,2.36f,.066f,.12f,.02f,.014f)
   if(p.y>2.98f){d+=.018f*sinf(th*7+p.y*40);}else if(p.y>2.80f)d+=.010f*sinf(th*24);d*=.8f;}
  for(int i=0;i<3;i++){float len=1.22f+.13f*((i*2)%3);float yc=2.42f-len*.5f;float q=(2.42f-p.y);float cx=.50f+.075f*i+.045f*sinf(q*3.2f+i*1.7f)+(p.x>0?.02f:-.01f);float cz=.17f+.05f*i+.05f*sinf(q*4.1f+i*2.1f);float tw=.35f*sinf(q*2.5f+i+(p.x>0));V k=v(fabsf(p.x)-cx,p.y-yc,p.z-cz);k=v(k.x*cosf(tw)-k.z*sinf(tw),k.y,k.x*sinf(tw)+k.z*cosf(tw));float w=box(k,v(.036f,len*.5f,.005f),.003f)*.75f;if(w<d)d=w,I=5+i;}
 }
 if(RT==2){if(d<.12f){float q=(p.y+.34f*p.x*1.f);if(p.y>1.30f&&p.y<2.46f){float k=(q-1.38f)/.36f;k-=floorf(k);float e=k<.93f?k/.93f:(1-k)/.07f;float mm3=fminf(1,fminf((p.y-1.30f)/.08f,(2.46f-p.y)/.05f));d-=.034f*e*mm3;}
    if(p.y<.95f){float th=atan2f(p.z,p.x);d+=.016f*fabsf(sinf(th*5+floorf(p.y*9)*1.57f));}
    if(p.y>1.10f&&p.y<1.27f){float th=atan2f(p.z,p.x)*8;float a=fabsf(sinf(th*.5f+p.y*24)),b=fabsf(sinf(th*.5f-p.y*24));float w=fminf(a,b);if(w<.18f)d-=.010f*(1-w/.18f);}d*=.62f;}
  float w=sph(p,.315f,1.62f,0,.042f);if(w<d)d=w,I=2;w=sph(p,.44f,2.04f,0,.042f);if(w<d)d=w,I=2;
  if(p.y>2.55f){float th=atan2f(p.z,p.x)+.2f;float se=6.2831853f/9;float a=fabsf(th/se-roundf(th/se))*2;float R=.19f+.42f*(p.y-2.74f);float top=3.17f-.30f*a;float c=fmaxf(fabsf(r-R)*.92f-.012f,fmaxf((p.y-top)*.72f,2.72f-p.y));if(c<d)d=c,I=2;
   float ta=th-se*roundf(th/se);float Rt=.375f;V k=v(r*cosf(ta)-Rt,p.y-3.18f,r*sinf(ta));w=sqrtf(dt(k,k))-.030f;if(w<d)d=w,I=2;}
 }
 if(HR>0){float q=gs(H,fabsf(p.x),p.y);float w=sqrtf(q*q+p.z*p.z)-HR;if(w<d)d=w,I=2;}
 if(bY<8){float w=ball(sb(p,v(0,bY,0)),bR,0);if(w<d)d=w,I=2;}
 if(sY<8){float w=star(p.x,p.y-sY,.30f,.46f),z=fabsf(p.z)-.05f+fmaxf(0,-(-w))*0;float in=-w;float e=fmaxf(w,z-fminf(fmaxf(in,0),.09f)*.55f)*.8f;if(e<d)d=e,I=2;}
 if(RT){float w;if(RT==1){w=box(sb(p,v(0,.06f,0)),v(.60f,.075f,.52f),.06f);w=fminf(w,box(sb(p,v(0,.17f,0)),v(.535f,.07f,.455f),.055f));w=fminf(w,box(sb(p,v(0,.27f,0)),v(.475f,.06f,.395f),.05f));w=fminf(w,box(sb(p,v(0,.61f,0)),v(.40f,.32f,.33f),.03f));}
  else{w=box(sb(p,v(0,.07f,0)),v(.56f,.07f,.44f),.02f);w=fminf(w,box(sb(p,v(0,.36f,0)),v(.48f,.25f,.36f),.02f));}
  if(w<d)d=w,I=3;w=RT==1?box(sb(p,v(0,.615f,.335f)),v(.315f,.29f,.010f),.004f):box(sb(p,v(0,.36f,.365f)),v(.43f,.225f,.010f),.004f);if(w<d)d=w,I=4;if(id)*id=I;return d;}
 float w=box(sb(p,v(0,.10f,0)),v(.74f,.10f,.60f),.02f);float w2=box(sb(p,v(0,.40f,0)),v(.62f,.215f,.50f),.02f);w=fminf(w,w2);if(w<d)d=w,I=3;
 w=box(sb(p,v(0,.40f,.505f)),v(.47f,.145f,.014f),.008f);if(w<d)d=w,I=4;
 if(id)*id=I;return d;}
static V nrm(V p){float e=.0012f;V n={0,0,0};static const float k[4][3]={{1,-1,-1},{-1,-1,1},{-1,1,-1},{1,1,1}};for(int i=0;i<4;i++){V q=v(k[i][0],k[i][1],k[i][2]);n=ad(n,ml(q,map(ad(p,ml(q,e)),0)));}return nm(n);}
static float tro(V o,V d,float tm,int*id){V lo=v(-1.12f,0,-.62f),hi=v(1.12f,3.34f,.62f);float a=0,b=tm;float*O=&o.x,*D=&d.x,*L=&lo.x,*U=&hi.x;for(int i=0;i<3;i++){float q=1/D[i],x=(L[i]-O[i])*q,y=(U[i]-O[i])*q;if(x>y){float z=x;x=y;y=z;}if(x>a)a=x;if(y<b)b=y;}if(a>b)return -1;
 float t=a;for(int i=0;i<160&&t<b;i++){float h=map(ad(o,ml(d,t)),id);if(h<.0006f)return t;t+=h*.72f+.0002f;}return -1;}
#define BW 1.36f
#define BH 3.72f
#define ZB -1.15f
#define ZF 1.25f
typedef struct{V c,u,w,n,e;}L;static L li[6]={
 {{0,BH-.01f,.25f},{.95f,0,0},{0,0,.55f},{0,-1,0},{9.5f,8.6f,7.4f}},
 {{-3.4f,2.6f,5.2f},{.7f,0,.5f},{0,2.6f,0},{.55f,0,-.83f},{4.6f,4.8f,5.3f}},
 {{3.4f,2.6f,5.2f},{.7f,0,-.5f},{0,2.6f,0},{-.55f,0,-.83f},{4.6f,4.8f,5.3f}},
 {{-1.32f,1.86f,-1.12f},{.03f,0,.0f},{0,1.8f,0},{0,0,1},{2.0f,.05f,.11f}},
 {{1.32f,1.86f,-1.12f},{.03f,0,.0f},{0,1.8f,0},{0,0,1},{2.0f,.05f,.11f}},
 {{0,.02f,-1.12f},{1.3f,0,0},{0,.02f,0},{0,0,1},{1.8f,.05f,.10f}}};
static unsigned char pl[512*160],qc[512*512*3];
static float wall(V o,V d,V*n,int*m){float b=1e9;*m=0;float t;V p;
 #define TRY(T,c,N,M) t=T;if(t>1e-4f&&t<b){p=ad(o,ml(d,t));if(c){b=t;*n=N;*m=M;}}
 TRY((0-o.y)/d.y,fabsf(p.x)<BW&&p.z>ZB&&p.z<ZF,v(0,1,0),10)
 TRY((BH-o.y)/d.y,fabsf(p.x)<BW&&p.z>ZB&&p.z<ZF,v(0,-1,0),11)
 TRY((-BW-o.x)/d.x,p.y>0&&p.y<BH&&p.z>ZB&&p.z<ZF,v(1,0,0),12)
 TRY((BW-o.x)/d.x,p.y>0&&p.y<BH&&p.z>ZB&&p.z<ZF,v(-1,0,0),12)
 TRY((ZB-o.z)/d.z,fabsf(p.x)<BW&&p.y>0&&p.y<BH,v(0,0,1),13)
 return b;}
static int lhit(V o,V d,float tm,V*e){int h=-1;for(int i=0;i<6;i++){L*l=&li[i];float q=dt(d,l->n);if(q>-1e-4f)continue;float t=dt(sb(l->c,o),l->n)/q;if(t<1e-3f||t>tm)continue;V p=sb(ad(o,ml(d,t)),l->c);float a=dt(p,l->u)/dt(l->u,l->u),b=dt(p,l->w)/dt(l->w,l->w);if(fabsf(a)<1&&fabsf(b)<1){tm=t;h=i;*e=l->e;}}return h;}
static V hemi(V n){float a=6.2831853f*rn(),z=2*rn()-1,r=sqrtf(1-z*z);V q=ad(n,v(r*cosf(a)*.999f,r*sinf(a)*.999f,z*.999f));return nm(q);}
static V MA,MB;static float RA,RB;
static V trace(V o,V d){V L0={0,0,0},T0={1,1,1};int spec=1;for(int b=0;b<7;b++){V n;int m,id=0;float t;if(ST==2){t=1e9;m=0;}else t=wall(o,d,&n,&m);float q=tro(o,d,t<1e8f?t:40,&id);if(q>0){t=q;m=id;}
 V e;if(lhit(o,d,t,&e)>=0){if(spec){V c=mm(T0,e);if(b>1){float k=fmaxf(c.x,fmaxf(c.y,c.z));if(k>6)c=ml(c,6/k);}L0=ad(L0,c);}break;}
 if(m==0){if(spec){float u=d.y*.5f+.5f;float az=fabsf(d.x)/(fabsf(d.z)+.001f);float st=.55f+.45f*cosf(az*5.5f);float g=expf(-d.y*d.y*7)*st;L0=ad(L0,mm(T0,ad(ml(v(.42f,.46f,.56f),u*u),ml(v(.95f,.92f,.88f),g*.75f))));}break;}
 V p=ad(o,ml(d,t));if(m<10)n=nrm(p);if(dt(n,d)>0)n=ml(n,-1);V al={.03f,.03f,.03f};float f0=0,ro=0;int met=0;
 if(m==1){met=1;al=MA;ro=RA;if(RT==2&&p.y>2.55f&&p.y<2.73f){al=v(.05f,.42f,.50f);ro=.12f;}}else if(m==2){met=1;al=MB;ro=RB;}
 else if(m==3){al=v(.022f,.022f,.028f);float s=sinf(p.x*7+3*sinf(p.y*5+p.z*3)+2*sinf(p.x*3-p.y*9));if(fabsf(s)<.03f)al=v(.10f,.10f,.11f);f0=.05f;ro=.04f;}
 else if(m>=5&&m<=7){al=m==5?v(.62f,.02f,.025f):m==6?v(.015f,.035f,.42f):v(.72f,.72f,.74f);f0=.05f;ro=.3f;}
 else if(m==4&&RT){float hx=RT==1?.315f:.43f,hy=RT==1?.29f:.225f,cy=RT==1?.615f:.36f;al=v(.6f,.42f,.12f);if(n.z>.8f){int i=(p.x/hx*.5f+.5f)*512,j=(.5f-(p.y-cy)/hy*.5f)*512;if(i>=0&&i<512&&j>=0&&j<512){unsigned char*q=qc+(j*512+i)*3;al=v(powf(q[0]/255.f,2.2f),powf(q[1]/255.f,2.2f),powf(q[2]/255.f,2.2f));al=ml(al,1.25f);}}f0=.05f;ro=.12f;}
 else if(m==4){met=1;al=v(.95f,.72f,.36f);ro=.20f;if(n.z>.8f){int i=(p.x/.47f*.5f+.5f)*512,j=(.5f-(p.y-.40f)/.145f*.5f)*160;if(i>=0&&i<512&&j>=0&&j<160){float k=pl[j*512+i]/255.f;al=ml(al,1-.96f*k);}}}
 else if(m==10){al=v(.02f,.02f,.026f);f0=.07f;ro=.05f;}
 else if(m==13&&ST==1){float g=.5f+.5f*sinf(p.x*9+2.2f*sinf(p.y*.9f+p.x*2)+.6f*sinf(p.y*13+p.x*31));float g2=.8f+.2f*sinf(p.x*140+6*sinf(p.y*1.3f));al=ml(v(.20f,.085f,.035f),(.45f+.75f*g)*g2);f0=.04f;ro=.25f;}
 else if(m==13){float g=.75f+.25f*sinf(p.x*23.1f);al=ml(v(.10f,.115f,.17f),g);f0=.03f;ro=.35f;}
 else if(ST==1){float g=.6f+.4f*sinf(p.z*30+3*sinf(p.y*1.5f));al=ml(v(.13f,.055f,.024f),g);f0=.04f;ro=.2f;}
 else {al=v(.028f,.03f,.042f);f0=.03f;ro=.2f;}
 V os=ad(p,ml(n,.003f));float c=fabsf(dt(n,d)),fr=powf(1-c,5);
 int sp=met;if(!met){float F0=f0+(1-f0)*fr*.6f;float pr=.15f+.7f*F0;if(rn()<pr){sp=1;T0=ml(T0,F0/pr);al=v(1,1,1);}else T0=ml(T0,(1-F0)/(1-pr));}
 if(sp){V h=n;if(ro>0){h=nm(ad(n,ml(hemi(n),ro*sqrtf(rn())*.9f)));}V r=sb(d,ml(h,2*dt(d,h)));if(dt(r,n)<=0)r=sb(d,ml(n,2*dt(d,n)));if(met)al=ad(ml(al,1-fr),v(fr,fr,fr));T0=mm(T0,al);d=nm(r);o=os;spec=1;}
 else{T0=mm(T0,al);for(int i=0;i<6;i++){L*l=&li[i];if(i>2&&rn()<.0f)continue;V x=ad(l->c,ad(ml(l->u,2*rn()-1),ml(l->w,2*rn()-1)));V w=sb(x,os);float D2=dt(w,w),D=sqrtf(D2);w=ml(w,1/D);float a=dt(w,n),bb=-dt(w,l->n);if(a<=0||bb<=0)continue;V nn;int mm2;if(ST<2&&wall(os,w,&nn,&mm2)<D-.045f)continue;int ii;if(tro(os,w,D,&ii)>0)continue;float A=4*sqrtf(dt(l->u,l->u)*dt(l->w,l->w));float G=a*bb/(D2+.02f)*A/3.14159f;if(G>1.2f)G=1.2f;L0=ad(L0,mm(T0,ml(l->e,G)));}
  d=hemi(n);o=os;spec=0;}
 if(b>2){float k=fmaxf(T0.x,fmaxf(T0.y,T0.z));if(k<.7f){if(rn()>k+.05f)break;T0=ml(T0,1/(k+.05f));}}}
 return L0;}
int main(int c,char**a){T=atoi(a[1]);ST=c>6?atoi(a[6]):0;if(ST==1){V g=v(3.6f,1.9f,.62f);li[3].e=li[4].e=li[5].e=g;li[0].e=v(11,8.6f,5.8f);}if(ST==2){li[5].e=v(0,0,0);for(int i=3;i<5;i++){float g=i==3?-1:1;li[i]=(L){{g*3.2f,1.9f,-1.6f},{.35f,0,.35f*g},{0,2.2f,0},{-.75f*g,0,.66f},{5,.2f,.4f}};}}int W=atoi(a[2]),HH=W*1.4f,S=atoi(a[3]);ico();FILE*f=fopen(a[4],"rb");if(f){fread(pl,1,sizeof pl,f);fclose(f);}
 V gold=v(1.0f,.70f,.27f),silv=v(.92f,.93f,.96f);MA=MB=gold;RA=.05f;RB=.05f;
 if(T<2){FILE*g=fopen(T?"q1":"q0","rb");fread(qc,1,sizeof qc,g);fclose(g);RT=T+1;FY0=9;}
 if(T==0){float k[]={0,.90,.30,.90,.30,.90,.30,.96,.27,1.00,.20,1.14,.155,1.32,.15,1.40,.15,1.40,.175,1.42,.175,1.46,.14,1.48,.14,1.48,.13,1.60,.14,1.70,.14,1.70,.19,1.73,.20,1.78,.17,1.84,.13,1.86,.13,1.86,.24,1.93,.37,2.10,.44,2.32,.455,2.48,.44,2.56,.44,2.56,.47,2.58,.44,2.61,.44,2.61,.49,2.70,.52,2.72,.52,2.75,.47,2.78,.47,2.78,.36,2.83,.24,2.90,.13,2.95,.13,2.95,.05,2.98,.085,3.04,.075,3.12,0,3.17};cr(k,sizeof k/8,1);grid(P,1);
  float h[]={.60,2.60,.56,2.52,.62,2.46,.71,2.52,.72,2.66,.65,2.78,.645,2.86,.645,2.86,.70,2.76,.80,2.62,.77,2.42,.66,2.22,.56,2.02,.50,1.90,.44,1.90,.45,1.98,.50,1.97};cr(h,17,0);grid(H,0);HR=.034;}
 if(T==1){float k[]={0,.60,.33,.60,.33,.60,.335,.68,.30,.80,.21,.94,.165,1.06,.15,1.18,.15,1.30,.19,1.55,.26,1.85,.35,2.15,.46,2.46,.46,2.46,.50,2.48,.50,2.53,.45,2.55,.45,2.55,.14,2.56,.14,2.56,.165,2.60,.145,2.63,.165,2.66,.145,2.69,.165,2.72,.165,2.76,0,2.76};cr(k,sizeof k/8,1);grid(P,1);
  float h[]={.30,1.32,.345,1.50,.40,1.78,.52,2.08,.62,2.28,.70,2.46,.70,2.46,.62,2.28,.60,2.40,.62,2.56,.62,2.56,.59,2.38,.52,2.08,.40,1.78};cr(h,14,0);grid(H,0);HR=.026;}
 if(T==2){float k[]={0,.60,.48,.60,.48,.60,.48,.67,.44,.72,.36,.80,.26,1.05,.18,1.40,.17,1.68,.23,1.92,.36,2.10,.40,2.16,.40,2.16,.36,2.2,0,2.2};cr(k,sizeof k/8,1);grid(P,1);HR=0;FN=5;FA=.10;FT=4.2;FY0=.74;FY1=2.14;bY=2.62;bR=.56;MB=v(.93f,.94f,.97f);RB=.10;}
 if(T==3){MB=gold;MA=silv;float k[]={0,.60,.44,.60,.44,.60,.44,.66,.36,.71,.18,.79,.12,.92,.11,1.12,.11,1.12,.19,1.16,.19,1.22,.12,1.25,.12,1.25,.34,1.32,.62,1.52,.74,1.80,.77,2.06,.77,2.06,.82,2.09,.82,2.15,.74,2.18,.74,2.18,.62,2.34,.36,2.46,.16,2.52,.16,2.52,.12,2.58,.14,2.62,0,2.63};cr(k,sizeof k/8,1);grid(P,1);
  float h[]={.72,1.96,.90,2.14,1.05,2.06,1.07,1.84,.96,1.62,.78,1.54,.58,1.50};cr(h,7,0);grid(H,0);HR=.038;FN=22;FA=.035;FT=0;FY0=1.28;FY1=1.76;bY=2.86;bR=.26;}
 float*im=calloc(W*HH*3,4),*al=calloc(W*HH,4);
 #pragma omp parallel for schedule(dynamic,2)
 for(int j=0;j<HH;j++){for(int i=0;i<W;i++){V s={0,0,0};rs=(j*7919u+i*104729u+1)*2654435761u|1;for(int k=0;k<4;k++)rn();for(int k=0;k<S;k++){float x=((i+rn())/W*2-1)*BW,y=BH*(1-(j+rn())/HH);y=y*1.0236f-.0f-.0f;V o=v(0,2.05f,13),d=nm(sb(v(x,y*(BH/BH)/1.0236f,ZF),o));if(ST==2){int q;V n0=nm(d);float tt=tro(o,n0,40,&q);if(tt>0)al[j*W+i]+=1.f/S;else continue;}V c=trace(o,d);float m=fmaxf(c.x,fmaxf(c.y,c.z));if(m>14)c=ml(c,14/m);s=ad(s,c);}s=ml(s,1.f/S);im[(j*W+i)*3]=s.x;im[(j*W+i)*3+1]=s.y;im[(j*W+i)*3+2]=s.z;}}
 f=fopen(a[5],"wb");fwrite(im,4,W*HH*3,f);if(ST==2)fwrite(al,4,W*HH,f);fclose(f);return 0;}
