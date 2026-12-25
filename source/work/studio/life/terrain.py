def building(key,c,x,y,z,w,h,d,par=None):
    return ball(key,(x,y,z),(w/2,h/2,d/2),c,par=par,n=12,m=8,e=.123)
def layers(key,coords,edge,base,parent=None):
    # Same undulating interface on both sides of each geological layer.
    colors=['704e43','a67759','d99b60','b26f4a','f1c884','c89c70','8a6750','e8bb71','b78047','e6d395']
    weights=[0,.11,.23,.289,.358,.516,.667,.724,.85,.971,1]
    def xyz(j,h):
        x,z=coords[j]
        ridge=.032*sin(3.48*x+.61*z)+.014*cos(9.671*x+3.87*z)-.009*sin(13*z)
        return (x,base+(edge-base)*h+ridge*sin(h*pi),z)
    faces=[];verts=[];shades=[]
    for i,c in enumerate(colors):
        k=len(verts)
        verts.extend(xyz(j,h) for h in weights[i:i+2] for j in range(len(coords)))
        for f in quadrows(len(coords),1,True,True):
            faces.append(tuple(k+t for t in f));shades.append(i)
    d=mesh(key,verts,faces,colors[0],False)
    for c in colors[1:]:d.materials.append(mat(c))
    for f,i in zip(d.polygons,shades):f.material_index=i
    obj(key,d,parent=parent)
def landplate():
    building('RockBase','87634a',0,-.237,0,4.516,.43,2.52)
    corners=[(-2.267,-1.27),(2.267,-1.27),(2.267,1.27),(-2.267,1.27)]
    coords=[]
    for i,(x,z) in enumerate(corners):
        X,Z=corners[(i+1)%4];n=96 if x!=X else 51
        for j in range(n):coords.append((x+(X-x)*j/n,z+(Z-z)*j/n))
    layers('Soil',coords,-.057,-.446)
    building('Lawn','8dab52',0,-.044,0,4.579,.115,2.57)
def smalltree(x,z,r=.29,y=0,par=None):
    h=abs(int(x*6531+z*1000))%5
    ball('Shade',(x,y+.016,z),(r*.561,.004,r*.493),'75994c',par=par,n=9,m=4)
    ball('Trunk',(x,y+r*.37,z),(r*.084,r*.445,r*.084),'805232',par=par,n=8,m=4,e=.49)
    if h==0:
        for i in [-1,0,1]:
            ball('LeafClusters',(x+r*.174*i,y+r*(.822+.193*(i==0)),z+r*.098*(i%2)),(r*.325,r*.47,r*.34),['6e9c2a','428548','83af35'][i+1],par=par,n=9,m=6)
    else:
        # Locally cached three-tier spruce, shared across groves.
        tones=[('2a7650','3d8b4e','76a043'),('236950','398356','619845'),('235f49','307347','488b3e')][h%3]
        for j in range(3):
            key=('Fir',tones[j])
            if key not in cache:
                verts=[]
                for u in [0,.045,.298,1]:
                    for i in range(11):
                        a=tau*i/11;k=(1+.121*cos(a*5))*max(.006,(1-u)**1.34)
                        verts.append((cos(a)*k,u+.053*sin(5*a)*(1-u),sin(a)*k))
                fs=quadrows(11,3,True,True)+[tuple(range(11))]
                cache[key]=mesh('Needles',verts,fs,tones[j],False)
            w=r*(.483-.079*j)
            obj('Spruce',cache[key],(x,y+(.304+.333*j)*r,z),(w,r*(.85-.063*j),w),rot=(0,x+j,0),parent=par)
def weather():
    start('highland')
    landplate()
    hills=groupObj('Alpine')
    for i in range(3):
        x0=.15 if i==0 else (-.76 if i==1 else 1.077)
        z0=-.19 if i==0 else (-.36 if i==1 else .14)
        w0=(1.838,.997,.87)[i];h0=(1.83,.805,.68)[i]
        for lo,hi,c in [(0,.33,'73b636'),(.332,.54,'899745'),(.538,.822,'977963'),(.82,1.,'f2fafa')]:
            n=34;m=6
            def vertex(a,t):
                f=1+sin(5*a)*.123+sin(13*a)*.045+.192*sin(3*a+t)
                return (x0+w0*(1-t)*f*cos(a),h0*(t+sin(13*a)*.049*sin(pi*t)*sin(pi*t)),z0+.784*(1-t)*sin(a)*f)
            vs=[vertex(a*tau/n,lo+(hi-lo)*j/m) for j in range(m+1) for a in range(n)]
            obj('Snowcap' if hi==1 else 'Foothills',mesh('Slope',vs,quadrows(n,m,True,True),c,False),parent=hills)
    for i in range(14):
        smalltree(-1.92+i*.296,.76+.15*sin(i*.931),.21+.036*cos(i))
    cloud=groupObj('Nimbus',(-1.32,1.2,.18))
    for x,y,z,k in [(-.43,0,.0,.204),(-.25,.08,.044,.235),(.064,.135,0,.309),(.321,.013,.028,.236),(-.045,0,.137,.283)]:
        ball('Fluffy',(x,y,z),(k*1.08,k*.85,k),'e3f2ff',par=cloud,n=13,m=8)
    wet=groupObj('Drops',(-1.32,1.2,.18))
    for i in range(17):
        ball('Raindrop',(-.43+i%6*.15,-.26-i//6*.15,.07*sin(i*2)),(.018,.069,.018),'45a3d2',rot=(0,0,-.25),n=6,m=5,par=wet)
    save()
def valley():
    start('watershed')
    landplate()
    for i in range(128):
        x=4.37*(random.random()-.5);z=(-1)**i*(1.202-.251*random.random())
        if i%3==0:
            smalltree(x,z,.101+random.random()*.131)
        else:
            ball('RiverGrass',(x,.031,z),(.066,.042,.039),'6c9949' if i%2 else 'acc552',n=8,m=4)
    for k in range(34):
        x=-2.14+(k%17)*.267;z=(-1 if k<17 else 1)*(.963+.138*sin(k*5))
        if k%6 not in (0,4):smalltree(x,z,.215+.117*sin(k)*.53)
        else:ball('RiverRock',(x,.04,z),(.13,.095,.119),'b0a083',n=9,m=5)
    for name,w,h,c in [('Bank',.268,.028,'f2c477'),('Channel',.206,.044,'27a7ce'),('Foam',.014,.051,'a4f4fd')]:
        vs=[(-2.27+4.54*i/60,h,(k-.5)*2*w+.47*sin(i*tau/60)) for k in range(2) for i in range(61)]
        obj(name,mesh(name,vs,quadrows(61,1,True),c))
    save()
def village(x,z,g):
    building('Residence','fff4d5',x,.217,z,.473,.396,.422,g)
    building('StoneFoot','baa794',x,.044,z,.498,.071,.453,g)
    for s in [-1,1]:
        roof=building('Gable','b25236',x+s*.135,.505,z,.372,.045,.527,g)
        roof.rotation_mode='QUATERNION'
        roof.rotation_quaternion=Euler((0,s*.663,0)).to_quaternion()
        for j in [-2,-1,0,1,2]:
            a=building('Tile','dc7645',x+s*.135,.53,z+j*.11,.366,.014,.012,g)
            a.rotation_mode='QUATERNION';a.rotation_quaternion=roof.rotation_quaternion
    building('Roofbeam','8c4133',x,.637,z,.045,.034,.544,g)
    building('Door','754c34',x,.164,z+.221,.112,.224,.023,g)
    building('Chimney','a16b52',x+.141,.568,z-.092,.062,.188,.062,g)
    for i in [-1,1]:
        vs=[(x-.208,.411,z+.212*i),(x+.208,.411,z+.212*i),(x,.602,z+.212*i)]
        obj('Panel',mesh('Panel',vs,[(0,1,2)] if i>0 else [(0,2,1)],'fff4d5'),parent=g)
        building('Frame','b79564',x+.144*i,.209,z+.212,.094,.122,.022,g)
        building('Pane','3c6c7e',x+.144*i,.209,z+.228,.077,.096,.016,g)
        building('Pane','386172',x+.243*i,.231,z,.012,.113,.174,g)
    building('Sill','9a6540',x,.332,z+.22,.507,.023,.023,g)
    building('Walkway','ebcea1',x,.047,z+.366,.143,.014,.258,g)
def square():
    start('town')
    landplate()
    building('Street','475d6c',0,.049,0,4.54,.048,.414)
    for i in range(13):building('RoadDash','ffeca1',-2.08+.355*i,.077,0,.19,.006,.022)
    city=groupObj('Urban')
    field=groupObj('Rural')
    for i in range(6):
        a=i//3;x=.553+i%3*.526;z=-.979+a*.421
        h=[.82,1.44,1.08,.579,.775,.408][i]
        building('Tower','94c3d3' if (i+1)%2 else 'cce4ed',x,h*.5,z,.376,h,.381,city)
        building('Rooftop','416687',x,h+.016,z,.362,.076,.359,city)
        building('ServiceCore','7393a7',x+.05,h+.099,z+.04,.157,.09,.114,city)
        for k in [-1,0,1]:
            building('Vertical','416687',x+.189,.488*h,z+.108*k,.018,h*.864,.036,city)
        for b in range(int(h/.134)-1):
            building('Aperture','247399',x,.158+.134*b,z+.188,.269,.048,.016,city)
    for i in range(4):
        x=-1.796+i*.432;z=-.749
        building('Field','b1d737' if i%2 else 'dbad49',x,.031,z,.407,.055,.81,field)
        for b in range(3):
            building('Furrow','789735' if i%2 else 'eac860',x-.112+b*.124,.072,z,.067,.036,.673,field)
    for s in [-1,1]:
        for i in range(2):
            x=s*(.823+i*.664)
            village(x,.68,city if s>0 else field)
    park=groupObj('Park')
    for i in range(2):
        side=(-1)**i
        for j in range(8):
            x=(j-3.5)*.533
            building('Curb','c4c3b4',x,.07,side*.219,.523,.075,.04,park)
            if j%2==i:
                building('Lamp','606c77',x,.187,side*.236,.019,.334,.02,park)
                building('Diffuser','ffdd8e',x,.356,side*.236,.056,.081,.056,park)
                building('LampCap','314754',x,.398,side*.236,.077,.022,.077,park)
    for i in range(12):
        x=(-1 if i%2 else 1)*(.115+.178*(i//2%2) if i<6 else 1.97+.054*(i%3))
        smalltree(x,(-.9+i*.379) if i<6 else (-.83+(i-6)*.361),.267,par=park)
    save()
def litho():
    start('crust')
    def extrude(key,ps,color,par):
        vs=[(x,y,z) for z in (-1,1) for x,y in ps]
        n=len(ps);fs=quadrows(n,1,True,True)+[tuple(range(n)),tuple(reversed(range(n,2*n)))]
        return obj(key,mesh(key,vs,fs,color,False),parent=par)
    earth=groupObj('Mantle')
    # The slab and the upper mantle meet at the section face. Two narrow
    # traces below it follow the heat source on the schematic spreading ridge.
    extrude('MantleBody',[(-2.32,-.207),(2.32,-.207),(2.32,-1.134),(-2.32,-1.134)],'ce673b',earth).scale.y=.967
    for i in range(5):
        v=[];n=86
        for j in range(2):
            for m in range(n):
                x=(m/(n-1)-.5)*4.623
                y=-1.131+i*.149+j*(.10 if i==4 else .066)+.053*sin(4*x+.75*i)+.074*exp(-(x*1.71)**2)
                v.append((x,max(-1.129,y),.973))
        obj('ThermalLayer',mesh('Layer',v,quadrows(n,1),['b44b35','e9783c','e98943','f89850','e38149'][i]),parent=earth)
    pair=groupObj('Collision')
    ocean=groupObj('Oceanic',parent=pair)
    continental=groupObj('Continental',parent=pair)
    extrude('OceanCrust',[(-2.39,0),(-.52,0),(-.34,-.137),(.87,-.99),(.801,-1.15),(-.596,-.22),(-2.39,-.22)],'505c67',ocean)
    extrude('OceanTop',[(-2.39,.08),(-.471,.08),(-.34,-.05),(.87,-.96),(.87,-.99),(-.52,0),(-2.39,0)],'7894a6',ocean)
    extrude('Seawater',[(-2.39,.289),(-.006,.289),(-.36,-.034),(-.472,.081),(-2.39,.081)],'389fc5',pair)
    extrude('Continent',[(-.325,-.039),(.168,.433),(.52,.71),(.689,.466),(.93,.536),(1.172,.21),(2.37,.21),(2.37,-.455),(.26,-.455)],'be8257',continental)
    extrude('Land',[(-.31,-.007),(.168,.528),(.526,.846),(.789,.523),(.934,.617),(1.186,.304),(2.37,.304),(2.37,.21),(1.172,.21),(.93,.536),(.689,.466),(.52,.71),(.168,.433)],'78a947',continental)
    for i in range(31):
        x=1.25+random.random()*.968;z=(random.random()-.5)*1.79
        smalltree(x,z,.089+random.random()*.131,y=.303,par=continental)
    for i in range(27):
        x=-2.34+random.random()*1.99;z=(random.random()-.5)*1.937
        ball('Wake',(x,.299,z),(.071,.005,.008),'93e3ef',n=7,m=4,par=pair)
    for i in range(4):
        n=65
        verts=[]
        for j in range(2):
            for k in range(n):
                u=k/(n-1)
                x=.305+u*2.049
                y=-.396+i*.124+j*.046+.219*exp(-((u-.13)/.193)**2)+.038*sin(14*u+.65*i)
                verts.append((x,y,1.006))
        obj('Stratum',mesh('Stratum',verts,quadrows(n,1),['775041','f6bd6f','875e4e','eeb574'][i],False),parent=continental)
    spread=groupObj('Ridge')
    for s in [-1,1]:
        part=groupObj('RidgeLeft' if s<0 else 'RidgeRight',parent=spread)
        extrude('OceanPlate',[(s*x,y) for x,y in [(.022,.242),(.641,-.125),(2.359,-.13),(2.359,-.346),(.691,-.337),(.018,-.112)]],'645f62',part)
        extrude('RockCap',[(s*x,y) for x,y in [(.02,.344),(.627,-.027),(2.36,-.041),(2.359,-.13),(.641,-.125),(.022,.242)]],'8997a1',part)
    extrude('Magma',[(-.206,.232),(0,.334),(.206,.232),(.117,-.49),(.282,-.723),(-.277,-.712),(-.12,-.316)],'fba529',spread).scale.y=1.009
    tube('SpreadingCentre',[(0,-.806,1.018),(0,-.356,1.017),(0,.247,1.019)],.04,'ffe66b',par=spread,n=9,taper=.65)
    save()
def terrain():
    for f in [weather,valley,square,litho]:f()

