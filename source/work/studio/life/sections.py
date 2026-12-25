"""Edition 3 | atlas of plant and animal cell sections.
Run from Blender's Python. Atlas coordinates: X transverse, Y posterior, Z above slide.
Ten plant structures and seven animal structures, individually pickable. Linear vertex paint, short-range visibility,
shared studio lights in renderer. All distances are in illustration units.
"""
import bpy,math,random,os,ctypes,sys
import numpy as np
from pathlib import Path
from math import sin,cos,pi,sqrt,tau,exp,atan2
from mathutils import Vector as V, Matrix
from functools import lru_cache
OUT=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
R=random.Random(938)
rn=R.uniform
@lru_cache(None)
def color(s):
    return V(tuple((int(s[i:i+2],16)/255.)**2.2 for i in (0,2,4)))
def mix(x,y,f):return color(x).lerp(color(y),f)
def xyz(v):return (v[0],-v[2],v[1])
def frame(org,roll=0,tilt=0,pitch=0,scale=1):
    mat=Matrix.Rotation(roll,3,'Z')@Matrix.Rotation(tilt,3,'X')@Matrix.Rotation(pitch,3,'Y')
    at=V(org)
    return lambda x,y,z:at+(mat@V((x,y,z)))*scale
def loc(x,y,z):return V((x,y,z))
def signroot(x,a):return math.copysign(abs(x)**a,x)
class Obj:
    def __init__(self,name):
        self.name=name;self.v=[];self.f=[];self.c=[]
    def grid(self,n,m,fn,shade,loop=True,flip=False):
        off=len(self.v)
        for j in range(m+1):
            for i in range(n):
                u,v=i/(n if loop else n-1),j/m
                self.v.append(xyz(fn(u,v)))
                c=shade(u,v) if callable(shade) else shade
                self.c.append(tuple(color(c) if type(c)==str else c))
                if j and (loop or i<n-1):
                    a=off+(j-1)*n+i;b=off+(j-1)*n+(i+1)%n
                    self.f.append((a,b,b+n,a+n) if not flip else (a,a+n,b+n,b))
    def balloon(self,org,r,c,n=12,m=7,e=1,rot=0,warp=None):
        if type(r) in (float,int):r=(r,r,r)
        tr=frame(org,rot)
        def shape(u,v):
            a=u*tau;b=(v-.5)*pi*.9999
            x=signroot(cos(a)*cos(b),e)*r[0];y=signroot(sin(a)*cos(b),e)*r[1];z=signroot(sin(b),e)*r[2]
            if warp:x,y,z=warp(x,y,z,a,b)
            return tr(x,y,z)
        self.grid(n,m,shape,c)
    def trace(self,points,r,c,n=6,closed=False):
        pts=[V(p) for p in points];L=len(pts)
        def diff(i):
            if closed:return (pts[(i+1)%L]-pts[(i-1)%L]).normalized()
            return (pts[min(L-1,i+1)]-pts[max(0,i-1)]).normalized()
        fs=[];side=V((0,0,1)) if abs(diff(0).z)<.95 else V((1,0,0))
        for j,p in enumerate(pts):
            t=diff(j)
            if closed:t=diff(j);side=V((0,0,1)) if abs(t.z)<.99 else side
            a=t.cross(side).normalized();b=t.cross(a).normalized()
            side=-b
            size=r(j/(L-1)) if callable(r) else r
            fs.append((p,a*size,b*size))
        if closed:fs.append(fs[0])
        def ring(u,v):
            p,a,b=fs[round((len(fs)-1)*v)];return p+a*cos(tau*u)+b*sin(tau*u)
        self.grid(n,len(fs)-1,ring,c)
    def place(self,scene):
        d=bpy.data.meshes.new(self.name)
        d.from_pydata(self.v,[],self.f)
        d.validate();d.update()
        d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
        o=bpy.data.objects.new(self.name,d);scene.collection.objects.link(o)
        mat=bpy.data.materials.new('Atlas · '+self.name);mat.use_nodes=True
        bs=mat.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Roughness'].default_value=.38
        vc=mat.node_tree.nodes.new('ShaderNodeVertexColor');vc.layer_name='Ink'
        mat.node_tree.links.new(vc.outputs['Color'],bs.inputs['Base Color'])
        d.materials.append(mat)
        return o
def paint(scene,parts):
    meshes=[o.place(scene) for o in parts];pos=[];nor=[];tri=[];base=0
    for ob in meshes:
        d=ob.data;d.calc_loop_triangles()
        p=np.empty(len(d.vertices)*3,'f');n=p.copy();ix=np.empty(len(d.loop_triangles)*3,np.int32)
        d.vertices.foreach_get('co',p);d.vertices.foreach_get('normal',n)
        d.loop_triangles.foreach_get('vertices',ix)
        pos.append(p);nor.append(n);tri.append(ix+base);base+=len(d.vertices)
    ps=np.concatenate(pos);ns=np.concatenate(nor);inds=np.concatenate(tri)
    assert np.isfinite(ps).all() and np.isfinite(ns).all() and inds.min()>=0 and inds.max()<base
    ao=np.ones(base,'f')
    if os.environ.get('ATLAS_AO'):
        lib=ctypes.CDLL(os.environ['ATLAS_AO']);sky=lib.sky
        sky.argtypes=[ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int]
        sky.restype=None;ao[:]=0
        sky(base,ps.ctypes.data,ns.ctypes.data,len(inds)//3,inds.ctypes.data,ao.ctypes.data,64)
    start=0
    for o,obj in zip(meshes,parts):
        d=o.data;n=len(d.vertices);attr=d.color_attributes.new(name='Ink',type='BYTE_COLOR',domain='POINT')
        # Keep the wall and membrane readable even without their cytoplasm.
        visibility=ao[start:start+n,None]**1.39
        if obj.name in ('pPart1','aPart1','pPart4'):visibility=.38+.62*visibility
        cols=np.ones((n,4),'f');cols[:,:3]=np.array(obj.c,dtype='f')*visibility
        attr.data.foreach_set('color',cols.reshape(-1));d.update();start+=n
    print(scene.name,base,'vertices',len(inds)//3,'triangles, AO',ao.min(),ao.mean(),flush=True)
def wall(t,animal):
    # Six undulating cell wall junctions, superellipse boundary near the anticlinal walls.
    a=t*tau;dx,dy=cos(a),sin(a)
    if animal:
        f=1+.047*sin(3*a+.84)+.028*cos(5*a)+.009*sin(a*9)
        return 2.02*dx*f,1.68*dy*f,.029*sin(5*a)
    f=1+.033*sin(3*a+.6)+.022*sin(4*a+1.1)+.026*cos(6*a-.9)+.124*(.5+.5*cos(6*a-.94))**10
    return 2.27*signroot(dx,.748)*f+.112*dy,1.72*signroot(dy,.748)*f,.066*cos(6*a-.9)+.024*sin(9*a)
def basebody(g,animal):
    plasma=g[3];wallgroup=g[4];mem=g[1];N=144
    def rim(o,profile,wobble=1):
        # Interpolate broad spans to avoid a radial fan on the underside.
        rings=[]
        for (f0,z0,c0),(f1,z1,c1) in zip(profile,profile[1:]):
            subdivisions=max(1,int(abs(f0-f1)*12))
            for i in range(subdivisions):
                t=i/subdivisions
                rings.append((f0+(f1-f0)*t,z0+(z1-z0)*t,mix(c0,c1,t)))
        f,z,c=profile[-1];rings.append((f,z,color(c)));profile=rings
        def sample(u,v):
            x,y,d=wall(u,animal);f,z,c=profile[round(v*(len(profile)-1))];a=u*tau
            if f<.8:
                t=(1-f/.8)**2
                x=x*(1-t)+cos(a)*2.025*t
                y=y*(1-t)+sin(a)*1.657*t
            return x*f,y*f,z+wobble*d*min(1,f*f*1.32)
        def pigment(u,v):
            f,z,c=profile[round(v*(len(profile)-1))]
            a=u*tau
            return c*(.97+min(1,f*f*1.32)*(.13*sin(5*a)+.05*sin(21*a+v*3)+.032*sin(32*a+v*9)))
        o.grid(N,len(profile)-1,sample,pigment)
    if not animal:
        rim(wallgroup,[(.002,-.73,'52742d'),(.81,-.72,'6b8832'),(.92,-.707,'699032'),(.973,-.647,'86b640'),(.992,-.582,'739837'),(1,-.39,'6e9634'),(1.005,-.02,'7ca733'),(1.009,.187,'89bc40'),(1.011,.235,'a9d44a'),(1.007,.258,'c1e652'),(.996,.28,'9dbf35'),(.984,.29,'d3ee74'),(.968,.294,'bbe446'),(.955,.292,'94c735'),(.951,.285,'d6e871'),(.942,.271,'96c438'),(.932,.265,'6e9a26'),(.927,.232,'75aa25'),(.925,.16,'408844'),(.928,-.50,'285932'),(.918,-.64,'668931'),(.01,-.663,'658323')])
        for j in range(12):
            def line(u):
                x,y,d=wall(u,animal);s=1.002+.006*sin(j*1.8+u*30)+.003*cos(j+u*110)
                return x*s,y*s,-.56+j*.068+d+.03*sin(37*u+.2*j)
            wallgroup.trace([line(i/N) for i in range(N)],rn(.004,.011),R.choice(['95b038','82ae42','589032','97b341']),4,True)
    a=1.0 if animal else .921
    rim(mem,[(.01,-.71,'2c5fa1'),(a*.53,-.69,'4e89ad'),(a*.79,-.63,'347491'),(a*.94,-.47,'589abd'),(a*.99,-.27,'5895be'),(a,.12,'457ab3' if animal else '1b6b4a'),(a,.224,'72bdd5' if animal else '339e67'),(a*.995,.254,'c7f2ff' if animal else '9ae498'),(a*.982,.256,'87def4' if animal else '63ca85'),(a*.956,.232,'4188ca' if animal else '227953'),(a*.956,.023,'4187a8' if animal else '287957'),(a*.52,-.32,'508bb2' if animal else '419892'),(.001,-.41,'5d8fad' if animal else '4c9f97')])
    # Pale granulated cytosol, concentric contours remain below the organelles.
    f=a*.956
    rim(plasma,[(.003,-.58,'487e9b'),(.66,-.43,'548db2'),(f*.9,-.28,'537d67'),(f,-.07,'487863'),(f,.136,'81a653'),(f*.99,.15,'739642')]+[(f*(1-i/23),.162+.007*cos(i*.41),'729bb7' if animal else '799d56') for i in range(1,24)],.28)
    for i in range(46):
        a0=rn(0,1);d=rn(.06,.24);ratio=rn(.46,.946)*a
        def strand(t):
            u=a0+d*t;x,y,z=wall(u,animal);s=ratio+.042*sin(t*7+i)+.016*sin(t*15+i)+.02*(t-.5)
            return (x*s,y*s,.177+z*.3+.036*sin(t*11+i))
        plasma.trace([strand(j/23) for j in range(24)],rn(.008,.021),R.choice(['7495d1','9dcadc','c8d6df'] if animal else ['9eba33','ccdc66','aecc48','ebe384']),5)
def vesicle(obj,pos,r,col):
    obj.balloon(pos,(r,r,r*.94),lambda u,v:color(col)*(.81+.27*sin(v*pi)),10 if r>.038 else 7,6 if r>.038 else 4)
def chloroplast(obj,origin,angle,size):
    # The stroma is exposed at the cut. Paired lamellae connect different
    # grana rather than extending through the envelope of the chloroplast.
    f=frame(origin,angle,.08,-.07,size)
    rows=[(.002,-.125,'386720'),(.56,-.108,'588522'),(.851,-.061,'649221'),(.97,.027,'478b1b'),(1,.096,'72a61d'),(.992,.143,'b1d535'),(.971,.162,'e0ef67'),(.94,.165,'90b326'),(.916,.161,'507b17'),(.898,.15,'a4da42'),(.878,.146,'daee74'),(.859,.133,'518117'),(.843,.043,'396610'),(.56,.012,'508617'),(.002,.008,'76a834')]
    def path(u,v):
        e,z,c=rows[round(v*(len(rows)-1))];a=u*tau
        return f(e*.424*cos(a),e*.25*sin(a)+e*.025*cos(2*a),z-.027*e*cos(2*a))
    obj.grid(48,len(rows)-1,path,lambda u,v:rows[round(v*(len(rows)-1))][2])
    grana=[(-.236,.003,5),(-.115,-.096,6),(-.062,.061,5),(.075,-.085,5),(.123,.071,5),(.245,-.038,4)]
    for j,k in [(0,1),(0,2),(1,2),(1,3),(2,3),(2,4),(3,4),(3,5),(4,5)]:
        x0,y0,_=grana[j];x1,y1,_=grana[k]
        for h,col in [(.075,'87bd2e'),(.114,'a7d838')]:
            obj.trace([f(x0,y0,h),f((x1+x0)*.5,(y1+y0)*.5,h-.007),f(x1,y1,h+.002)],size*.008,col,6)
    for i,(x,y,h) in enumerate(grana):
        for j in range(h):
            z=.048+j*.034
            obj.balloon(f(x+.003*sin(j*2.74),y+.004*cos(j*1.82),z),(.071*size,.067*size,.0134*size),lambda u,v:mix('184c10','aee337',.025+.59*sin(v*pi)**2+.142*v),16,6,.78)
        obj.balloon(f(x+.004,y,z+.011),(.056*size,.052*size,.006*size),lambda u,v:mix('487e1c','90b92d',.48+.32*v+.143*sin(3*tau*u)),16,4,.81)
    for i in range(17):
        a=i*2.399;r=.76+.061*sin(2*a+.87)
        obj.balloon(f(.388*r*cos(a),.227*r*sin(a),.058+.017*cos(i*3.46)),size*(.006+.003*sin(a*4)),'d5e881',7,4)
def mito(obj,origin,angle,size):
    f=frame(origin,angle,.08,-.04,size)
    rows=[(.002,-.138,'c64520'),(.64,-.121,'d8511e'),(.89,-.074,'e76522'),(.954,-.026,'ee6932'),(1,.056,'f87a2f'),(.988,.106,'ff8d42'),(.951,.124,'ffc571'),(.914,.126,'ffedbc'),(.897,.117,'c75125'),(.878,.101,'912c17'),(.836,.101,'ff9b3d'),(.818,.114,'ffd994'),(.803,.111,'f76e23'),(.796,.036,'ad3214'),(.701,.014,'b7350e'),(.004,.017,'c64b15')]
    def bend(x):
        return .048*(2*(x/.372)**2-1)
    def point(u,v):
        e,z,c=rows[round(v*(len(rows)-1))];a=u*tau;x=e*.372*cos(a)
        return f(x,e*.168*sin(a)+bend(x),z+.014*e*sin(a))
    obj.grid(52,len(rows)-1,point,lambda u,v:rows[round(v*(len(rows)-1))][2])
    # Cristae are folds of the inner membrane. Joined sheets with a dark
    # intermembrane groove make the invaginations legible in a tilted close-up.
    for i in range(8):
        x=(i-3.5)*.0637
        side=1 if i%2 else -1
        h=.136*sqrt(max(.01,1-(x/.297)**2))
        def ridge(t,z):
            a=t*pi;v=sin(a)**.518
            w=x-.015*cos(a)+v*.009*sin(5*t+2*i)
            y=bend(w)+h*side*(1.028-v*(1.425+.185*sin(i*4.177)))
            return f(w,y,z+.009*sin(5*t+.28*i))
        obj.grid(22,3,lambda u,v:ridge(u,.012+v*.101),lambda u,v:mix('ce4e17','ffa843',.045+.884*v),False,side<0)
        obj.trace([ridge(j/21,.113) for j in range(22)],size*.0076,'ffe0a0',6)
    for i in range(19):
        x=.211*sin(i*1.72);y=bend(x)+.067*cos(i*1.58)
        obj.balloon(f(x,y,.033+sin(i*2)*.01),size*.0063,'ffc878',6,4)
def nucleus(o,at,r):
    # Slice a cap out of a double nuclear envelope, show nucleoplasm behind it.
    tr=frame(at,-.15,.365,.21,r)
    def face(u,v,r=1):
        a=tau*u;b=-pi/2+.0001+v*2.134
        return tr(r*cos(b)*cos(a),r*cos(b)*sin(a),r*sin(b))
    o.grid(64,26,face,lambda u,v:mix('47218f','9a50d7',.32+v*.53+.13*sin(6*tau*u)))
    o.grid(64,21,lambda u,v:face(u,v,.918),lambda u,v:mix('4b1373','8845bb',v*v),flip=True)
    o.grid(64,3,lambda u,v:face(u,1,1-.082*v),lambda u,v:mix('dda0ff','a962e6',v))
    for j in range(1,7):
        for i in range(j*3+1):
            a=(i+.5*(j%2))*tau/(j*3+1)
            b=-1.57+j*.319
            def pore(t,z):
                A=a+.061*cos(t)/cos(b);B=b+.061*sin(t)
                return tr(cos(B)*cos(A)*z,cos(B)*sin(A)*z,sin(B)*z)
            axis=(tr(cos(b)*cos(a),cos(b)*sin(a),sin(b))-V(at)).normalized()
            mid=tr(cos(b)*cos(a)*1.001,cos(b)*sin(a)*1.001,sin(b)*1.001)
            va=axis.orthogonal().normalized();vb=axis.cross(va)
            o.grid(10,5,lambda u,v:mid+(va*cos(tau*u)+vb*sin(tau*u))*r*(.060+.023*cos(v*tau))+axis*r*(.023*sin(v*tau)+.003),'9c63d6')
            o.grid(10,2,lambda u,v:mid+(va*cos(tau*u)+vb*sin(tau*u))*r*.045*(1-v)+axis*.004,'441462')
    o.balloon(tr(0,0,.015),(r*.902,r*.902,r*.264),lambda u,v:mix('290753','581395',v),38,15)
    o.balloon(tr(.13,-.14,.34),r*.338,lambda u,v:mix('451171','ae43ca',.23+.58*v),40,22)
    for i in range(31):
        phi=i*2.42;pts=[]
        for j in range(55):
            t=j/54;a=phi+t*2.48+.13*cos(t*26+i)
            s=(.59 if i%3==0 else .716)+.091*sin(t*41+i)+.081*sin(t*17+1.2*i)
            pts.append(tr(s*cos(a),s*sin(a),.10+.163*cos(11*t+2*i)+.094*sin(23*t-3*i)+.14))
        o.trace(pts,r*rn(.008,.018),R.choice(['c880ee','aa5ad6','8b4fd6','7935af','f3a1e9']),5)
    for j in range(44):
        a=rn(0,tau);b=rn(.54,.81)
        vesicle(o,tr(b*cos(a),b*sin(a),rn(.11,.35)),r*rn(.012,.032),R.choice(['e9c6ff','f993d5','6634b7']))
def cisternae(g,at,r,animal):
    er=g[4 if animal else 7];dots=g[6 if animal else 9]
    tr=frame(at,0,0,0,r)
    for j in range(6):
        start=(.44 if animal else .645)*pi+j*.121;span=(1.52 if animal else 1.17)*pi-j*.108
        def folded(t,v):
            a=start+span*t+.026*sin(17*t+j+v)
            radius=1.047+j*.115+.042*sin(a*6+.3*j)+.035*sin(14*a+.52*j)+.054*sin(v*6+a)
            s=sin(t*pi)**.48
            height=(-.28+s*(.825+.105*sin(a*9+j*.7)+.126*cos(6*a)-.037*j)) if animal else (-.27+s*(.794+.115*sin(a*8+j*.7)+.119*cos(6*a)-.043*j))
            return tr(radius*cos(a),radius*sin(a),-.42+v*(height+.42))
        def surf(u,v):
            return folded(u,v)
        # Curved sheets with thick, scalloped rims and ribosomes.
        er.grid(64,6,surf,lambda u,v:mix('153476' if not animal else '252186','5684e4' if not animal else '805ad5',v),False)
        er.trace([folded(i/63,1) for i in range(64)],r*.031,'81baf3' if not animal else 'b089f5',6)
        for i in range(24):
            u=rn(.04,.96)
            vesicle(dots,folded(u,rn(.65,1.04)),rn(.021,.044)*r,R.choice(['f9959a','ffc7ac','d31367']))
def golgi(part,at,angle,scale=1):
    f=frame(at,angle,.24,-.14,scale)
    for j in range(5):
        def band(u,v):
            x=(u-.5)*(.84-.048*j)
            y=.063*j+.094*sin(4.2*u-.67)+.054*cos(9*u+j*.25)+.025*cos(tau*v)
            return f(x,y,.037*j+(.082+.014*cos(u*tau*2.4))*sin(tau*v))
        part.grid(18,9,band,lambda u,v: mix('9230aa','ec8bef',.4+.14*sin(tau*v)+.07*j),False,True)
        for u in [0,1]:part.balloon(band(u,.75),(.05*scale,.042*scale,.082*scale),'ce70db')
        for i in range(3):
            vesicle(part,band(i%2,.23)+V((rn(-.08,.08),rn(-.03,.05),rn(.04,.1))),rn(.018,.049)*scale,R.choice(['d198f6','e0a0ea','ff8582']))
def fill(g,animal):
    organ=g[3]
    def fit(x,y):
        if animal:return (x/1.76)**2+(y/1.45)**2<1
        return abs(x/1.98)**2.6+abs(y/1.51)**2.6<1
    for i in range(410 if animal else 295):
        x=rn(-2.03,2.03);y=rn(-1.55,1.55)
        if not fit(x,y) or ((x-(-.19 if animal else .74))**2+(y-(.24 if animal else .46))**2<.46):continue
        c=R.choice(['96e5ea','ffc174','8c5ec4','ff7283','8bcd7a','a94198','e6b0ea'] if animal else ['b1b82f','cfdf6b','e5eeaf','ed7193','9974c1','ffb840','67c1cc'])
        size=rn(.012,.038) if i%4 else rn(.041,.084)
        z=.184+size*.59+rn(-.025,.034)
        vesicle(organ,(x,y,z),size,c)
def free_ribosomes(part,cx,cy,scale=1):
    # Show a small accessible cluster separately from the granules on the ER.
    # Illustrative proportions and subunits, not physical sizes or counts.
    for i in range(9):
        x=cx+scale*((i%3-1)*.144+rn(-.015,.015))
        y=cy+scale*((i//3-1)*.136+rn(-.012,.012))
        z=.302+rn(-.045,.054);a=.52*i-.2
        def lobe(x,y,z,a,b):
            return (x*(1+.062*sin(3*a+.7)*cos(b)),y+.005*sin(2*b),z+.006*cos(a*2)*cos(b))
        part.balloon((x,y,z),(.056*scale,.042*scale,.048*scale),lambda u,v:mix('812457','ca5a99',.22+.56*v),22,13,.86,a,lobe)
        part.balloon((x+.017*scale*cos(a),y+.012*scale*sin(a),z+.053*scale),(.038*scale,.027*scale,.028*scale),lambda u,v:mix('b13f80','ef8fbd',.22+.51*v),20,12,.83,a+.26,lobe)
def build(animal):
    name='animal' if animal else 'plant'
    scene=bpy.data.scenes.new(name);bpy.context.window.scene=scene
    parts=[Obj(('a' if animal else 'p')+'Part'+str(i)) for i in range(7 if animal else 10)]
    basebody(parts,animal)
    at=(-.19,.24,.378) if animal else (.74,.46,.401)
    rad=.652 if animal else .521
    nucleus(parts[0],at,rad);cisternae(parts,at,rad,animal)
    if not animal:
        def warp(x,y,z,a,b):
            s=1+.078*cos(3*a+.74)*cos(b)**2+.044*sin(a*5-.2)*cos(b)**2
            return (x*s-.144*y,y*s,z+.045*sin(y*4.3+x*2.4)+.018*cos(9*x+3*y)+.01*sin(18*x+9*y))
        parts[5].balloon((-.653,-.04,.193),(.839,.797,.335),lambda u,v:mix('1476b5','88d5fc',.25+.53*v+.096*sin(5*u*tau)),64,30,.8,.15,warp)
        for i in range(32):
            x,y=rn(-.55,.51),rn(-.56,.52)
            z=.198+.335*sqrt(max(.08,1-(x/.85)**2-(y/.82)**2))+.04*sin(y*4.3+x*2.4)
            vesicle(parts[5],(x-.653,y-.04,z),rn(.007,.026),'c6ecff')
        for origin,angle,size in [((-1.29,-.952,.263),-.36,1),((-.21,1.097,.27),.25,.979),((1.764,.052,.283),1.27,1.095),((-.38,-1.152,.26),.172,.773),((-1.764,-.277,.291),1.85,.82)]:
            chloroplast(parts[6],origin,angle,size)
        for origin,angle,size in [((1.194,-.765,.289),.385,1.24),((-1.59,.584,.257),.849,1.065),((.736,1.246,.221),.26,.696)]:
            mito(parts[2],origin,angle,size)
        golgi(parts[8],(.475,-1.114,.304),-.27,.864)
        state=R.getstate()
        free_ribosomes(parts[9],1.011,-1.192,.87)
        R.setstate(state)
    else:
        for origin,angle,size in [((1.416,.41,.232),1.13,1.093),((-1.37,-.624,.292),-.97,1.108),((.05,-1.184,.281),.16,1.06),((-1.34,.647,.264),1.07,1.112),((.627,1.153,.29),-.43,.774)]:
            mito(parts[2],origin,angle,size)
        golgi(parts[5],(.927,-.807,.285),.476,1.15)
        for i in range(13):
            a=i*tau/13.;r=rn(1.18,1.46)
            vesicle(parts[3],(r*cos(a),r*.78*sin(a),.241),rn(.061,.114),R.choice(['5cccd7','ef86b7','ab71da','dcb94b']))
        free_ribosomes(parts[6],1.11,-.063)
    fill(parts,animal);paint(scene,parts)
    assert 'FINISHED' in bpy.ops.export_scene.gltf(filepath=str(OUT/(name+'.glb')),export_format='GLB',use_active_scene=True,export_yup=True,export_animations=False,export_cameras=False,export_lights=False,export_materials='EXPORT',export_vertex_color='ACTIVE',export_normals=True,export_texcoords=False)
    return scene
if __name__=='__main__':
    plant=build(False);animal=build(True)
    bpy.context.window.scene=plant
    for scene in list(bpy.data.scenes):
        if not len(scene.objects):bpy.data.scenes.remove(scene)
    for area in bpy.context.screen.areas:
        if area.type=='VIEW_3D':
            area.spaces.active.shading.color_type='VERTEX'
            area.spaces.active.region_3d.view_distance=6
    assert 'FINISHED' in bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'CellSections.blend'),compress=True)
