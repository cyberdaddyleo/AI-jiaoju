def petal(k,xyz,rot,scale,col,par=None):
    def pt(t,u):
        w=(.01+sin(t*pi)**.72)*(.68+.41*t)
        return (u*w*scale[0],t*scale[1],(.12*sin(pi*t)+.11*u*u*w-.12*t*t*t)*scale[2])
    v=[pt(t/14,(u-5)/5) for t in range(15) for u in range(11)]
    f=quadrows(11,14)
    return obj(k,mesh(k,v,f,col),xyz,rot=rot,parent=par)
def flower():
    start('bloom')
    bloom=groupObj('Petals')
    tube('FlowerStem',[(.22,-1.78,-.24),(.1,-.9,-.1),(0,0,-.26)],.088,'489430',n=12)
    for i in (-1,1):
        petal('Bract',(0,-1.41,-.27),(.05,.1,-i*1.18),(.32,1.38,1.2),'58a52b')
    for i in range(6):
        a=tau*i/6+.15
        petal('Corolla',(0,0,-.1),(.32,0,a),(.65,1.48,1.4),'fa799a' if i%2 else 'f64e7f',bloom)
        petal('Sepal',(0,0,-.22),(-.02,.2,a+.44),(.31,1.37,1.1),'518e28',bloom)
        for u in [-1,0,1]:
            loc=groupObj('CorollaVeins',(0,0,-.088),rot=(.32,0,a),parent=bloom)
            tube('Vein',[(u*.113*t,t*1.45,.18*sin(t*pi)-.15*t**3) for t in [.12,.4,.68,.89]],.009,'ffbad1',steps=3,n=5,par=loc,taper=.12)
    for i in range(12):
        a=tau*i/12
        path=[(.26*cos(a),.26*sin(a),.16),(.42*cos(a),.42*sin(a),.63),(.68*cos(a),.68*sin(a),.8)]
        tube('Filament',path,.023,'ffe88b',par=bloom)
        ball('Anther',path[-1],(.073,.134,.065),'feaa1b',(0,.18,a),par=bloom)
    ov=groupObj('Ovary')
    ball('OvaryWall',(0,0,.11),(.375,.405,.373),'69ae34',par=ov,n=24,m=14)
    ball('OvarySection',(0,0,.334),(.309,.337,.188),'dde891',par=ov,n=22,m=12)
    tube('Style',[(0,.172,.31),(0,.291,.665),(0,.335,.884)],.086,'a7c734',n=12,par=bloom)
    ball('Stigma',(0,.335,.896),(.149,.113,.077),'e6cd3f',par=bloom,n=14,m=9)
    for i in range(4):
        ball('Ovule'+str(i),(0,0,.50),(.058,.081,.049),'966726',par=ov)
    grains=groupObj('Pollen')
    for i in range(12):
        a=tau*i/12
        ball('Grain',(.123*sin(a),.34+.075*cos(a),.987),.025,'ff9e0a',par=grains,n=8,m=6)
    save()
def seed():
    start('seed')
    pod=groupObj('SeedPod')
    for s in [-1,1]:
        ball('SeedHalf'+str(s),(.17*s,-.72,0),(.318,.45,.29),'efa858',(.2,.08,-s*.56),pod,n=20,m=14)
        ball('Cotyledon',(.17*s,-.65,.11),(.254,.356,.249),'ffdf82',(.2,.08,-s*.56),pod,n=20,m=14)
    root=groupObj('Radicle',(0,-.82,0))
    tube('RootTip',[(0,0,0),(.061,-.28,-.07),(-.068,-.58,.01),(.053,-.9,.04)],.076,'c49451',par=root,taper=.11)
    for i in range(5):
        s=(-1)**i
        tube('RootHair',[(0,-.19-i*.086,0),(.198*s,-.33-i*.084,.037),(.35*s,-.421-i*.08,.022)],.026,'e8c591',par=root,taper=.1)
    for j in range(7):
        u=j*.094+.214
        s=(-1)**j
        path=[(.05*sin(7*t)+s*.88*(t-u),-t,-.047+sin(.3+24*t)*.049) for t in [u,u+.082,u+.212,u+.298]]
        tube('SecondaryRoot',path,.016,'c69563',par=root,taper=.19,n=7)
        for i in range(4):
            x,y,z=catmull(path,4)[i+4]
            tube('Rootlet',[(x,y,z),(x+.034*s,y-.042,z+.031),(x+.079*s,y-.074,z+.09)],.007,'c99356',par=root,taper=.13,n=5,steps=2)
    shoot=groupObj('Shoot',(0,-.61,0))
    tube('Sprout',[(0,0,0),(-.112,.8,.042),(.087,1.61,.02),(.016,1.94,-.08)],.069,'63ab32',n=10,par=shoot,taper=.53)
    for s in [-1,1]:
        a=-s*1.01
        loc=groupObj('Leaf'+str(s),(0,1.24+.15*s,0),size=1,parent=shoot)
        petal('Blade',(0,0,0),(.42,.24*s,a),(.441,1.5,1.58),'41a53b' if s<0 else '70bb27',loc)
        veins=groupObj('LeafVeins',(0,0,.008),rot=(.42,.24*s,a),parent=loc)
        tube('Midrib',[(0,t*1.5,(.12*sin(t*pi)-.118*t**3)*1.58) for t in [0,.3,.5,.82,.98]],.022,'c3e354',par=veins,taper=.1)
        for k in range(1,5):
            for j in [-1,1]:
                t=.127*k
                tube('Branch',[(0,t*1.5,.17*sin(t*pi)),(.18*j,t*1.5+.13,.199*sin(t*pi)),(.309*j,t*1.5+.27,.239*sin(t*pi))],.009,'aade42',par=veins,taper=.1)
    save()
def stoma():
    start('pore')
    # Neighbouring pavement cells use the same warped grid at their borders.
    # A small bevel catches the light on the anticlinal walls.
    R=random.Random(37)
    ball('Epidermis',(0,0,-.181),(1.999,1.409,.213),'558e45',e=.164,m=14,n=32)
    def field(x,y):
        f=min(1,max(0,(1.98-abs(x))*4))*min(1,max(0,(1.388-abs(y))*4))
        wave=.34+.66*f
        return V((x+wave*(.076*sin(10.8*y+2*x)+.022*cos(y*13+x*5.4)+.034*sin(23*y+x)),y+wave*(.058*sin(x*11.5+y*3.7)+.027*sin(x*27-y*5.4)),.064+.017*cos(x*5.47-.2)*sin(4.73*y-1.62)))
    for j in range(-2,3):
        for i in range(-3,4):
            if abs(i)<1 and abs(j)<2:continue
            center=V((i*.558,j*.544,0))
            outer=[];N=52
            for k in range(N):
                a=k*tau/N;dx=power(cos(a),.425);dy=power(sin(a),.425)
                X=center.x+.278*dx;Y=center.y+.271*dy
                if abs(i)==1 and abs(j)<2 and dx*i<.5:
                    f=1-max(0,min(1,abs(Y)/.877))**1.96
                    X+=i*.456*max(0,f)*(.54-.49*dx*i)
                outer.append(field(X,Y))
            c=field(*center.xy)
            if abs(i)==1 and abs(j)<2:c.x+=i*(.173-.088*abs(j))
            v=[]
            for d,z in [(.98,-.116),(1,.015),(.976,.076),(.927,.087),(.86,.067),(.655,.089),(.39,.095),(.03,.105)]:
                for k,o in enumerate(outer):
                    pt=c.lerp(o,d);v.append((pt.x,pt.y,pt.z+z))
            faces=quadrows(N,len(v)//N-1,False,True)
            faces.append(tuple(range(len(v)-N,len(v))))
            data=mesh('Pavement',v,faces,R.choice(['a1c956','abd163','9dc758','93c257','89b550']))
            data.materials.append(mat('c3df7f'));data.materials.append(mat('638e34'))
            for q in range(N):data.polygons[q].material_index=2;data.polygons[2*N+q].material_index=1
            obj('Surrounding',data)
    # One static object for all pavement cells, with shared material slots.
    tiles=[o for o in scene.objects if o.name.startswith('Surrounding')]
    bpy.ops.object.select_all(action='DESELECT')
    for tile in tiles:tile.select_set(True)
    bpy.context.view_layer.objects.active=tiles[0]
    bpy.ops.object.join()
    ball('Cavity',(0,0,.034),(.605,.892,.045),'144f2e',n=32,m=14)
    for j,s in enumerate([-1,1]):
        g=groupObj('Guard'+str(j))
        N=34;M=34;v=[]
        for i in range(M+1):
            a=i*pi/M
            thickness=.224*(.69+.31*sin(a))*(max(.0001,sin(a))**.224)
            for k in range(N):
                b=k*tau/N
                v.append((s*(.332*sin(a)**.72+thickness*cos(b)),.936*cos(a),.205+thickness*.824*sin(b)))
        data=mesh('GuardCell',v,quadrows(N,M,s>0,True),'56ae38')
        data.materials.append(mat('a1d855'));data.materials.append(mat('399738'))
        for a in range(M):
            for k in range(N):
                if 11<=k<=16:data.polygons[a*N+k].material_index=1
                elif 2<=k<=5:data.polygons[a*N+k].material_index=2
        obj('GuardCell',data,parent=g)
        for i in range(8):
            a=.471+2.192*i/7
            x=s*(.332*sin(a)**.72+.018*cos(i*2.23));y=.936*cos(a)
            z=.203+.179*(.69+.31*sin(a))*sin(a)**.224
            if abs(y-.102)<.111:continue
            ball('Chloroplast',(x,y,z),(.064,.08,.047),'1f7c27',(0,.08,s*.35*cos(a)),par=g,n=15,m=9)
            ball('PlastidGlint',(x+s*.022,y+.006,z+.037),(.026,.051,.013),'79bb35',par=g,n=9,m=6)
        ball('GuardNucleus',(.36*s,.097,.375),(.102,.116,.06),'795493',par=g,n=19,m=12)
        ball('Nucleolus',(.344*s,.074,.423),(.041,.038,.025),'b68bd3',par=g,n=12,m=9)
    save()
def dna():
    start('dna')
    def loc(j,i):return (cos(i*.616+pi*j)*.656,i*.192,-sin(i*.616+pi*j)*.656)
    for j in [0,1]:
        pts=[loc(j,i*.5) for i in range(-21,22)]
        tube('Backbone'+str(j),pts,.064,['185fa9','068a83'][j],n=10,steps=2)
        for i in range(20):
            x,y,z=loc(j,i-9.5)
            ball('Phosphate',(x,y,z),.091,['4b9cdf','34bcac'][j],n=10,m=7)
            ball('Pentose',(x*.94,y+.071,z*.94),(.078,.082,.078),['2268a9','098579'][j],par=None,n=8,m=6,e=.646)
            tube('Pair%02d%d'%(i,j),[(x*.978,y,z*.978),(x*.055,y,z*.055)],.048,['ffb74a','ea5d70','9363ca','49b65a'][j+(i%2)*2],n=10,steps=1)
    for i in range(20):
        ball('Bridge',(0,(i-9.5)*.192,0),.035,'eef4fc',n=8,m=6)
    save()
def airway():
    # Anterior cutaway: tracheal cartilages, lobes, branching bronchi and diaphragm.
    start('airway')
    tr=groupObj('Trachea')
    tube('Throat',[(0,1.57,0),(0,.35,0)],.128,'ae6965',n=24,par=tr)
    for i in range(12):
        ball('Cartilage',(0,.411+i*.104,0),(.143,.033,.14),'f7c7a8',n=22,m=8,e=.67,par=tr)
    ball('Opening',(0,1.592,0),(.116,.009,.119),'81453e',par=tr,n=21,m=6)
    lungs=groupObj('Lungs',(0,.605,0))
    for s in [-1,1]:
        g=groupObj('RightLung' if s<0 else 'LeftLung',parent=lungs)
        def lobe(a,t,dz=0):
            b=max(.0001,sin(t*pi))
            c=cos(a)
            r=(.012+b**.48)*(1.265-.703*t)
            edge=(.0065*sin(12*a+5*t)+.012*cos(8*a-5*t))*b
            notch=.187*max(0,-c)**1.3*exp(-((t-.258)/.188)**2) if s>0 else 0
            return (s*(.821-.266*t+.641*c*r+notch+edge),-1.482+1.982*t-.117*r*c,-.081+.595*sin(a)*r+edge+dz)
        # The two objects have opposite handedness.
        n=55
        vs=[lobe(tau*i/n,j/34) for j in range(35) for i in range(n)]
        obj('PulmonaryLobe',mesh('lobe',vs,quadrows(n,34,s>0,True),('da6e7c',.494,.03)),parent=g)
        def face(u,t,z=.014):return lobe(math.acos(max(-.987,min(.986,u))),t,z)
        path=[(0,-.232,.04),(.14*s,-.362,.179),(.288*s,-.451,.414),(.395*s,-.526,.518),face(-.48,.478,.048),face(-.148,.316,.044),face(.093,.153,.028)]
        tube('Bronchus',path,.096,'fbc9ac',par=g,n=18,taper=.36,steps=5)
        for j in range(9):
            t=(j+.66)/9
            p=catmull(path,9)[5+j*5]
            r=.09*(1.08-.56*t)
            ball('Cartilage',p,(r,.027,r),'ffdfbc',(.15,.05,s*.57),par=g,n=12,m=7)
        # Branch trajectories track the curved surface, like a shallow section.
        for j,(u,t,u2,t2) in enumerate([(-.634,.573,-.52,.872),(-.53,.488,.08,.888),(-.48,.462,.673,.748),(-.352,.414,.798,.536),(-.2,.337,.788,.352),(-.135,.294,-.71,.212),(-.04,.212,.474,.118),(.09,.169,-.18,.071)]):
            pts=[]
            def fork(q):
                return (u+(u2-u)*q+.057*sin(pi*q),t+(t2-t)*q-.017*sin(pi*q))
            for k in range(11):
                xx,yy=fork(k/10);pts.append(face(xx,yy,.021))
            tube('Bronchioles',pts,.041 if j<4 else .029,'ffdbb5',par=g,n=9,steps=1,taper=.198)
            for k in range(4):
                t0=.241+k*.169;xx,yy=fork(t0);sg=(-1)**(k+j)
                a=(u2-u)*.22+sg*(t2-t)*.44;b=(t2-t)*.218-sg*(u2-u)*.09
                twig=[face(xx+a*f,yy+b*f,.019) for f in [0,.33,.72,1.]]
                tube('Branch',twig,.0165,'ffe4c7',par=g,n=7,taper=.098,steps=1)
        tube('Fissure',[face(-.92+1.79*t,.237+.301*t,.007) for t in [i/17 for i in range(18)]],.011,'a8495a',par=g,n=6,steps=1)
        if s<0:
            tube('Fissure',[face(-.93+1.436*t,.54-.098*t,.011) for t in [i/13 for i in range(14)]],.01,'af5262',par=g,n=6,steps=1)
    v=[]
    for j in range(19):
        r=j/18
        for i in range(60):
            a=i*tau/60;v.append((1.595*r*cos(a),.387*(1-r*r)+.031*cos(4*a)*r,r*.81*sin(a)))
    o=obj('Diaphragm',mesh('Diaphragm',v,quadrows(60,18,False,True),'b03c5b'),(0,-1.42,0))
    for i in range(34):
        a=(i+.39)*pi/34
        tube('Fibres',[(1.595*r*cos(a),.387*(1-r*r)+.031*cos(4*a)*r+.006,r*.81*sin(a)) for r in [.32,.48,.61,.73,.84,.91,.957,.987]],.006,'e48887',n=6,steps=1,par=o)
    save()
def nerve():
    start('nerve')
    R=random.Random(941);rn=R.uniform
    # A receptive dendritic tree, cell body and insulated axon. Individual
    # sheaths remain separate to show the exposed nodes between them.
    u=-1.235
    ball('CellBody',(u,0,0),(.435,.417,.322),'479ebd',n=30,m=20)
    ball('SomaNucleus',(u,-.014,.23),(.227,.213,.198),'735ab6',n=28,m=20)
    ball('Nucleolus',(u-.021,.023,.394),(.077,.072,.052),'a385d4',n=16,m=10)
    for j in range(32):
        a=j*2.4;r=rn(.25,.406);z=.315*sqrt(max(0,1-r*r/.182))
        ball('Nissl',(u+r*cos(a),r*sin(a),z),(.043,.013,.023),R.choice(['4384b3','78bfcc','3d85b8']),(0,0,a+1.49),n=9,m=5)
    def lateral(start,theta,d,thick,depth):
        r=rn(.94,1.08)*d
        theta+=rn(-.218,.23)
        dr=V((cos(theta),sin(theta),rn(-.36,.37)))
        norm=V((-sin(theta),cos(theta),0))
        end=start+dr*r
        pts=[start,start+dr*r*.36+norm*rn(-.06,.06),start+dr*r*.72+norm*rn(-.053,.053),end]
        tube('Branch',pts,thick,'398caf' if depth==0 else '429abe',steps=3,n=6,taper=.59 if depth else .14)
        if depth:
            for sign in [-1,1]:lateral(end,theta+sign*rn(.27,.74),d*rn(.515,.68),thick*.557,depth-1)
    for j in range(7):
        a=.804+j*.792+rn(-.145,.134);x,y=cos(a),sin(a)
        startPos=V((u,0,0));end=V((u+rn(.62,.795)*x,rn(.685,.877)*y,rn(-.176,.167)))
        tube('Dendrite',[startPos,(u+.312*x,.31*y,.052*cos(4*a)),(u+.485*x,.44*y,.094*sin(a)),tuple(end)],.126,'479ebd',taper=.26,n=11,steps=5)
        ball('TreeRoot',(u+.305*x,.307*y,.024),(.172,.134,.141),'479ebd',(0,0,a),n=14,m=9)
        for s in [-1,1]:
            lateral(end,a+rn(.22,.69)*s,rn(.238,.381),.036,2 if j%2==0 else 1)
        lateral(startPos.lerp(end,.72),a+(1 if j%2 else -1)*1.073,.204,.028,1)
    tube('AxonHillock',[(u-.03,.035,0),(-.905,0,.028),(-.743,0,0)],.223,'4e9fb8',taper=.29,n=14)
    tube('Axon',[(-.811,0,0),(-.669,0,.01),(.375,0,0),(1.556,0,0)],.055,'da8136',n=14)
    for i in range(6):
        x=-.632+i*.37
        ball('Myelin',(x,0,0),(.156,.124,.125),'efc868',e=.58,n=20,m=12)
        for s in [-1,1]:
            tube('Lamella',[(x+s*.127,0,0),(x+s*.145,0,0)],.101,'f9dc96',n=16,steps=1)
            tube('LamellaInner',[(x+s*.145,0,0),(x+s*.157,0,0)],.077,'d89f47',n=16,steps=1)
        a=.79+i*2.617
        ball('SchwannNucleus',(x+.026,.092*cos(a),.099*sin(a)),(.066,.042,.04),'ba8251',(0,.06,.04),n=14,m=8)
        for j in range(3):
            a=1.21*j+.38
            tube('MyelinThread',[(x+q*.119,.122*cos(a+q*.26),.122*sin(a+q*.26)) for q in [-1,-.54,0,.54,1]],.005,'ffe6a8',n=5,steps=1)
    for j in range(-2,3):
        end=V((2.115-.071*abs(j),j*.303,.21*sin(j*2)))
        shaft=V((1.783,j*.169,.084*sin(j)))
        tube('Terminal',[(1.476,0,0),tuple(shaft),(1.923-.053*abs(j),j*.27,.132*sin(j)),tuple(end)],.053,'2f87ad',n=9,taper=.41)
        ball('Bouton',end,(.076,.069,.066),'409eb9',n=14,m=10)
        offset=V((rn(.23,.36),rn(.024,.118)*(1 if j>=0 else -1),.147))
        tube('TerminalBranch',[shaft,shaft+offset*.66+V((0,-.031,0)),shaft+offset],.031,'318fb1',taper=.46,n=7)
        ball('Synapse',shaft+offset,.046,'62b2c7',n=12,m=8)
    for prefix in ('Branch','MyelinThread','Dendrite','Lamella','Terminal'):
        group=[obj for obj in scene.objects if obj.name.split('.')[0]==prefix]
        if len(group)<2:continue
        bpy.ops.object.select_all(action='DESELECT')
        for obj0 in group:obj0.select_set(True)
        bpy.context.view_layer.objects.active=group[0]
        bpy.ops.object.join()
    save()
def flora():
    for f in [flower,seed,stoma,dna,airway,nerve]:f()

