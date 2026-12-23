// 3D fire: MAC grid, MacCormack temperature, buoyancy, vorticity confinement, red-black SOR. y is up.
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef float F;
static int X,Y,Z; static F *u,*v,*w,*u1,*v1,*w1,*T,*T1,*T2,*p,*dv,*cx,*cy,*cz,*cm;
#define I(i,j,k) ((size_t)(k)*(X+1)*(Y+1)+(size_t)(j)*(X+1)+(i))
static size_t N; static int openb=0; static F kdiff=0; static F expd=0; void setexp(F a){expd=a;} void setT(const F*in){for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++)T[(size_t)k*(X+1)*(Y+1)+(size_t)j*(X+1)+i]=in[(size_t)k*X*Y+(size_t)j*X+i];} void opts(int o,F k){openb=o;kdiff=k;} void fillv(F a){for(size_t q=0;q<N;q++)v[q]=a;}
static inline F cl(F a,F lo,F hi){return a<lo?lo:a>hi?hi:a;}
static F *al(){return (F*)calloc(N,sizeof(F));}
void init(int x,int y,int z){X=x;Y=y;Z=z;N=(size_t)(x+1)*(y+1)*(z+1);F**a[]={&u,&v,&w,&u1,&v1,&w1,&T,&T1,&T2,&p,&dv,&cx,&cy,&cz,&cm};for(int i=0;i<15;i++){if(*a[i])free(*a[i]);*a[i]=al();}}
// trilinear sample of field f whose sample (i,j,k) sits at (i+ox,j+oy,k+oz)
static inline F S(const F*f,F x,F y,F z,F ox,F oy,F oz,int nx,int ny,int nz){
 x=cl(x-ox,0,nx-1.001f);y=cl(y-oy,0,ny-1.001f);z=cl(z-oz,0,nz-1.001f);int i=(int)x,j=(int)y,k=(int)z;F a=x-i,b=y-j,c=z-k;
 #define g(q,r,s) f[I(i+q,j+r,k+s)]
 return (1-c)*((1-b)*((1-a)*g(0,0,0)+a*g(1,0,0))+b*((1-a)*g(0,1,0)+a*g(1,1,0)))+c*((1-b)*((1-a)*g(0,0,1)+a*g(1,0,1))+b*((1-a)*g(0,1,1)+a*g(1,1,1)));
}
static inline void vel(F x,F y,F z,F*a,F*b,F*c){*a=S(u,x,y,z,0,.5f,.5f,X+1,Y,Z);*b=S(v,x,y,z,.5f,0,.5f,X,Y+1,Z);*c=S(w,x,y,z,.5f,.5f,0,X,Y,Z+1);}
static inline void back(F x,F y,F z,F dt,F*bx,F*by,F*bz){F a,b,c;vel(x,y,z,&a,&b,&c);F mx=x-.5f*dt*a,my=y-.5f*dt*b,mz=z-.5f*dt*c;vel(mx,my,mz,&a,&b,&c);*bx=x-dt*a;*by=y-dt*b;*bz=z-dt*c;}
static void advT(F dt,F*src,F*dst){
 #pragma omp parallel for collapse(2) schedule(static)
 for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++){F a,b,c;back(i+.5f,j+.5f,k+.5f,dt,&a,&b,&c);dst[I(i,j,k)]=S(src,a,b,c,.5f,.5f,.5f,X,Y,Z);}
}
void step(F dt,F buoy,F vort,F cool,F coolp,F drag,int iters,F windx,F windz,F swirl){
 // forces: buoyancy + vorticity confinement
 #pragma omp parallel for collapse(2)
 for(int k=1;k<Z-1;k++)for(int j=1;j<Y-1;j++)for(int i=1;i<X-1;i++){
  #define UC(a,b,c) (.5f*(u[I(a,b,c)]+u[I(a+1,b,c)]))
  #define VC(a,b,c) (.5f*(v[I(a,b,c)]+v[I(a,b+1,c)]))
  #define WC(a,b,c) (.5f*(w[I(a,b,c)]+w[I(a,b,c+1)]))
  F ax=.5f*(WC(i,j+1,k)-WC(i,j-1,k)-VC(i,j,k+1)+VC(i,j,k-1));
  F ay=.5f*(UC(i,j,k+1)-UC(i,j,k-1)-WC(i+1,j,k)+WC(i-1,j,k));
  F az=.5f*(VC(i+1,j,k)-VC(i-1,j,k)-UC(i,j+1,k)+UC(i,j-1,k));
  size_t q=I(i,j,k);cx[q]=ax;cy[q]=ay;cz[q]=az;cm[q]=sqrtf(ax*ax+ay*ay+az*az);}
 #pragma omp parallel for collapse(2)
 for(int k=2;k<Z-2;k++)for(int j=2;j<Y-2;j++)for(int i=2;i<X-2;i++){size_t q=I(i,j,k);
  F gx=.5f*(cm[I(i+1,j,k)]-cm[I(i-1,j,k)]),gy=.5f*(cm[I(i,j+1,k)]-cm[I(i,j-1,k)]),gz=.5f*(cm[I(i,j,k+1)]-cm[I(i,j,k-1)]);
  F l=1.f/(sqrtf(gx*gx+gy*gy+gz*gz)+1e-5f);gx*=l;gy*=l;gz*=l;
  F fx=vort*(gy*cz[q]-gz*cy[q]),fy=vort*(gz*cx[q]-gx*cz[q]),fz=vort*(gx*cy[q]-gy*cx[q]);
  F x0=(i+.5f-X*.5f),z0=(k+.5f-Z*.5f);
  fx+=-swirl*z0*T[q]+windx*T[q];fz+=swirl*x0*T[q]+windz*T[q];
  u1[q]=fx;v1[q]=fy+buoy*T[q];w1[q]=fz;}
 #pragma omp parallel for collapse(2)
 for(int k=2;k<Z-2;k++)for(int j=2;j<Y-2;j++)for(int i=3;i<X-2;i++){size_t q=I(i,j,k);
  u[q]+=dt*.5f*(u1[q]+u1[I(i-1,j,k)]);}
 #pragma omp parallel for collapse(2)
 for(int k=2;k<Z-2;k++)for(int j=3;j<Y-2;j++)for(int i=2;i<X-2;i++){size_t q=I(i,j,k);v[q]+=dt*.5f*(v1[q]+v1[I(i,j-1,k)]);}
 #pragma omp parallel for collapse(2)
 for(int k=3;k<Z-2;k++)for(int j=2;j<Y-2;j++)for(int i=2;i<X-2;i++){size_t q=I(i,j,k);w[q]+=dt*.5f*(w1[q]+w1[I(i,j,k-1)]);}
 // projection
 #pragma omp parallel for collapse(2)
 for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++)dv[I(i,j,k)]=u[I(i+1,j,k)]-u[I(i,j,k)]+v[I(i,j+1,k)]-v[I(i,j,k)]+w[I(i,j,k+1)]-w[I(i,j,k)]-expd*T[I(i,j,k)];
 F om=1.78f;
 for(int it=0;it<iters;it++)for(int c=0;c<2;c++){
  #pragma omp parallel for
  for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=(j+k+c)&1;i<X;i+=2){size_t q=I(i,j,k);
   F s=(i>0?p[I(i-1,j,k)]:0)+(i<X-1?p[I(i+1,j,k)]:0)+(j>0?p[I(i,j-1,k)]:(openb?0:p[q]))+(j<Y-1?p[I(i,j+1,k)]:0)+(k>0?p[I(i,j,k-1)]:0)+(k<Z-1?p[I(i,j,k+1)]:0);
   p[q]+=om*((s-dv[q])/6.f-p[q]);}}
 #pragma omp parallel for collapse(2)
 for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<=X;i++){F a=i>0?p[I(i-1,j,k)]:0,b=i<X?p[I(i,j,k)]:0;u[I(i,j,k)]-=b-a;}
 #pragma omp parallel for collapse(2)
 for(int k=0;k<Z;k++)for(int j=openb?0:1;j<=Y;j++)for(int i=0;i<X;i++){F a=j>0?p[I(i,j-1,k)]:0,b=j<Y?p[I(i,j,k)]:0;v[I(i,j,k)]-=b-a;}
 #pragma omp parallel for collapse(2)
 for(int k=0;k<=Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++){F a=k>0?p[I(i,j,k-1)]:0,b=k<Z?p[I(i,j,k)]:0;w[I(i,j,k)]-=b-a;}
 // advect temperature (MacCormack, clamped)
 advT(dt,T,T1);advT(-dt,T1,T2);
 #pragma omp parallel for collapse(2)
 for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++){size_t q=I(i,j,k);F t=T1[q]+.5f*(T[q]-T2[q]);
  F a,b,c;back(i+.5f,j+.5f,k+.5f,dt,&a,&b,&c);a=cl(a-.5f,0,X-1.001f);b=cl(b-.5f,0,Y-1.001f);c=cl(c-.5f,0,Z-1.001f);int ii=a,jj=b,kk=c;F lo=1e9,hi=-1e9;
  for(int r=0;r<8;r++){F q2=T[I(ii+(r&1),jj+((r>>1)&1),kk+(r>>2))];if(q2<lo)lo=q2;if(q2>hi)hi=q2;}
  t=cl(t,lo,hi);t-=dt*cool*powf(t>0?t:0,coolp)+dt*cool*.18f;T1[q]=t<0?0:t;}
 F*s=T;T=T1;T1=s;
 if(kdiff>0){
 #pragma omp parallel for collapse(2)
 for(int k=1;k<Z-1;k++)for(int j=1;j<Y-1;j++)for(int i=1;i<X-1;i++){size_t q=I(i,j,k);T1[q]=T[q]+kdiff*dt*(T[q-1]+T[q+1]+T[I(i,j-1,k)]+T[I(i,j+1,k)]+T[I(i,j,k-1)]+T[I(i,j,k+1)]-6*T[q]);}
 s=T;T=T1;T1=s;}
 // advect velocity
 F dk=expf(-drag*dt);
 #pragma omp parallel for collapse(2)
 for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<=X;i++){F a,b,c;back(i,j+.5f,k+.5f,dt,&a,&b,&c);u1[I(i,j,k)]=dk*S(u,a,b,c,0,.5f,.5f,X+1,Y,Z);}
 #pragma omp parallel for collapse(2)
 for(int k=0;k<Z;k++)for(int j=0;j<=Y;j++)for(int i=0;i<X;i++){F a,b,c;back(i+.5f,j,k+.5f,dt,&a,&b,&c);v1[I(i,j,k)]=(j==0&&!openb)?0:dk*S(v,a,b,c,.5f,0,.5f,X,Y+1,Z);}
 #pragma omp parallel for collapse(2)
 for(int k=0;k<=Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++){F a,b,c;back(i+.5f,j+.5f,k,dt,&a,&b,&c);w1[I(i,j,k)]=dk*S(w,a,b,c,.5f,.5f,0,X,Y,Z+1);}
 s=u;u=u1;u1=s;s=v;v=v1;v1=s;s=w;w=w1;w1=s;
}
// source: target temperature / velocity fields blended in by mask (cell-centred arrays X*Y*Z, x fastest)
void source(const F*mask,const F*tt,const F*tu,const F*tv,const F*tw,int ymax){
 #pragma omp parallel for collapse(2)
 for(int k=0;k<Z;k++)for(int j=0;j<ymax;j++)for(int i=0;i<X;i++){size_t m=(size_t)k*X*ymax+(size_t)j*X+i;F a=mask[m];if(a<=0)continue;size_t q=I(i,j,k);
  if(tt[m]>T[q])T[q]+=a*(tt[m]-T[q]);u[q]+=a*(tu[m]-u[q]);v[q]+=a*(tv[m]-v[q]);w[q]+=a*(tw[m]-w[q]);}
}
void getT(F*out){
 #pragma omp parallel for collapse(2)
 for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++)out[(size_t)k*X*Y+(size_t)j*X+i]=T[I(i,j,k)];}
float maxv(){F m=0;for(size_t q=0;q<N;q++){if(fabsf(v[q])>m)m=fabsf(v[q]);if(fabsf(u[q])>m)m=fabsf(u[q]);}return m;}
// ---------------------------------------------------------------- flat renderer: z-buffer, back-face culling
// verts in view space (x right, y up, z toward viewer), scaled to pixels. col id per triangle -> id buffer
void raster(const F*vtx,const int*tri,const int*tc,int nt,int W,int H,F*zb,int*ib){
 for(int t=0;t<nt;t++){const F*a=vtx+3*tri[3*t],*b=vtx+3*tri[3*t+1],*c=vtx+3*tri[3*t+2];
  F ar=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]);if(ar<=0)continue; // counter-clockwise in x-right,y-up = facing the viewer
  F ax=a[0],ay=H-1-a[1],bx=b[0],by=H-1-b[1],cx_=c[0],cy_=H-1-c[1];
  int x0=(int)floorf(fminf(ax,fminf(bx,cx_))),x1=(int)ceilf(fmaxf(ax,fmaxf(bx,cx_))),y0=(int)floorf(fminf(ay,fminf(by,cy_))),y1=(int)ceilf(fmaxf(ay,fmaxf(by,cy_)));
  if(x0<0)x0=0;if(y0<0)y0=0;if(x1>=W)x1=W-1;if(y1>=H)y1=H-1;F inv=1.f/((bx-ax)*(cy_-ay)-(cx_-ax)*(by-ay));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){F l1=((x-ax)*(cy_-ay)-(cx_-ax)*(y-ay))*inv,l2=((bx-ax)*(y-ay)-(x-ax)*(by-ay))*inv,l0=1-l1-l2;
   if(l0<-1e-4f||l1<-1e-4f||l2<-1e-4f)continue;F z=l0*a[2]+l1*b[2]+l2*c[2];int q=y*W+x;if(z>zb[q]){zb[q]=z;ib[q]=tc[t];}}}
}
