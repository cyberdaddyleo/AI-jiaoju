"""Six small relief sculptures for the clickable grassland food web.
Every trophic node is a separately named object. Atlas coordinates are as in
sections.py, with +Y up in the teaching view and +Z facing the pupil.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sections import bpy, V, OUT, Obj, paint, color, mix, rn, tau, pi, sin, cos, sqrt
def ell(o,pos,r,c,a=0,e=1,n=16,m=10):
    o.balloon(pos,r,c,n,m,e,a)
def curve(o,points,r,col,n=7,steps=5):
    p=list(map(V,points))
    out=[]
    for i in range(len(p)-1):
        a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,len(p)-1)]
        for k in range(steps):
            u=k/steps
            out.append(b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(-a+3*b-3*c+d))))
    o.trace(out+[p[-1]],r,col,n)
def eye(o,x,y,z,r,iris='543725',a=0):
    ell(o,(x,y,z),(r,r*.99,r*.59),iris,a,n=16)
    ell(o,(x+r*.12,y+.012*r,z+r*.368),(r*.735,r*.78,r*.34),'181b27',a)
    ell(o,(x-.18*r,y+.316*r,z+r*.66),r*.209,'ffffff',n=10,m=6)
def grass(o):
    ell(o,(0,-.552,-.044),(.798,.19,.547),'725136',e=.86,n=23)
    ell(o,(0,-.473,0),(.775,.099,.54),'79ac34',n=25)
    for i in range(28):
        a=i*2.3999;x=.615*cos(a)*rn(.57,1);z=.433*sin(a)*rn(.61,1)
        col=rn(.02,1);r=rn(.062,.13)
        ell(o,(x,-.429,z),(r,.049,r*.733),mix('b5d94b','439039',col),n=7,m=5)
    for i in range(37):
        a=i*2.39996;d=.7*sqrt(i/37);ca,sa=cos(a),sin(a)
        x=d*.699*ca;z=d*.473*sa
        h=rn(.646,1.29)-.48*d;lean=.24+.428*d;w=rn(.052,.086)
        b=rn(.1,1.)
        def blade(u,t):
            spread=w*sin(pi*(t*.9+.1))**.69
            bend=lean*(.29*t+.71*t*t)+.012*sin(t*tau)
            s=spread*cos(u*tau)
            turn=.011*sin(u*tau)*sin(pi*t)
            return (x+ca*(bend+turn)+sa*s,h*(t+.12*sin(pi*t))-.407,z+sa*(bend+turn)-ca*s)
        def tint(u,t):return mix('24692b','c9eb39',min(1,.05+.45*b*t+.225*t+.13*abs(sin(u*tau))))
        o.grid(6,8,blade,tint,flip=True)
    for x,y in ((.18,.9),(-.4,.61),(.44,.723)):
        curve(o,[(0,-.4,.06),(x*.66,.13,.025),(x,y,.02)],.014,'609122')
        ell(o,(x,y,0),(.049,.16,.05),'cfa236',-.27)
def hopper(o):
    # A short pair of antennae, leathery wing cases and the enlarged hind legs.
    leaf='789c1c'
    ell(o,(-.122,.064,.015),(.625,.177,.182),'739a2a',.151)
    for s in [-1,1]:
        z=s*.156
        ell(o,(-.157,.117,z),(.529,.119,.072),lambda u,v:mix('527426','bad944',v),.21,n=21)
        curve(o,[(-.651,.031,z*1.24),(-.25,.129,z*1.45),(.232,.222,z*1.25)],.013,'bdd129')
        for x in [-.32,-.19,-.06,.07]:
            curve(o,[(x,.161+x*.203,z*1.34),(x+.066,.051+x*.25,z*1.39)],.009,'699430')
        for x in [.111,.336]:
            curve(o,[(x,.065,z),(x+.158,-.148,z*1.66),(x+.102,-.403,z*1.81),(x+.235,-.421,z*1.93)],lambda t:.032-.016*t,'58752c')
        ell(o,(-.151,.104,z*1.67),(.366,.078,.068),'91b526',-.86)
        knee=(-.374,.378,z*1.84)
        ell(o,knee,.058,'cc9130')
        curve(o,[knee,(-.487,.08,z*2.1),(-.63,-.38,z*2.4),(-.467,-.431,z*2.7)],lambda t:.036-.019*t,'648d24',9)
    ell(o,(.264,.178,0),(.231,.202,.223),leaf,-.12)
    ell(o,(.486,.21,0),(.226,.226,.201),'a2c635',-.2)
    ell(o,(.593,.117,.019),(.113,.101,.163),'eeb64a')
    for s in [-1,1]:
        eye(o,.562,.264,s*.154,.091,'513928')
        curve(o,[(.539,.36,s*.035),(.634,.531,s*.128),(.815,.632,s*.197)],lambda t:.018-.011*t,'6f6521')
        ell(o,(.815,.632,s*.197),.022,'99542e',n=8,m=6)
def frog(o):
    moss='4fa942';pale='f6e691';dark='226b38'
    ell(o,(-.132,-.128,-.047),(.49,.359,.334),moss,.137,n=22)
    ell(o,(.108,-.179,.107),(.354,.262,.268),pale)
    for s in [-1,1]:
        z=s*.235
        ell(o,(-.346,-.204,z),(.337,.177,.151),moss,.423)
        ell(o,(-.364,-.357,z),(.329,.11,.135),'418a36',-.21)
        curve(o,[(.123,-.084,z),(.086,-.247,z*1.38),(.254,-.437,z*1.7)],lambda t:.072-.018*t,moss,10)
        for j in [-1,0,1]:
            dest=(.45-.051*abs(j),-.462,z*1.7+.118*j)
            curve(o,[(.229,-.412,z*1.7),(.322,-.445,z*1.74+.08*j),dest],.026,'aaca36')
            ell(o,dest,(.04,.022,.037),'c8d746',n=8,m=6)
    ell(o,(.238,.138,.044),(.462,.276,.391),lambda u,v:mix('68a634','72c945',v),-.057,n=25,m=16)
    ell(o,(.348,.018,.103),(.338,.133,.325),'f7e59c')
    for s in [-1,1]:
        x=.327+s*.196;z=.24-s*.11
        ell(o,(x,.363,z),(.171,.18,.151),moss)
        ell(o,(x+.025,.39,z+.04),(.144,.135,.132),'eab844')
        eye(o,x+.046,.413,z+.118,.103,'373317')
    curve(o,[(.024,.094,.376),(.248,.056,.45),(.49,.056,.367),(.681,.099,.158)],.012,'386127',7)
    for i in range(6):
        ell(o,(-.569+.07*i,.024+.091*sin(i*.52),.235),(.039,.025,.013),dark,n=9,m=5)
    for x in [.473,.59]:ell(o,(x,.171,.353-(x-.46)*.667),.018,dark,n=8,m=6)
def snake(o):
    # Coiled body with a broad saddle stripe. A pale jaw separates the head
    # from the neck when the relief is used at thumbnail scale.
    path=[]
    for j in range(134):
        t=j/133;a=-1.07+1.67*tau*t;w=.566-.221*t
        path.append((w*cos(a),-.433+.269*t,w*sin(a)*.653))
    for j in range(1,36):
        t=j/35
        path.append(V(path[133]).lerp(V((-.179,.442,.075)),t)+V((.235*sin(t*pi),0,.032*sin(t*pi))))
    def band(u,v):
        base=mix('38682f','93b536',.18+.67*(1+sin(u*tau))*.5)
        return base.lerp(color('426430'),max(0,sin(v*100))**2*.89)
    o.trace(path,lambda t:min(.156,.022+.58*t)-.063*max(0,t-.64),band,16)
    ell(o,(-.248,.444,.102),(.318,.142,.211),'749937',-.045,n=25,m=13)
    ell(o,(-.283,.38,.119),(.281,.072,.184),'f1cf76',-.042)
    eye(o,-.326,.509,.265,.084,'cd8625')
    curve(o,[(-.514,.406,.146),(-.612,.384,.17),(-.704,.36,.178)],.013,'b82134')
    for s in [-1,1]:curve(o,[(-.662,.376,.174),(-.78,.356+s*.049,.194)],lambda t:.013-.01*t,'d72941')
    ell(o,(-.515,.47,.188),.019,'41572a',n=9,m=6)
def rabbit(o):
    fawn='ce935b';frost='fff4de'
    ell(o,(-.62,-.136,.06),(.179,.177,.164),frost)
    ell(o,(-.108,-.083,-.019),(.53,.379,.344),lambda u,v:mix('a66844','dfa96d',.22+.67*v),.302,n=26,m=16)
    ell(o,(.119,-.132,.097),(.27,.277,.237),frost)
    for s in [-1,1]:
        z=s*.21
        ell(o,(-.281,-.221,z),(.29,.223,.131),fawn,.66)
        ell(o,(-.143,-.401,z),(.263,.101,.111),'f1c492',-.021)
        ell(o,(.247,-.254,z),(.112,.21,.092),'e4b379',.221)
        ell(o,(.336,-.416,z),(.148,.078,.101),'fde5c4')
        a=.24+s*.172
        ell(o,(.244-.23*s*.31,.639,z*.617),(.115,.386,.074),fawn,a,n=20)
        ell(o,(.256-.23*s*.31,.661,z*.617+.031),(.067,.303,.056),'ef9790',a,n=16)
    ell(o,(.304,.247,.068),(.329,.291,.296),lambda u,v:mix('b3744b','edbf8c',v),-.099,n=26,m=16)
    for x,y,z in ((.337,.318,.328),(.577,.312,.107)):eye(o,x,y,z,.071)
    ell(o,(.477,.158,.235),(.139,.111,.116),frost)
    ell(o,(.587,.158,.125),(.089,.102,.117),frost)
    ell(o,(.589,.211,.251),(.049,.037,.044),'ac5c56')
    for i in range(3):curve(o,[(.509,.166,.333),(.708,.188-.045*i,.425),(.808,.18-.061*i,.495)],lambda t:.005-.004*t,'947963',5)
def hawk(o):
    chocolate='54321f';toffee='996334';chest='eacb9f'
    for s in (-1,1):
        # Splayed primary feathers along the silhouette.
        for j in range(7):
            a=.284+.063*j
            x=s*(.578+.073*j);y=.152+.055*j;z=-.169+.044*j
            ell(o,(x,y,z),(.365-.012*j,.078,.084),['603c28','795137','4a3021'][j%3],s*a,n=16)
        ell(o,(s*.498,.266,.007),(.554,.152,.168),chocolate,s*.498,n=18)
        for j in range(5):
            x=.228+j*.129
            ell(o,(s*x,.151+j*.054,.12),(.19-j*.008,.057,.062),toffee,s*.56)
        for j in range(4):
            ell(o,(s*(.071+j*.054),-.411+j*.017,-.174),(.075,.278,.101),chocolate,s*.358)
        curve(o,[(s*.093,-.21,.129),(s*.143,-.347,.18),(s*.207,-.41,.245)],.037,'e9972b')
        for j in range(2):
            curve(o,[(s*.172,-.351,.19),(s*(.209-.046*j),-.399,.255),(s*(.222-.05*j),-.456,.333)],lambda t:.021-.017*t,'f7b331')
    ell(o,(0,0,0),(.243,.404,.26),toffee,.106,n=21)
    ell(o,(-.012,-.014,.083),(.203,.256,.201),chest)
    ell(o,(-.032,.272,.19),(.236,.246,.226),'fcf2d8',.134,n=22,m=14)
    for s in [-1,1]:
        x=-.057+.123*s
        eye(o,x,.311,.353,.051,'8f591f',s*.2)
        ell(o,(x,.361,.387),(.103,.023,.014),'dbcaa0',s*.29)
    curve(o,[(-.056,.261,.361),(-.083,.234,.48),(-.107,.214,.513),(-.111,.145,.521)],lambda t:.087-.076*t,'f5a524',12)

def build():
    scene=bpy.context.scene;scene.name='Meadow · 食物网'
    animals=[grass,hopper,frog,snake,rabbit,hawk]
    parts=[]
    for j,sculpt in enumerate(animals):
        o=Obj('node'+str(j));sculpt(o)
        # Give each mesh its own neutral origin in the exported rig.
        x=(j%3-1)*3.2;y=.995-2.14*(j//3)
        o.v=[(u+x,v,w+y) for u,v,w in o.v];parts.append(o)
    paint(scene,parts)
    for i,o in enumerate(scene.objects):
        shift=V(((i%3-1)*3.2,0,.995-2.14*(i//3)))
        for v in o.data.vertices:v.co-=shift
        o.location=shift;o.data.update()
    for a in bpy.context.screen.areas:
        if a.type=='VIEW_3D':
            a.spaces.active.shading.color_type='VERTEX'
            a.spaces.active.region_3d.view_distance=7
    assert 'FINISHED' in bpy.ops.export_scene.gltf(filepath=str(OUT/'meadow.glb'),export_format='GLB',use_active_scene=True,export_yup=True,export_animations=False,export_cameras=False,export_lights=False,export_materials='EXPORT',export_vertex_color='ACTIVE',export_normals=True,export_texcoords=False)
    assert 'FINISHED' in bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'Meadow.blend'),compress=True)
if __name__=='__main__':build()
