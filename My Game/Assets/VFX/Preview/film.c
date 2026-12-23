// film blocks.txt W H fov cx cy cz lx ly lz > rgb24 frames : the blocks of vfxview/build.py as a film (2 x 2 supersampled, z-buffer, neon glow)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{float x,y,z;}V;
static V sub(V a,V b){return(V){a.x-b.x,a.y-b.y,a.z-b.z};} static V add(V a,V b){return(V){a.x+b.x,a.y+b.y,a.z+b.z};} static V mul(V a,float k){return(V){a.x*k,a.y*k,a.z*k};}
static float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static V cross(V a,V b){return(V){a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};} static V nrm(V a){return mul(a,1/sqrtf(dot(a,a)));}
static int W,H,w2,h2; static float K; static V cam,F,R,U; static float *img,*glow,*zb;
static void poly(V*p,int n,const float*col,float a,int neon,int write){
  V q[12]; int m=0; const float N=.3f;                       // near plane
  for(int i=0;i<n;i++){V A=p[i],B=p[(i+1)%n]; float da=dot(sub(A,cam),F)-N,db=dot(sub(B,cam),F)-N; if(da>0)q[m++]=A; if((da>0)!=(db>0))q[m++]=add(A,mul(sub(B,A),da/(da-db)));}
  if(m<3)return;
  float X[12],Y[12],x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;
  for(int i=0;i<m;i++){V v=sub(q[i],cam); float z=dot(v,F); X[i]=w2*.5f+dot(v,R)*K/z; Y[i]=h2*.5f-dot(v,U)*K/z; x0=fminf(x0,X[i]);x1=fmaxf(x1,X[i]);y0=fminf(y0,Y[i]);y1=fmaxf(y1,Y[i]);}
  int xa=fmaxf(0,floorf(x0)),xb=fminf(w2-1,ceilf(x1)),ya=fmaxf(0,floorf(y0)),yb=fminf(h2-1,ceilf(y1)); if(xa>xb||ya>yb)return;
  V nn=cross(sub(q[1],q[0]),sub(q[2],q[0])); float D=dot(nn,sub(q[0],cam)); if(fabsf(D)<1e-9f)return; float nf=dot(nn,F)/D,nr=dot(nn,R)/D/K,nu=dot(nn,U)/D/K;
  for(int y=ya;y<=yb;y++){ float py=y+.5f,l=1e9,r=-1e9;       // convex: the span of this line
    for(int i=0;i<m;i++){int j=(i+1)%m; float a0=Y[i],b0=Y[j]; if((a0<=py)==(b0<=py))continue; float x=X[i]+(X[j]-X[i])*(py-a0)/(b0-a0); l=fminf(l,x); r=fmaxf(r,x);}
    if(l>r)continue; int a1=fmaxf(xa,ceilf(l-.5f)),b1=fminf(xb,floorf(r-.5f)); float iz=nf+(a1+.5f-w2*.5f)*nr+(h2*.5f-py)*nu; float*Z=zb+(size_t)y*w2,*I=img+(size_t)3*(y*(size_t)w2+a1),*G=glow+(size_t)3*(y*(size_t)w2+a1);
    for(int x=a1;x<=b1;x++,iz+=nr,I+=3,G+=3) if(iz>Z[x]*1.00002f+1e-7f){ if(write)Z[x]=iz; for(int c=0;c<3;c++){I[c]=I[c]*(1-a)+col[c]*a; G[c]=G[c]*(1-a)+(neon?col[c]*a:0);} } } }
typedef struct{float d;V p[4];float c[3],a;int neon;}Q; static int cmp(const void*a,const void*b){float x=((Q*)a)->d,y=((Q*)b)->d; return x>y?-1:x<y;}
static void box(float*s,int w,int h,int r){ float*t=malloc(sizeof(float)*(w>h?w:h));
  for(int k=0;k<3;k++)for(int c=0;c<3;c++){ for(int y=0;y<h;y++){float a=0;float*p=s+3*y*w+c; for(int x=-r;x<=r;x++)a+=p[3*(x<0?0:x>=w?w-1:x)]; for(int x=0;x<w;x++){t[x]=a/(2*r+1); int o=x-r,i=x+r+1; a+=p[3*(i>=w?w-1:i)]-p[3*(o<0?0:o)];} for(int x=0;x<w;x++)p[3*x]=t[x];}
   for(int x=0;x<w;x++){float a=0;float*p=s+3*x+c; size_t q=3*w; for(int y=-r;y<=r;y++)a+=p[q*(y<0?0:y>=h?h-1:y)]; for(int y=0;y<h;y++){t[y]=a/(2*r+1); int o=y-r,i=y+r+1; a+=p[q*(i>=h?h-1:i)]-p[q*(o<0?0:o)];} for(int y=0;y<h;y++)p[q*y]=t[y];}} free(t);}
static Q tq[60000]; static int nt; static float P[4000][20]; static int np;
static void frame(void){
  size_t n=(size_t)w2*h2; for(size_t i=0;i<n;i++){img[3*i]=20;img[3*i+1]=26;img[3*i+2]=46;} memset(glow,0,n*12); memset(zb,0,n*4);
  for(int i=-10;i<10;i++)for(int j=-28;j<6;j++){float c1[3]={62,58,74},c2[3]={56,52,66};V p[4]={{i*4,0,j*4},{i*4+4,0,j*4},{i*4+4,0,j*4+4},{i*4,0,j*4+4}};poly(p,4,((i+j)&1)?c1:c2,1,0,1);}
  static const int FI[6][4]={{0,1,3,2},{4,6,7,5},{0,4,5,1},{2,3,7,6},{0,2,6,4},{1,5,7,3}}; static const float FN[6][3]={{0,0,-1},{0,0,1},{0,-1,0},{0,1,0},{-1,0,0},{1,0,0}}; V SUN=nrm((V){-.45f,.8f,.4f}); nt=0;
  for(int k=0;k<np;k++){float*p=P[k],*M=p+3; V v[8]; for(int i=0;i<8;i++){float a=((i&1)-.5f)*p[12],b=(((i>>1)&1)-.5f)*p[13],c=(((i>>2)&1)-.5f)*p[14]; v[i]=(V){p[0]+M[0]*a+M[1]*b+M[2]*c,p[1]+M[3]*a+M[4]*b+M[5]*c,p[2]+M[6]*a+M[7]*b+M[8]*c};}
    float a=1-p[18]; int neon=p[19]>.5f; if(a<=0)continue;
    for(int f=0;f<6;f++){const float*q=FN[f]; V w={M[0]*q[0]+M[1]*q[1]+M[2]*q[2],M[3]*q[0]+M[4]*q[1]+M[5]*q[2],M[6]*q[0]+M[7]*q[1]+M[8]*q[2]}; V p0=v[FI[f][0]]; if(dot(sub(cam,p0),w)<=0)continue;
      float sh=neon?1:.42f+.5f*fmaxf(0,dot(w,SUN)); Q e; e.a=a;e.neon=neon; V m={0,0,0}; for(int i=0;i<4;i++){e.p[i]=v[FI[f][i]];m=add(m,mul(e.p[i],.25f));} for(int c=0;c<3;c++)e.c[c]=p[15+c]*255*sh;
      if(a>=.97f)poly(e.p,4,e.c,1,neon,1); else if(nt<60000){V d=sub(m,cam);e.d=dot(d,d);tq[nt++]=e;} } }
  qsort(tq,nt,sizeof(Q),cmp); for(int i=0;i<nt;i++)poly(tq[i].p,4,tq[i].c,tq[i].a,tq[i].neon,0);
  static float*A,*B,*G; int gw=W/4,gh=H/4; if(!A){A=malloc(gw*gh*12);B=malloc(gw*gh*12);G=malloc((size_t)W*H*12);} static unsigned char*out; if(!out)out=malloc((size_t)W*H*3);
  static float*I; if(!I)I=malloc((size_t)W*H*12);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++)for(int c=0;c<3;c++){size_t a=3*((size_t)(2*y)*w2+2*x)+c,b=a+(size_t)3*w2; I[3*(y*(size_t)W+x)+c]=(fminf(img[a],255)+fminf(img[a+3],255)+fminf(img[b],255)+fminf(img[b+3],255))*.25f; G[3*(y*(size_t)W+x)+c]=(glow[a]+glow[a+3]+glow[b]+glow[b+3])*.25f;}
  for(int y=0;y<gh;y++)for(int x=0;x<gw;x++)for(int c=0;c<3;c++){float s=0;for(int j=0;j<4;j++)for(int i=0;i<4;i++)s+=G[3*((size_t)(4*y+j)*W+4*x+i)+c];A[3*(y*gw+x)+c]=B[3*(y*gw+x)+c]=s/16;}
  box(A,gw,gh,2); box(B,gw,gh,8);
  for(int y=0;y<H;y++){float fy=fminf(fmaxf((y+.5f)/4-.5f,0),gh-1.001f);int iy=fy;fy-=iy; for(int x=0;x<W;x++){float fx=fminf(fmaxf((x+.5f)/4-.5f,0),gw-1.001f);int ix=fx;fx-=ix; for(int c=0;c<3;c++){
    #define S(T) ((T[3*(iy*gw+ix)+c]*(1-fx)+T[3*(iy*gw+ix+1)+c]*fx)*(1-fy)+(T[3*((iy+1)*gw+ix)+c]*(1-fx)+T[3*((iy+1)*gw+ix+1)+c]*fx)*fy)
    float v=I[3*(y*(size_t)W+x)+c]+(S(A)*.55f+S(B)*.45f)*.9f+G[3*(y*(size_t)W+x)+c]*.35f; out[3*(y*(size_t)W+x)+c]=v>255?255:v<0?0:v;}}}
  fwrite(out,3,(size_t)W*H,stdout);
}
int main(int c,char**v){ W=atoi(v[2]);H=atoi(v[3]);w2=2*W;h2=2*H; float fov=atof(v[4]); cam=(V){atof(v[5]),atof(v[6]),atof(v[7])}; V l={atof(v[8]),atof(v[9]),atof(v[10])}; F=nrm(sub(l,cam));R=nrm(cross(F,(V){0,1,0}));U=cross(R,F);K=h2*.5f/tanf(fov*M_PI/360);
  size_t n=(size_t)w2*h2; img=malloc(n*12);glow=malloc(n*12);zb=malloc(n*4); FILE*f=fopen(v[1],"r"); static char L[4096]; int on=0,fr=0; const char*name=c>11?v[11]:0;
  while(fgets(L,sizeof L,f)){ if(L[0]=='S'&&L[1]==' '){ if(on){frame();fr++;} np=0; char nm[64]; sscanf(L+2,"%63s",nm); on=!name||!strcmp(nm,name); } else if(L[0]=='P'&&L[1]==' '&&on&&np<4000){ char*p=L+2; for(int i=0;i<20;i++)P[np][i]=strtof(p,&p); np++; } }
  if(on){frame();fr++;} fprintf(stderr,"%d frames\n",fr); return 0; }
