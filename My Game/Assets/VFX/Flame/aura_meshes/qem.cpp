// quadric edge-collapse simplification (after Garland-Heckbert / Forstmann's threshold scheme)
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
struct V3{double x,y,z;V3(double a=0,double b=0,double c=0):x(a),y(b),z(c){} V3 operator-(const V3&o)const{return V3(x-o.x,y-o.y,z-o.z);} V3 operator+(const V3&o)const{return V3(x+o.x,y+o.y,z+o.z);} V3 operator*(double s)const{return V3(x*s,y*s,z*s);} double dot(const V3&o)const{return x*o.x+y*o.y+z*o.z;} V3 cross(const V3&o)const{return V3(y*o.z-z*o.y,z*o.x-x*o.z,x*o.y-y*o.x);} double len()const{return sqrt(dot(*this));}};
struct Q{double m[10];Q(){for(double&d:m)d=0;} Q(double a,double b,double c,double d){double t[]={a*a,a*b,a*c,a*d,b*b,b*c,b*d,c*c,c*d,d*d};for(int i=0;i<10;i++)m[i]=t[i];} Q operator+(const Q&o)const{Q r;for(int i=0;i<10;i++)r.m[i]=m[i]+o.m[i];return r;} double det(int a,int b,int c,int d,int e,int f,int g,int h,int i)const{return m[a]*m[e]*m[i]+m[c]*m[d]*m[h]+m[b]*m[f]*m[g]-m[c]*m[e]*m[g]-m[a]*m[f]*m[h]-m[b]*m[d]*m[i];}};
struct Tri{int v[3];double err[4];bool del,dirty;V3 n;};
struct Vt{V3 p;int ts,tc;Q q;bool border;};
struct Ref{int tid,tv;};
static double verr(const Q&q,double x,double y,double z){return q.m[0]*x*x+2*q.m[1]*x*y+2*q.m[2]*x*z+2*q.m[3]*x+q.m[4]*y*y+2*q.m[5]*y*z+2*q.m[6]*y+q.m[7]*z*z+2*q.m[8]*z+q.m[9];}
struct S{vector<Tri>t;vector<Vt>v;vector<Ref>r;
 double err(int a,int b,V3&p){Q q=v[a].q+v[b].q;bool bo=v[a].border&&v[b].border;double d=q.det(0,1,2,1,4,5,2,5,7);
  if(fabs(d)>1e-9&&!bo){p.x=-1/d*q.det(1,2,3,4,5,6,5,7,8);p.y=1/d*q.det(0,2,3,1,5,6,2,7,8);p.z=-1/d*q.det(0,1,3,1,4,6,2,5,8);
   V3 mid=(v[a].p+v[b].p)*.5; if((p-mid).len()<3*(v[a].p-v[b].p).len()+1e-6) return verr(q,p.x,p.y,p.z);}
  V3 A=v[a].p,B=v[b].p,C=(A+B)*.5;double e1=verr(q,A.x,A.y,A.z),e2=verr(q,B.x,B.y,B.z),e3=verr(q,C.x,C.y,C.z),e=min(e1,min(e2,e3));p=e==e1?A:e==e2?B:C;return e;}
 bool flipped(V3 p,int i1,Vt&v0,vector<char>&d){for(int k=0;k<v0.tc;k++){Tri&T=t[r[v0.ts+k].tid];if(T.del)continue;int s=r[v0.ts+k].tv,a=T.v[(s+1)%3],b=T.v[(s+2)%3];if(a==i1||b==i1){d[k]=1;continue;}V3 d1=v[a].p-p,d2=v[b].p-p;double l1=d1.len(),l2=d2.len();if(l1<1e-12||l2<1e-12)return true;d1=d1*(1/l1);d2=d2*(1/l2);if(fabs(d1.dot(d2))>.999)return true;V3 n=d1.cross(d2);n=n*(1/max(n.len(),1e-12));d[k]=0;if(n.dot(T.n)<.2)return true;}return false;}
 void upd(int i0,Vt&w,vector<char>&d,int&dt){V3 p;for(int k=0;k<w.tc;k++){Ref rr=r[w.ts+k];Tri&T=t[rr.tid];if(T.del)continue;if(d[k]){T.del=true;dt++;continue;}T.v[rr.tv]=i0;T.dirty=true;for(int j=0;j<3;j++)T.err[j]=err(T.v[j],T.v[(j+1)%3],p);T.err[3]=min(T.err[0],min(T.err[1],T.err[2]));r.push_back(rr);}}
 void mesh(int it){if(it>0){size_t d=0;for(size_t i=0;i<t.size();i++)if(!t[i].del)t[d++]=t[i];t.resize(d);}
  for(auto&x:v){x.ts=0;x.tc=0;}for(auto&T:t)for(int j=0;j<3;j++)v[T.v[j]].tc++;int s=0;for(auto&x:v){x.ts=s;s+=x.tc;x.tc=0;}r.resize(t.size()*3);for(size_t i=0;i<t.size();i++)for(int j=0;j<3;j++){Vt&x=v[t[i].v[j]];r[x.ts+x.tc]={(int)i,j};x.tc++;}
  if(it==0){for(auto&x:v){x.border=false;x.q=Q();}
   vector<int>vc,vi;for(size_t i=0;i<v.size();i++){vc.clear();vi.clear();for(int j=0;j<v[i].tc;j++){Tri&T=t[r[v[i].ts+j].tid];for(int k=0;k<3;k++){size_t o=0;int id=T.v[k];while(o<vc.size()&&vi[o]!=id)o++;if(o==vc.size()){vc.push_back(1);vi.push_back(id);}else vc[o]++;}}for(size_t j=0;j<vc.size();j++)if(vc[j]==1)v[vi[j]].border=true;}
   for(auto&T:t){V3 p[3];for(int j=0;j<3;j++)p[j]=v[T.v[j]].p;V3 n=(p[1]-p[0]).cross(p[2]-p[0]);n=n*(1/max(n.len(),1e-12));T.n=n;for(int j=0;j<3;j++)v[T.v[j]].q=v[T.v[j]].q+Q(n.x,n.y,n.z,-n.dot(p[0]));}
   V3 q;for(auto&T:t){for(int j=0;j<3;j++)T.err[j]=err(T.v[j],T.v[(j+1)%3],q);T.err[3]=min(T.err[0],min(T.err[1],T.err[2]));}}}
 void run(int target,double ag){int del=0,n0=t.size();vector<char>d0,d1;for(auto&T:t)T.del=false;
  for(int it=0;it<120;it++){if(n0-del<=target)break;if(it%5==0)mesh(it);for(auto&T:t)T.dirty=false;double th=1e-9*pow(double(it+3),ag);
   for(size_t i=0;i<t.size();i++){if(t[i].err[3]>th||t[i].del||t[i].dirty)continue;for(int j=0;j<3;j++)if(t[i].err[j]<th){int i0=t[i].v[j],i1=t[i].v[(j+1)%3];Vt&a=v[i0],&b=v[i1];if(a.border!=b.border)continue;V3 p;err(i0,i1,p);d0.assign(a.tc,0);d1.assign(b.tc,0);if(flipped(p,i1,a,d0))continue;if(flipped(p,i0,b,d1))continue;a.p=p;a.q=b.q+a.q;int ts=r.size();upd(i0,a,d0,del);upd(i0,b,d1,del);int tc=r.size()-ts;a.ts=ts;a.tc=tc;break;}if(n0-del<=target)break;}}
  size_t d=0;for(auto&x:v)x.tc=0;for(auto&T:t)if(!T.del){for(int j=0;j<3;j++)v[T.v[j]].tc=1;t[d++]=T;}t.resize(d);d=0;for(auto&x:v)if(x.tc){x.ts=d;v[d].p=x.p;d++;}
  // remap needs old index -> new: ts holds it
  for(auto&T:t)for(int j=0;j<3;j++)T.v[j]=v[T.v[j]].ts;v.resize(d);}
};
extern "C" int simplify(float*p,int nv,int*f,int nf,int target,double ag,int*onv){S s;s.v.resize(nv);for(int i=0;i<nv;i++){s.v[i].p=V3(p[3*i],p[3*i+1],p[3*i+2]);}s.t.resize(nf);for(int i=0;i<nf;i++)for(int j=0;j<3;j++)s.t[i].v[j]=f[3*i+j];
 // keep a copy of ts mapping safe: v[d].p overwrite is in-order so fine
 s.run(target,ag);*onv=s.v.size();for(size_t i=0;i<s.v.size();i++){p[3*i]=s.v[i].p.x;p[3*i+1]=s.v[i].p.y;p[3*i+2]=s.v[i].p.z;}for(size_t i=0;i<s.t.size();i++)for(int j=0;j<3;j++)f[3*i+j]=s.t[i].v[j];return s.t.size();}
