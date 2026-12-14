def building(key,c,x,y,z,w,h,d,par=None):
    return ball(key,(x,y,z),(w/2,h/2,d/2),c,par=par,n=12,m=8,e=.123)
def landplate():
    building('RockBase','9f6851',0,-.243,0,4.54,.44,2.55)
    building('SandLayer','d59c64',0,-.142,0,4.55,.19,2.553)
    building('Lawn','81c455',0,-.044,0,4.579,.115,2.57)
def smalltree(x,z,r=.29,y=0,par=None):
    ball('Trunk',(x,y+r*.39,z),(r*.099,r*.52,r*.099),'ab7447',par=par,n=8,m=5,e=.54)
    ball('Canopy',(x,y+r*.987,z),(r*.467,r*.737,r*.459),'258252' if x>0 else '2f9953',par=par,n=9,m=6)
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
    for k in range(34):
        x=-2.14+(k%17)*.267;z=(-1 if k<17 else 1)*(.963+.138*sin(k*5))
        if k%6 not in (0,4):smalltree(x,z,.215+.117*sin(k)*.53)
        else:ball('RiverRock',(x,.04,z),(.13,.095,.119),'b0a083',n=9,m=5)
    for name,w,h,c in [('Bank',.268,.028,'f2c477'),('Channel',.206,.044,'27a7ce'),('Foam',.014,.051,'a4f4fd')]:
        vs=[(-2.27+4.54*i/60,h,(k-.5)*2*w+.47*sin(i*tau/60)) for k in range(2) for i in range(61)]
        obj(name,mesh(name,vs,quadrows(61,1,True),c))
    save()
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
            building('Residence','fff2cb',x,.217,.753,.483,.426,.441,city if s>0 else field)
            ball('Roof',(x,.462,.743),(.226,.226,.276),'c25840',rot=(0,0,pi/4),n=10,m=8,e=.126,par=city if s>0 else field)
            building('Door','935438',x,.127,.98,.126,.242,.026,city if s>0 else field)
    for i in range(12):
        x=(-1 if i%2 else 1)*(.115+.178*(i//2%2) if i<6 else 1.97+.054*(i%3))
        smalltree(x,(-.9+i*.379) if i<6 else (-.83+(i-6)*.361),.267)
    save()
def litho():
    start('crust')
    def extrude(key,ps,color,par):
        vs=[(x,y,z) for z in (-1,1) for x,y in ps]
        n=len(ps);fs=quadrows(n,1,True,True)+[tuple(range(n)),tuple(reversed(range(n,2*n)))]
        return obj(key,mesh(key,vs,fs,color,False),parent=par)
    earth=groupObj('Mantle')
    building('Asthenosphere','d86f3e',0,-.77,0,4.59,.661,1.989,earth)
    pair=groupObj('Collision')
    ocean=groupObj('Oceanic',parent=pair)
    continental=groupObj('Continental',parent=pair)
    extrude('OceanCrust',[(-2.39,0),(-.52,0),(-.34,-.137),(.87,-.99),(.801,-1.15),(-.596,-.22),(-2.39,-.22)],'505c67',ocean)
    extrude('OceanTop',[(-2.39,.08),(-.471,.08),(-.34,-.05),(.87,-.96),(.87,-.99),(-.52,0),(-2.39,0)],'7894a6',ocean)
    extrude('Seawater',[(-2.39,.289),(-.006,.289),(-.36,-.034),(-.472,.081),(-2.39,.081)],'389fc5',pair)
    extrude('Continent',[(-.325,-.039),(.168,.433),(.52,.71),(.689,.466),(.93,.536),(1.172,.21),(2.37,.21),(2.37,-.455),(.26,-.455)],'be8257',continental)
    extrude('Land',[(-.31,-.007),(.168,.528),(.526,.846),(.789,.523),(.934,.617),(1.186,.304),(2.37,.304),(2.37,.21),(1.172,.21),(.93,.536),(.689,.466),(.52,.71),(.168,.433)],'78a947',continental)
    spread=groupObj('Ridge')
    for s in [-1,1]:
        part=groupObj('RidgeLeft' if s<0 else 'RidgeRight',parent=spread)
        extrude('OceanPlate',[(s*x,y) for x,y in [(.022,.242),(.641,-.125),(2.359,-.13),(2.359,-.346),(.691,-.337),(.018,-.112)]],'645f62',part)
        extrude('RockCap',[(s*x,y) for x,y in [(.02,.344),(.627,-.027),(2.36,-.041),(2.359,-.13),(.641,-.125),(.022,.242)]],'8997a1',part)
    building('Magma','f8ac38',0,-.117,0,.35,.92,2.029,spread)
    save()
def terrain():
    for f in [weather,valley,square,litho]:f()

