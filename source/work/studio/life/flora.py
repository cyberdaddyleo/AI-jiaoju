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
    ball('Epidermis',(0,0,-.24),(1.93,1.37,.24),'59a464',e=.32,m=12,n=24)
    for j in range(-2,3):
        for i in range(-3,4):
            if abs(i)<2 and abs(j)<2:continue
            ball('Surrounding',(i*.54+.048*(j%2),j*.544,-.045),(.267,.262,.14),'abd86d' if (i+j)%2 else '92c964',n=14,m=10,e=.5)
    ball('Cavity',(0,0,.009),(.53,.714,.051),'163e32',n=20,m=14)
    for j,s in enumerate([-1,1]):
        g=groupObj('Guard'+str(j))
        pts=[(.303*sin(pi*i/18)*s,.78*cos(pi*i/18),.178) for i in range(19)]
        tube('GuardCell',pts,.196,'55ad37',steps=1,n=14,par=g)
        ball('TopLobe',pts[0],.196,'55ad37',par=g)
        ball('BottomLobe',pts[-1],.196,'55ad37',par=g)
        for k in range(7):
            p=pts[2+k*2];ball('Chloroplast',(p[0],p[1],.36),(.066,.078,.034),'217825',par=g)
        ball('GuardNucleus',(.374*s,.13,.336),(.088,.122,.07),'8060a3',par=g)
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
            tube('Pair%02d%d'%(i,j),[(x*.978,y,z*.978),(x*.055,y,z*.055)],.048,['ffb74a','ea5d70','9363ca','49b65a'][j+(i%2)*2],n=10,steps=1)
    save()
def airway():
    start('airway')
    tr=groupObj('Trachea')
    tube('Throat',[(0,1.57,0),(0,.35,0)],.136,'b17166',n=14,par=tr)
    for i in range(11):ball('Cartilage',(0,.44+i*.107,0),(.147,.037,.149),'f4c4ae',n=14,m=8,e=.63,par=tr)
    lungs=groupObj('Lungs',(0,.63,0))
    for s in [-1,1]:
        g=groupObj('RightLung' if s<0 else 'LeftLung',parent=lungs)
        v=[]
        for i in range(19):
            p=i/18;r=(.012+sin(p*pi)**.54)*(1.32-.74*p)
            for j in range(28):
                a=tau*j/28
                v.append((s*(.81-.281*p+.62*cos(a)*r),-1.54+p*2.06-.115*r*cos(a),-.066+s*.583*sin(a)*r))
        obj('PulmonaryLobe',mesh('lobe',v,quadrows(28,18,True,True),'e77983'),parent=g)
        path=[(0,-.23,0),(.238*s,-.41,.13),(.508*s,-.592,.52),(.79*s,-1.09,.56)]
        tube('Bronchus',path,.093,'f4cbb6',par=g,n=10,taper=.48)
        for i in range(4):
            t=i/4; x=.508+.282*t; y=-.592-.498*t
            for k in [-1,1]:
                tube('Bronchioles',[(x*s,y,.53),((x+.149*k)*s,y+.132*k,.566),((x+.297*k)*s,y+.287*k,.442)],.035,'ffd8bc',par=g,n=7,taper=.22)
        tube('Fissure',[(.35*s,-1,.427),(.98*s,-.745,.46),(1.34*s,-.46,.193)],.014,'bd5360',par=g)
    v=[]
    for j in range(12):
        r=j/11
        for i in range(34):
            a=i*tau/34;v.append((1.586*r*cos(a),.38*(1-r*r),r*.782*sin(a)))
    obj('Diaphragm',mesh('Diaphragm',v,quadrows(34,11),'ac4268'),(0,-1.42,0))
    save()
def heart():
    start('heart')
    center=groupObj('Cardiac')
    for s in [-1,1]:
        g=groupObj('Chamber'+str(s),parent=center)
        ball('Atrium',(.52*s,.396,0),(.536,.5,.465),'6a79bf' if s<0 else 'ef7b79',(.14,.07,s*.23),par=g,n=22,m=14)
        ball('Ventricle',(.51*s+.07,-.384,0),(.633,.886,.671),'6681c7' if s<0 else 'd64856',(0,.13,.29),par=g,n=26,m=18)
    tube('Aorta',[(.44,-.22,.24),(.32,.62,.41),(.372,1.236,.06),(.742,1.245,-.16),(.901,.53,-.465),(.934,-1.06,-.51)],.179,'c93440',n=14,steps=5,par=center)
    for i in range(3):tube('Artery',[(.393+.133*i,1.156,.01-i*.061),(.342+.192*i,1.645,-.03-i*.069)],.069,'e34d54',steps=1,n=12,par=center)
    tube('VenaCava',[(-.864,1.5,-.044),(-.774,.57,.044),(-.82,-.21,-.332),(-.86,-1.03,-.346)],.142,'3e70b4',n=14,par=center)
    tube('PulmonaryTrunk',[(-.341,-.165,.332),(-.155,.458,.568),(-.096,.826,.378)],.151,'2d69b5',n=13,par=center)
    for s in [-1,1]:
        tube('PulmonaryArteries',[(-.114,.802,.37),(.51*s,.94,.259), (1.254*s,1.038,.017)],.118,'2c6ebd',par=center,n=10)
        for i in range(2):
            tube('PulmonaryVein',[(.564,.471,-.083),(.911*s,.63-i*.176,-.181),(1.268*s,.739-i*.178,-.237)],.071,'cb354d',par=center,n=10)
    tube('Septum',[(.026,.065,.545),(.053,-.23,.64),(.107,-.7,.577),(.229,-1.006,.384)],.027,'fcac88',par=center)
    save()
def nerve():
    start('nerve')
    ball('CellBody',(-1.235,0,0),(.409,.446,.325),'439abf',n=22,m=14)
    ball('SomaNucleus',(-1.235,0,.235),.211,'6749b5',n=18,m=12)
    for i in range(7):
        a=i*.72+1.13;x,y=cos(a),sin(a)
        p=(-1.236+.755*x,.83*y,.082*sin(a*3))
        tube('Dendrite',[(-1.23,0,0),(-1.235+.461*x,.48*y,.16*sin(a)),p],.105,'439abf',taper=.26)
        for s in [-1,1]:
            tube('Branch',[p,(p[0]+.14*x-.098*s*y,p[1]+.138*y+.095*s*x,p[2]+s*.04),(p[0]+.245*x-.196*s*y,p[1]+.26*y+.174*s*x,p[2]+s*.07)],.036,'349dd2',taper=.19)
    tube('Axon',[(-1.26,0,0),(-.69,0,0),(.375,0,0),(1.543,0,0)],.071,'eba142',n=12)
    for i in range(6):ball('Myelin',(-.643+i*.37,0,0),(.153,.135,.135),'eecf79',e=.67,n=14,m=8)
    for j in range(-2,3):
        pt=(2.13-.082*abs(j),j*.317,.24*sin(j*2))
        tube('Terminal',[(1.52,0,0),(1.713,j*.085,.1*sin(j)),pt],.061,'2d8fba',taper=.47)
        ball('Bouton',pt,.078,'328fb8')
    save()
def flora():
    for f in [flower,seed,stoma,dna,airway,heart,nerve]:f()

