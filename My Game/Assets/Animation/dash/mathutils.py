# the few pieces of Blender's mathutils that fight_core.py needs, for machines without Blender
import math
class Vector:
    __slots__=("x","y","z")
    def __init__(s,v=(0,0,0)): s.x,s.y,s.z=float(v[0]),float(v[1]),float(v[2])
    def __getitem__(s,i): return (s.x,s.y,s.z)[i]
    def __iter__(s): return iter((s.x,s.y,s.z))
    def __len__(s): return 3
    def __add__(s,o): return Vector((s.x+o.x,s.y+o.y,s.z+o.z))
    def __sub__(s,o): return Vector((s.x-o.x,s.y-o.y,s.z-o.z))
    def __neg__(s): return Vector((-s.x,-s.y,-s.z))
    def __mul__(s,k): return Vector((s.x*k,s.y*k,s.z*k))
    __rmul__=__mul__
    def __truediv__(s,k): return Vector((s.x/k,s.y/k,s.z/k))
    def dot(s,o): return s.x*o.x+s.y*o.y+s.z*o.z
    def cross(s,o): return Vector((s.y*o.z-s.z*o.y,s.z*o.x-s.x*o.z,s.x*o.y-s.y*o.x))
    @property
    def length(s): return math.sqrt(s.x*s.x+s.y*s.y+s.z*s.z)
    def normalized(s): l=s.length; return Vector((s.x/l,s.y/l,s.z/l)) if l>1e-12 else Vector((0,0,0))
    def copy(s): return Vector((s.x,s.y,s.z))
    def lerp(s,o,k): return s+(o-s)*k
    def rotation_difference(s,o):
        a,b=s.normalized(),o.normalized(); d=a.dot(b)
        if d>0.9999999: return Quaternion((1,0,0,0))
        if d<-0.9999999:
            ax=a.cross(Vector((1,0,0)));  ax=ax if ax.length>1e-4 else a.cross(Vector((0,0,1))); return Quaternion(ax.normalized(),math.pi)
        c=a.cross(b); q=(1+d,c.x,c.y,c.z); l=math.sqrt(sum(k*k for k in q)); return Quaternion(tuple(k/l for k in q))
    def __repr__(s): return "V(%.3f %.3f %.3f)"%(s.x,s.y,s.z)
class Euler:
    def __init__(s,x,y,z): s.x,s.y,s.z=x,y,z
class Matrix:
    __slots__=("m",)
    def __init__(s,m): s.m=tuple(tuple(float(c) for c in r) for r in m)
    @staticmethod
    def Rotation(a,n,ax):
        c,s=math.cos(a),math.sin(a)
        return Matrix(((1,0,0),(0,c,-s),(0,s,c)) if ax=='X' else ((c,0,s),(0,1,0),(-s,0,c)) if ax=='Y' else ((c,-s,0),(s,c,0),(0,0,1)))
    def __matmul__(s,o):
        m=s.m
        if isinstance(o,Vector): return Vector((m[0][0]*o.x+m[0][1]*o.y+m[0][2]*o.z,m[1][0]*o.x+m[1][1]*o.y+m[1][2]*o.z,m[2][0]*o.x+m[2][1]*o.y+m[2][2]*o.z))
        n=o.m; return Matrix([[m[i][0]*n[0][j]+m[i][1]*n[1][j]+m[i][2]*n[2][j] for j in range(3)] for i in range(3)])
    def transposed(s): m=s.m; return Matrix([[m[j][i] for j in range(3)] for i in range(3)])
    inverted=transposed
    def col(s,j): return Vector((s.m[0][j],s.m[1][j],s.m[2][j]))
    def to_euler(s,order='ZYX'):
        m=s.m; b=math.asin(max(-1,min(1,m[0][2])))
        if abs(m[0][2])<0.999999: return Euler(math.atan2(-m[1][2],m[2][2]),b,math.atan2(-m[0][1],m[0][0]))
        return Euler(math.atan2(m[2][1],m[1][1]),b,0)
    def to_quaternion(s):
        m=s.m; t=m[0][0]+m[1][1]+m[2][2]
        if t>0: S=math.sqrt(t+1)*2; q=(.25*S,(m[2][1]-m[1][2])/S,(m[0][2]-m[2][0])/S,(m[1][0]-m[0][1])/S)
        elif m[0][0]>m[1][1] and m[0][0]>m[2][2]: S=math.sqrt(1+m[0][0]-m[1][1]-m[2][2])*2; q=((m[2][1]-m[1][2])/S,.25*S,(m[0][1]+m[1][0])/S,(m[0][2]+m[2][0])/S)
        elif m[1][1]>m[2][2]: S=math.sqrt(1+m[1][1]-m[0][0]-m[2][2])*2; q=((m[0][2]-m[2][0])/S,(m[0][1]+m[1][0])/S,.25*S,(m[1][2]+m[2][1])/S)
        else: S=math.sqrt(1+m[2][2]-m[0][0]-m[1][1])*2; q=((m[1][0]-m[0][1])/S,(m[0][2]+m[2][0])/S,(m[1][2]+m[2][1])/S,.25*S)
        return Quaternion(q)
class Quaternion:
    __slots__=("w","x","y","z")
    def __init__(s,a=(1,0,0,0),ang=None):
        if ang is None: s.w,s.x,s.y,s.z=map(float,a)
        else:
            v=a if isinstance(a,Vector) else Vector(a); v=v.normalized(); k=math.sin(ang/2); s.w,s.x,s.y,s.z=math.cos(ang/2),v.x*k,v.y*k,v.z*k
    def copy(s): return Quaternion((s.w,s.x,s.y,s.z))
    def inverted(s): return Quaternion((s.w,-s.x,-s.y,-s.z))
    def to_matrix(s):
        w,x,y,z=s.w,s.x,s.y,s.z; return Matrix(((1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)),(2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)),(2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y))))
    def __matmul__(s,o):
        if isinstance(o,Vector):
            u=Vector((s.x,s.y,s.z)); t=u.cross(o)*2; return o+t*s.w+u.cross(t)
        a,b=s,o; return Quaternion((a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z,a.w*b.x+a.x*b.w+a.y*b.z-a.z*b.y,a.w*b.y-a.x*b.z+a.y*b.w+a.z*b.x,a.w*b.z+a.x*b.y-a.y*b.x+a.z*b.w))
    def to_axis_angle(s):
        k=math.sqrt(s.x**2+s.y**2+s.z**2)
        return (Vector((1,0,0)),0.0) if k<1e-9 else (Vector((s.x/k,s.y/k,s.z/k)),2*math.atan2(k,s.w))
    @property
    def angle(s): return 2*math.atan2(math.sqrt(s.x**2+s.y**2+s.z**2),s.w)
    def rotation_difference(s,o): return o@s.inverted()
    def slerp(s,o,t):
        d=s.w*o.w+s.x*o.x+s.y*o.y+s.z*o.z; b=(o.w,o.x,o.y,o.z)
        if d<0: d=-d; b=tuple(-k for k in b)
        a=(s.w,s.x,s.y,s.z)
        if d>.9995: q=tuple(p+(r-p)*t for p,r in zip(a,b))
        else: th=math.acos(d); q=tuple((math.sin((1-t)*th)*p+math.sin(t*th)*r)/math.sin(th) for p,r in zip(a,b))
        l=math.sqrt(sum(k*k for k in q)); return Quaternion(tuple(k/l for k in q))
