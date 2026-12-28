# A colour-coded teaching model. In anterior view, the subject's right is on
# screen left. Each atrium, ventricle and major vessel has its own hit geometry.
# Build from the studio using blender -b --factory-startup -P life/cardiac.py
if __name__ == '__main__':
    from pathlib import Path
    helpers=Path(__file__).with_name('assets.py')
    source=helpers.read_text().split("if __name__=='__main__':")[0]
    exec(compile(source,str(helpers),'exec'))

def vessel(name,path,r,col,parent,end=1.,rim='ff9b8b',dark='8e2637',sides=26,steps=7):
    # Transport a parallel frame along the centreline. Close the free end with
    # a rounded, hollow cuff rather than the solid disk of a capped cylinder.
    points=catmull(path,steps)
    verts=[];a=V((0,0,1));N=sides
    for i,p in enumerate(points):
        tangent=(points[min(i+1,len(points)-1)]-points[max(i-1,0)]).normalized()
        if abs(a.dot(tangent))>.99:a=V((1,0,0))
        a=(a-tangent*a.dot(tangent)).normalized()
        b=tangent.cross(a).normalized()
        f=i/(len(points)-1)
        width=r*(1+f*(end-1))*(1+.027*sin(pi*f*3))
        for j in range(N):
            angle=tau*j/N
            verts.append(p+width*(a*cos(angle)+b*sin(angle)))
    v=len(points)-1
    for off,w in [(0.034,1.013),(.064,.975),(.064,.804),(.031,.775),(-.32,.755),(-.76,.72),(-1.12,.628),(-1.16,.001)]:
        for j in range(N):
            ang=tau*j/N
            verts.append(p+tangent*off*width+w*width*(a*cos(ang)+b*sin(ang)))
    d=mesh(name,verts,quadrows(N,v+8,False,True),(col,.352,.025))
    d.materials.append(mat(rim));d.materials.append(mat(dark))
    for f in d.polygons:
        i=f.index//N
        if i>=v:f.material_index=1 if i<v+4 else 2
    return obj(name,d,parent=parent)

def heart():
    start('heart')
    base=groupObj('Cardiac')
    parts=[groupObj('Chamber'+str(s),parent=base) for s in [-1,1]]
    # Long axis tilts towards the left apex. The two semicircular surface
    # patches share a boundary and retain independent colour and hit testing.
    outer=[(-1.508,.016,.018),(-1.462,.222,.135),(-1.298,.468,.312),(-1.01,.72,.493),
           (-.59,.959,.636),(-.232,1.034,.654),(-.024,1.025,.621),(.107,.942,.522),
           (.183,.795,.399),(.247,.472,.295),(.28,.015,.016)]
    centre=[(.59,.031,-.55),(.542,.018,-.47),(.429,-.035,-.376),(.278,-.013,-.262),
            (.083,.012,-.166),(.003,.021,-.018),(-.043,.031,.098),(-.06,.012,.14),
            (-.069,0,.167),(-.047,0,.132),(-.018,0,.088)]
    rings=catmull(outer,6);offsets=catmull(centre,6)
    def cardiac(t,angle,lift=0):
        idx=min(len(rings)-1.0001,max(0,t*(len(rings)-1)))
        j=int(idx);u=idx-j
        y,w,d=rings[j].lerp(rings[j+1],u);x,z,bias=offsets[j].lerp(offsets[j+1],u)
        an=angle+bias
        v=1-.041*exp(-(cos(angle)/.094)**2)+.006*cos(8*an+2.2*t)*sin(3*t)
        return V((x+(w*v+lift)*cos(an),y+.049*w*cos(an+.3),(d*v+lift)*sin(an)+z))
    for i in range(2):
        n=54;m=len(rings)-1
        v=[cardiac(j/m,pi/2-i*pi+pi*x/n) for j in range(m+1) for x in range(n+1)]
        d=mesh('Ventricle',v,quadrows(n+1,m,True),('546cbb' if i==0 else 'dc4d57',.42,.012))
        obj('Ventricle',d,parent=parts[i])
        s=i*2-1
        ball('Atrium',(.573*s,.385,-.04),(.504,.496,.49),'7088ca' if i==0 else 'eb7478',(.12,.04,s*.22),par=parts[i],n=48,m=29,e=.94)
        # Atrial appendages around the outflow tracts
        ball('AtriumAppendage',(.695*s,.47,.216),(.294,.241,.265),'728ad2' if i==0 else 'ef7774',(.15,.19,s*.21),par=parts[i],n=24,m=16)
    # Conduits carry the colour of the blood, not the direction of travel.
    def ven(name,path,r,end=1.):
        vessel(name,path,r,'3473bb',base,end,'91c8f1','204777')
    def art(name,path,r,end=1.):
        vessel(name,path,r,'d23748',base,end)
    art('Aorta',[(.319,-.098,.196),(.176,.492,.319),(.111,.972,.165),(.231,1.251,.066),(.539,1.305,-.066),(.79,1.086,-.223),(.849,.61,-.387),(.884,-.97,-.585)],.203,.752)
    for j in range(3):
        x=.187+j*.185;y=1.17+sin(j*1.74)*.084;z=.092-j*.078
        art('AortaBranch',[(x,y,z),(x+.051*(j-1),y+.286,z-.014),(x+.123*(j-1),1.694-.031*j,z+.039)],.078 if j else .09,.825)
    ven('VenaCava',[(-.734,.34,-.143),(-.854,.844,-.137),(-.851,1.37,-.1),(-.897,1.483,-.041)],.178,.887)
    ven('VenaCavaLower',[(-.623,.374,-.193),(-.691,-.025,-.398),(-.711,-.59,-.483),(-.824,-1.071,-.511)],.169,.916)
    ven('PulmonaryTrunk',[(-.313,-.131,.44),(-.263,.188,.52),(-.12,.56,.59),(.096,.854,.469),(.157,1.013,.236)],.169,.91)
    for s in [-1,1]:
        ven('PulmonaryArteries',[(.143,.978,.292),(.644*s,1.043,.259*s-.08),(1.023*s,1.073,-.022),(1.364*s,1.148,.061)],.141,.82)
        for j in range(2):
            art('PulmonaryVein',[(.61,.414,-.268),(.16+.62*s,.46-j*.19,-.416),(.965*s,.6-j*.245,-.331),(1.318*s,.712-j*.231,-.149)],.093,.896)
    # A pair of branching coronary networks follows the 3D surface on both
    # the front and the back. Keep them outside the circulation hit targets.
    def surface(points,r,col,taper=.3,elev=.009):
        path=[cardiac(t,a,elev) for t,a in points]
        tube('Coronary',path,r,col,n=9,steps=3,par=base,taper=taper)
    for face in [1,-1]:
        def curve(t,dir=1):
            return face*pi*.50+dir*.036+.031*sin(7*t+.3)*face
        for side in [-1,1]:
            segment=[(.719,face*pi*.5+side*a) for a in [.024,.16,.39,.58,.789,.93,1.1,1.31,1.526]]
            surface(segment,.056,'f7b185',.55,.011)
            surface([(.718-.023*sin(x*5),y) for x,y in segment],.031,'c42d46',.58,.053)
            for j in range(3):
                src=.31+j*.409
                seq=[(.718-k*.048,face*pi*.5+side*(src+.027*k+.045*sin(j*3+k*.73))) for k in range(8-j)]
                surface(seq,.021,'c3354d' if j!=1 else '36559f',.29,.012)
                surface([(seq[k][0],seq[k][1]+side*.081*(k-2)) for k in range(2,len(seq))],.011,'da5462',.29)
        points=[(.738-i*.043,curve(.738-i*.043)) for i in range(16)]
        surface(points,.049,'f7b37d',.42,.02)
        surface(points,.031,'ce2641',.32,.051)
        surface([(t,a-.079) for t,a in points],.023,'284f99',.45,.029)
        for j in range(5):
            t0=.64-j*.102
            for s in [-1,1]:
                seq=[(t0-i*(.021+j*.0025),curve(t0-i*.031)+s*(i*.078+.034*sin(i+j))) for i in range(7)]
                surface(seq,.017 if j<2 else .013,'c73245' if s==1 else '2b57a6',.27,.013)
                surface([(t-.021*(k-1),a-.027*s*k) for k,(t,a) in enumerate(seq[2:])],.0088,'cd4157' if s==1 else '3c67b9',.21)
        for k in range(7):
            # Thin distal branches skirt the thicker coronary surface vessels.
            a0=face*pi*.5+(-1)**k*(.334+.188*(k%4))
            for j in range(2):
                t=.679-.079*k
                path=[(t-.031*h,a0+.15*sin(k*2+h*.45)+.024*j*h+.035*sin(h*3.29+k)) for h in range(6)]
                surface(path,.011 if j==0 else .0085,'ea8690' if k%3 else '5178a9',.21,.015)
    save()

if __name__=='__main__':
    heart()
    empty=bpy.data.scenes.get('Scene')
    if empty and not empty.objects:bpy.data.scenes.remove(empty)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BASE,'Cardiac.blend'),compress=True)
