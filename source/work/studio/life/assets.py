# Blender 5.x • Biology / Physical geography models
# Designed y-up, +z toward camera. Positions transformed on construction.
import bpy, math, os, sys, random, json
from math import sin,cos,tan,sqrt,pi,atan2,exp
from mathutils import Vector as V, Euler
BASE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(BASE,'..','edition'))
from occlude import bake_assembly
random.seed(147)
tau=2*pi
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
def srgb(x):
    x=x/255.; return x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4
def color(h): return tuple(srgb(int(h[i:i+2],16)) for i in (0,2,4))+(1.,)
def mat(key):
    name=key if type(key)==str else key[0]+'_'+str(key[1])
    m=bpy.data.materials.get(name)
    if m:return m
    hex,rough,metal=(key,.38,0.) if type(key)==str else key
    m=bpy.data.materials.new(name=name);m.use_nodes=True
    m.diffuse_color=color(hex);m.roughness=rough;m.metallic=metal
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=color(hex)
    bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
    return m
def conv(v):return (v[0],-v[2],v[1])
def start(key):
    global scene,cache,group,parts
    scene=bpy.data.scenes.new(key)
    bpy.context.window.scene=scene
    cache={};group='main';parts={}
def mesh(name,v,f,c,smooth=True,uv=None):
    d=bpy.data.meshes.new(name)
    d.from_pydata([conv(p) for p in v],[],f);d.materials.append(mat(c))
    d.update()
    if smooth:d.polygons.foreach_set('use_smooth',[True]*len(f))
    if uv:
        tex=d.uv_layers.new(name='UVMap')
        for loop in d.loops:tex.data[loop.index].uv=uv[loop.vertex_index]
    return d
def obj(name,data,center=(0,0,0),size=(1,1,1),rot=(0,0,0),parent=None):
    o=bpy.data.objects.new(name,data);scene.collection.objects.link(o)
    o.location=conv(center)
    if type(size) in (int,float):size=(size,)*3
    o.scale=(size[0],size[2],size[1])
    if rot!=(0,0,0):
        q=Euler(rot,'XYZ').to_quaternion()
        o.rotation_mode='QUATERNION';o.rotation_quaternion=(q.w,q.x,-q.z,q.y)
    if parent:o.parent=parent
    return o
def groupObj(name,center=(0,0,0),rot=(0,0,0),size=1,parent=None):return obj(name,None,center,size,rot,parent)
def quadrows(n,m,flip=False,close=False):
    f=[]
    for j in range(m):
        for i in range(n if close else n-1):
            a=j*n+i;b=j*n+(i+1)%n
            f.append((a,b,b+n,a+n) if not flip else (a,a+n,b+n,b))
    return f
def power(x,n):return math.copysign(abs(x)**n,x)
def ball(key,center,r,c,rot=(0,0,0),par=None,n=12,m=8,e=1,earth=False):
    idx=(c,n,m,e,earth)
    if idx not in cache:
        v=[];uv=[]
        for j in range(m+1):
            b=(j/m-.5)*pi
            for i in range(n+int(earth)):
                a=(i/n-.5)*tau
                x=power(sin(a),e)*power(cos(b),e)
                y=power(sin(b),e)
                z=power(cos(a),e)*power(cos(b),e)
                v.append((x,y,z));uv.append((i/n,j/m))
        faces=quadrows(n+int(earth),m,False,not earth)
        d=mesh(key,v,faces,c,True,uv if earth else None)
        cache[idx]=d
        if earth:
            ma=d.materials[0];tex=ma.node_tree.nodes.new('ShaderNodeTexImage')
            tex.image=bpy.data.images.load(os.path.join(BASE,'ne-earth.jpg'));tex.image.pack()
            ma.node_tree.links.new(tex.outputs['Color'],ma.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    return obj(key,cache[idx],center,r,rot,par)
def catmull(pts,steps=4):
    p=list(map(V,pts));p=[p[0]]+p+[p[-1]]
    out=[]
    for a,b,c,d in zip(p,p[1:],p[2:],p[3:]):
        for i in range(steps):
            t=i/steps;out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
    return out+[p[-2]]
def tube(key,pts,r,c,steps=3,n=7,par=None,taper=1):
    p=catmull(pts,steps) if steps>1 else list(map(V,pts))
    v=[];ref=V((0,0,1))
    for i,a in enumerate(p):
        t=(p[min(i+1,len(p)-1)]-p[max(i-1,0)]).normalized()
        if abs(ref.dot(t))>.97:ref=V((1,0,0)) if abs(t.x)<.97 else V((0,1,0))
        x=t.cross(ref).normalized();y=t.cross(x).normalized();ref=-y
        rad=r*(1+(taper-1)*i/(len(p)-1))
        for j in range(n):v.append(a+(x*cos(j*tau/n)+y*sin(j*tau/n))*rad)
    f=quadrows(n,len(p)-1,False,True)
    f.extend([tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))])
    return obj(key,mesh(key,v,f,c),parent=par)
def disk(key,center,r,h,c,par=None,n=18):
    return ball(key,center,(r,r,h),c,par=par,n=n,m=8,e=.28)
def shell(key,profiles,c,n=40,e=.55,par=None):
    v=[]
    for z,x,y in profiles:
        for k in range(n):
            a=k*tau/n
            f=1+(.052*cos(6*a+.34)+.038*sin(3*a)-.023*cos(4*a))*(.34 if e>.8 else 1.)
            v.append((power(cos(a),e)*x*f,power(sin(a),e)*y*f,z+(.015 if e>.8 else .048)*cos(a*6+.81)))
    f=quadrows(n,len(profiles)-1,False,True)
    return obj(key,mesh(key,v,f,c),parent=par)
def save():
    if scene.name not in {'earth','plant','animal'}:
        bake_assembly(scene.objects,contrast=.777 if scene.name in ('airway','heart','bloom','tract','nerve','pore','scope','renal') else .631,samples=46)
    path=os.path.join(BASE,scene.name+'.glb')
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_active_scene=True,export_yup=True,export_animations=False,export_texcoords=True,export_cameras=False,export_lights=False,export_materials='EXPORT',export_image_format='AUTO',export_vertex_color='ACTIVE')
    print('GLB',scene.name,os.path.getsize(path),len(scene.objects),flush=True)
def globe():
    start('earth')
    ball('World',(0,0,0),1.55,'ffffff',n=64,m=36,earth=True)
    save()

def cell(animal=False):
    start('animal' if animal else 'plant')
    group=[groupObj(('a' if animal else 'p')+'Part'+str(i)) for i in range(7)]
    nucleus,membrane,mito,plasma,g4,g5,g6=group
    e=.9 if animal else .47
    if not animal:
        shell('perimeter',[(-.94,.01,.01),(-.91,1.66,1.08),(-.83,1.90,1.23),(-.68,2,1.35),(.17,2,1.35),(.25,1.99,1.34),(.30,1.93,1.28),(.27,1.86,1.21),(.20,1.84,1.19),(-.22,1.84,1.19)],'68b565',e=e,par=g4)
        shell('perimeter_lip',[(.296,1.96,1.31),(.32,1.93,1.28),(.315,1.88,1.23),(.284,1.86,1.21)],'b5e782',e=e,par=g4)
        shell('lipid_membrane',[(-.37,1.84,1.19),(.16,1.84,1.19),(.26,1.84,1.19),(.285,1.78,1.13),(.235,1.75,1.10),(-.37,1.75,1.10)],'278968',e=e,par=membrane)
        shell('cellular_interior',[(-.81,.01,.01),(-.69,1.47,.93),(-.3,1.72,1.09),(.06,1.78,1.13),(.15,1.70,1.06),(.175,.61,.4),(.182,.01,.01)],'58b392',e=e,par=plasma)
        ball('tonoplast',(.384,.03,.19),(.94,.655,.24),'3fa886',n=32,m=18,e=.75,par=g5)
        ball('sap',(.396,.03,.25),(.905,.62,.259),'73d6ad',n=32,m=18,e=.72,par=g5)
        for i in range(6):
            ball('smallbubble',(.84+.12*cos(i*3),.15-.09*i,.46-.016*(i%2)),.018+.012*(i%3),'cbf7ed',par=g5,n=8,m=6)
        x,y=-1.10,-.025
    else:
        shell('lipid_membrane',[(-1.05,.01,.01),(-1.01,.62,.6),(-.9,1.16,1.0),(-.62,1.52,1.32),(-.26,1.72,1.46),(.16,1.8,1.53),(.24,1.78,1.51),(.28,1.72,1.45),(.22,1.66,1.39),(.0,1.64,1.37)],'099eaf',e=e,par=membrane)
        shell('cellular_interior',[(-.95,.01,.01),(-.85,.98,.85),(-.6,1.43,1.23),(-.25,1.63,1.39),(.05,1.7,1.43),(.15,1.65,1.38),(.168,.01,.01)],'a6dde0',e=e,par=plasma)
        x,y=-.33,.12
    nr=.335 if not animal else .52
    local=groupObj('NuclearCenter',(x,y,.255),size=nr, parent=nucleus)
    ball('nuclear_envelope',(0,0,0),(1,1,.91),'7140b7',par=local,n=28,m=18)
    ball('nucleoplasm',(0,0,.425),(.865,.865,.54),'996dd2',par=local,n=24,m=16)
    ball('nucleolus',(.14,.11,.86),(.367,.367,.22),'4e198a',par=local,n=18,m=12)
    for i in range(16):
        a=i*pi/8;ball('pore',(.87*cos(a),.87*sin(a),.45),.064,'e4c9ff',n=7,m=5,par=local)
    for i in range(3):
        pts=[(.635*cos(.3+i*2+j*.18)+.08*sin(j*1.5),.62*sin(.3+i*2+j*.18)+.1*cos(j*1.24),.84) for j in range(9)]
        tube('chromatin',pts,.031,'9160bb',steps=2,n=5,par=local)
    for i,(cx,cy,a) in enumerate([(-1.0,-.75,-.21),(.34,-.85,.2),(.63,.88,-.3),(-.67,.79,.34)] if animal else [(-.11,.885,.14),(-1.48,-.625,-.89),(1.516,.15,1.35),(-.56,-.88,-.14)]):
        part=groupObj('MitoCenter',(cx,cy,.27),(0,0,a),size=1 if animal else .92,parent=mito)
        ball('outer', (0,0,0),(.331,.163,.12),'e96131',n=18,m=10,par=part)
        ball('inner', (0,0,.057),(.305,.13,.09),'ffb442',n=16,m=8,par=part)
        tube('cristae',[(j*.05,.066*sin(j*1.88),.15-.047*(j/5)**2) for j in range(-5,6)],.017,'c64c1f',steps=2,n=6,par=part)
    if not animal:
        for cx,cy,a in [(-1.29,.72,-.49),(.81,.899,-.13),(1.197,-.808,.37),(.264,-.89,.12)]:
            part=groupObj('Plastid',(cx,cy,.264),(0,0,a),parent=g6)
            ball('envelope',(0,0,.01),(.39,.20,.137),'198042',n=20,m=10,par=part)
            ball('stroma',(0,0,.066),(.352,.169,.085),'469a21',n=16,m=10,par=part)
            for j in [-1,0,1]:
                for v in range(-2,3):
                    ball('thylakoid',(.182*j,.043*v,.18-.024*j*j+.012*v),(.07,.021,.051),('b8e537' if v==2 else '8ed91a'),par=part,n=10,m=6)
    else:
        for i in range(5):
            rad=.614+i*.077
            tube('rough_er',[(x+rad*cos(-2.15+j*.197),y+rad*sin(-2.15+j*.197),.31+.04*cos(j*2)+.03*i) for j in range(13)],.043,'4a72c0' if i%2 else '6b9deb',steps=2,n=6,par=g4)
        for i in range(5):
            tube('golgi',[(.72+j*.073,.02+i*.083+.14*(j/4)**2,.31+.038*i) for j in range(-4,5)],.048,'da8144' if i%2 else 'f3a64c',steps=2,n=6,par=g5)
            ball('vesicle',(1.1+.036*(i%2),i*.089+.1,.3),.051,'ffa759',par=g5,n=8,m=5)
        for i in range(29):
            cx=-1.17+.35*sin(i*2.9);cy=.044+.37*cos(i*1.84)
            ball('ribosome',(cx,cy,.24+.05*sin(i)),.034,'774078',par=g6,n=8,m=5)
    if not animal:
        for i in range(4):
            rad=.422+i*.079
            tube('sheet_er',[(x+.875*rad*cos(-1.53+j*.165),y+rad*sin(-1.53+j*.165),.255+.036*cos(j*1.33)+.024*i) for j in range(19)],.040,'4d72ca' if i%2 else '567ed1',steps=2,n=8,par=plasma)
            tube('sheet_er',[(x+.93*rad*cos(2.15+j*.17),y+.86*rad*sin(2.15+j*.17),.26+.018*sin(j*1.56)+.018*i) for j in range(11)],.038,'3576c4' if i%2 else '5d8eed',steps=2,n=8,par=plasma)
            for j in range(2,18,3):
                a=-1.53+j*.165
                ball('ribosome',(x+.875*rad*cos(a),y+rad*sin(a),.292+.036*cos(j*1.33)+.024*i),.017,'f6909f',par=plasma,n=8,m=5)
        for i in range(4):
            tube('golgi',[(x+j*.056,-.955+i*.067+.073*(j/4)**2,.30+.026*i) for j in range(-4,5)],.035,'a66bcc' if i%2 else 'bc7fda',steps=2,n=6,par=plasma)
    rng=random.Random(4654)
    for j in range(155):
        ax=(rng.random()-.5)*3.35;ay=(rng.random()-.5)*2.28;sz=.013+rng.random()**2*.052
        if animal and (ax/1.56)**2+(ay/1.26)**2>1:continue
        if not animal and ((ax-.34)/.965)**2+(ay/.652)**2<1.02:continue
        if (ax-x)**2+(ay-y)**2<nr**2:continue
        ball('granule',(ax,ay,.21+sz*.55),sz,['a8fadd','43aca2','c790b2','86d49b'][j%4],par=plasma,n=8,m=6)
    save()
def writefile():
    empty=bpy.data.scenes.get('Scene')
    if empty and len(empty.objects)==0:bpy.data.scenes.remove(empty)
    bpy.context.window.scene=bpy.data.scenes.get('plant') or bpy.data.scenes[0]
    # Preserve the globe texture without storing the creator's home path.
    image=bpy.data.images.get('ne-earth.jpg')
    if image and image.packed_file:
        data=image.packed_file.data
        image.unpack(method='REMOVE')
        image.filepath_raw='//ne-earth.jpg'
        image.pack(data=data,data_len=len(data))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'LifeAtlas.blend'),relative_remap=False,compress=True)
if __name__=='__main__':
    # Current cell and heart assets have their own generators, sections.py and cardiac.py.
    subset=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    if subset:
        for section in ['flora','terrain','other']:
            code=os.path.join(BASE,section+'.py')
            exec(compile(open(code).read(),code,'exec'))
        for name in subset:
            assert name in ('globe','flower','seed','stoma','dna','airway','nerve','valley','square','litho','weather','digestion','kidney','microscope')
            globals()[name]()
    else:globe()
    for section in ['flora','terrain','other']:
        code=os.path.join(BASE,section+'.py')
        if not subset and os.path.exists(code):
            exec(compile(open(code).read(),code,'exec'));globals()[section]()
    if not subset:writefile()

