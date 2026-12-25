# Atlas plates share their coordinate system and group names with the
# original path and particle controls in scenes.js. Cross sections and vessel
# diameters are deliberately enlarged to remain legible on a projector.
def hollow(key,pts,radius,col,par=None,n=24,steps=5,depth=1,folds=0):
    # A varying-radius sweep with a transported local frame. Folds follow arc
    # length, so the walls of the colon do not bunch up at control points.
    p=catmull(pts,steps);rings=[];ref=V((0,0,1));arc=0
    for i,o in enumerate(p):
        t=(p[min(i+1,len(p)-1)]-p[max(0,i-1)]).normalized()
        if abs(ref.dot(t))>.985:ref=V((1,0,0))
        x=t.cross(ref).normalized();y=t.cross(x).normalized();ref=-y
        if i:arc+=(o-p[i-1]).length
        j=min(len(radius)-2,i//steps);q=i/steps-j;f=q*q*(3-2*q)
        r=radius[j]*(1-f)+radius[j+1]*f
        if folds:r*=1-.16*(.5+.5*cos(tau*arc/folds))**4
        rings.append((o,x*r,y*r*depth))
    v=[]
    for j,(o,x,y) in enumerate(rings):
        for i in range(n):
            a=i*tau/n
            fac=1-.032*(.5+.5*cos(3*a))**6 if folds else 1
            v.append(o+(cos(a)*x+sin(a)*y)*fac)
    f=quadrows(n,len(rings)-1,False,True)
    f.extend([tuple(range(n-1,-1,-1)),tuple(range(len(v)-n,len(v)))])
    obj(key,mesh(key,v,f,col),parent=par)
    return rings

def digestion():
    start('tract')
    mouth=groupObj('Tract0')
    # Open mouth: vermilion border, incisors and tongue, small salivary glands.
    ball('MouthCavity',(0,1.453,-.034),(.33,.168,.185),'8f354d',par=mouth,n=28,m=16)
    ball('Tongue',(0,1.398,.115),(.212,.075,.151),'dc5b70',par=mouth,n=22,m=14)
    for s in [-1,1]:
        rim=[(.285*x,1.462+s*.117*(1-x*x)+s*.017*cos(5*x),.095+.046*(1-x*x)) for x in [i/10 for i in range(-10,11)]]
        tube('Lip',rim,.043,'d76b78',steps=1,n=14,par=mouth)
        for j in range(3):
            x=s*(.034+j*.063)
            ball('UpperTeeth',(x,1.521-x*x*.24,.153),(.031,.024,.024),'fff4de',par=mouth,n=10,m=8,e=.44)
        for j in range(5):
            ball('Salivary',(.31*s+.035*cos(j*2),1.316+.109*j/4,.055+.045*sin(j*2)),.066-.004*j,'efad6e',par=mouth)
    g=groupObj('Tract1')
    throat=[(0,1.414,-.093),(-.038,1.162,-.062),(-.013,.914,-.059),(.038,.747,.01),(.15,.619,.086)]
    tube('Throat',throat,.093,'c97062',par=g,n=20,steps=9)
    for o in catmull(throat,5)[3:-2:2]:
        ball('MuscularWall',o,(.097,.026,.096),'d87b65',n=16,m=7,par=g)
    g=groupObj('Tract2')
    # Curved gastric fundus and body leading back to the pyloric outlet.
    pts=[(.087,.709,.029),(.205,.592,.054),(.464,.62,.036),(.534,.474,.063),(.432,.321,.082),(.218,.217,.075),(-.058,.228,.072),(-.293,.25,.082)]
    ribs=hollow('Stomach',pts,[.112,.188,.293,.297,.244,.188,.115,.111],'e5847b',g,n=32,steps=8,depth=.93)
    for j in range(5):
        shift=.66+.364*j
        trace=[o+x*cos(shift+.09*sin(i*.9+j))*.996-y*sin(shift+.09*sin(i*.9+j))*.996 for i,(o,x,y) in enumerate(ribs[12:-8])]
        tube('GastricFold',trace,.009,['dc796d','e89084','ce6e66'][j%3],n=6,steps=1,par=g,taper=.56)
    ball('PyloricRing',(-.286,.252,.081),(.053,.12,.116),'c96763',par=g,n=16,m=10)
    g=groupObj('Tract3')
    small=[(-.285,.247,.07),(-.548,.212,.047),(-.637,.123,.022),(-.563,-.145,.03),(-.312,-.216,.036),(.075,-.15,.049),(.402,-.166,.086),(.63,-.27,.159),(.55,-.42,.14),(.292,-.382,.124),(.006,-.306,.158),(-.248,-.362,.163),(-.554,-.29,.145),(-.635,-.472,.141),(-.41,-.579,.105),(-.1,-.508,.112),(.124,-.635,.06),(.317,-.554,.061),(.563,-.599,.102),(.622,-.795,.157),(.355,-.798,.167),(.168,-.971,.119),(-.01,-.847,.121),(-.178,-.687,.157),(-.512,-.744,.141),(-.602,-.95,.165),(-.327,-.997,.115),(-.144,-1.151,.157),(.063,-1.128,.112),(.351,-1.184,.049),(.537,-1.066,.003),(.362,-.962,-.107),(-.203,-1.005,-.149),(-.56,-1.15,-.031),(-.908,-1.093,-.018)]
    tube('SmallIntestine',small,.096,'f1a278',par=g,n=16,steps=7)
    tube('JejunalHighlight',[(x,y,z+.091) for x,y,z in small[3:-5]],.009,'ffc5a2',n=5,par=g,steps=5)
    g=groupObj('Tract4')
    pts=[(-.9,-1.247,.008),(-.926,-.932,-.016),(-.946,-.593,.017),(-.933,-.175,.039),(-.831,.045,.155),(-.53,.04,.256),(-.113,-.04,.26),(.348,.014,.264),(.693,.077,.215),(.902,-.022,.146),(.946,-.428,.084),(.941,-.835,.067),(.905,-1.179,.022),(.742,-1.357,.032),(.264,-1.375,.057),(.024,-1.544,.069),(0,-1.812,.056)]
    ribs=hollow('Colon',pts,[.12,.144,.146,.142,.158,.134,.121,.121,.129,.156,.145,.138,.136,.119,.111,.12,.086],'c76672',g,n=20,steps=19,folds=.174)
    for a in [1.12,2.03]:
        tube('LongitudinalBand',[o+cos(a)*x-sin(a)*y for o,x,y in ribs[1:-23:2]],.01,'e18286',par=g,n=5,steps=1)
    ball('Cecum',(-.9,-1.189,.006),(.147,.166,.146),'c66672',par=g,n=16,m=12)
    tube('Appendix',[(-.863,-1.251,.067),(-.788,-1.385,.105),(-.832,-1.496,.129),(-.925,-1.466,.125)],.039,'ad5560',par=g,n=10,steps=5,taper=.54)
    save()

def kidney():
    start('renal')
    # Sliced Bowman's capsule. A separate inner wall defines the urinary space.
    at=V((-1.227,.536,-.021))
    def shellCap(key,r,col,inside):
        steps=52;v=[]
        for j in range(24):
            b=-.499*pi+j/23*(.499*pi+.271)
            for k in range(steps):
                a=tau*k/steps
                v.append(at+V((cos(b)*cos(a)*r,cos(b)*sin(a)*r*.94,sin(b)*r)))
        obj(key,mesh(key,v,quadrows(steps,23,inside,True),col))
    shellCap('Capsule',.589,'d89b45',False)
    shellCap('Interior',.526,'ffe898',True)
    for j in range(3):
        r=.53+.023*j
        tube('Rim',[at+V((cos(a*tau/80)*r,.94*sin(a*tau/80)*r,.135+.014*sin(j*pi/2))) for a in range(81)],.017,['ffdf70','ffeeb4','edb355'][j],steps=1,n=8)
    # The capillary tuft loops over the open face of the capsule.
    startPoint=(-1.996,.962,.15);endPoint=(-1.431,1.165,.11)
    tube('Incoming',[startPoint,(-1.71,.813,.255),(-1.511,.728,.361),(-1.294,.617,.219)],.075,'dc4452',n=18,steps=5)
    for j in range(7):
        a=tau*j/7+.132;pts=[]
        for i in range(57):
            t=i*tau/56.;u=a+.51*sin(t)+.092*sin(4*t+.08*j)
            r=.239-.162*cos(t)+.033*sin(4*t+j*.47)
            pts.append(at+V((r*cos(u),r*sin(u)*.95,.231+.11*sin(2*t+.16*j)+.056*cos(t*4+.7*j))))
        tube('Tuft',pts,.046,['e74353','d53953','e16a6f','dd4958','e45565'][j%5],n=10,steps=1)
    tube('Outgoing',[(-1.199,.667,.335),(-1.329,.906,.265),endPoint],.055,'be354a',n=14,steps=6)
    yellow=[(-.87,.334,.062),(-.58,.287,.09),(-.431,.401,.085),(-.393,.679,.037),(-.212,.778,.036),(-.061,.635,.044),(.047,-.514,.061),(.239,-.96,.059),(.525,-.444,.075),(.629,.58,.055),(.785,.723,.053),(.954,.598,.058),(1.097,.293,.055),(1.317,.346,.035),(1.487,.433,.035)]
    rings=hollow('Tubule',yellow,[.131,.116,.115,.112,.111,.092,.071,.066,.071,.088,.092,.097,.103,.102,.089],'eab055',n=16,steps=10)
    for theta in [1.09,1.74]:
        tube('BrushBorder',[o+x*cos(theta)-y*sin(theta) for o,x,y in rings],.008,'ffcf76',n=6,steps=1)
    for k in list(range(13,54,5))+list(range(88,136,6)):
        o,x,y=rings[k]
        tube('TubuleSection',[o+(x*cos(j*pi/9)+y*sin(j*pi/9))*1.006 for j in range(19)],.004,'c8863a',n=4,steps=1)
    tube('Collecting',[(1.527,.846,.02),(1.487,.429,.037),(1.49,-1.162,.05)],.121,'dda046',n=22,steps=6)
    tube('CollectingHighlight',[(1.48,.832,.135),(1.441,.434,.146),(1.444,-1.16,.162)],.008,'ffce74',n=7,steps=5)
    blood=[endPoint,(-1.229,1.358,.052),(-.505,1.065,.032),(-.315,.557,-.14),(-.194,-.681,-.063),(.239,-1.216,-.051),(.752,-.603,-.041),(.851,.659,-.067),(1.296,1.029,-.042),(2.004,1.061,-.045)]
    tube('Peritubular',blood[:6]+[(.537,-1.089,-.051),(.689,-.849,-.063),blood[6]],.053,'c95160',steps=8,n=12)
    tube('VenousReturn',blood[6:],.049,'5487be',steps=8,n=12)
    arch=[(-.54,1.074,.031),(-.094,1.137,.003),(.203,1.074,-.019),(.654,.974,-.055),(1.341,1.018,-.061)]
    points=catmull(arch,12)
    tube('Arteriole',points,.025,'b56282',steps=1,n=10,taper=.73)
    for j in range(5):
        a,b=points[j*8+1],points[j*8+8];x=(a.x+b.x)/2
        tube('Capillary',[a,(x-.112,.88,-.123),(x-.103,.533,-.169),(x-.04,.396,-.152),(x+.046,.433,-.185),(x+.093,.724,-.139),b],.014,'c95965',n=7,steps=5)
    # Join the two vessel segments and cap the exposed ends in their local axes.
    ball('VenuleJoin',blood[6],.053,'91619e',n=12,m=8)
    ball('ArterioleJoin',endPoint,.054,'be354a',n=12,m=8)
    for u,v,r,col in [(V(startPoint),V((-.86,.51,-.28)),.053,'993245'),(V(blood[-1]),V((1,.04,0)),.032,'344b83'),(V((1.527,.846,.02)),V((.061,1,0)),.085,'a46121'),(V((1.49,-1.162,.05)),V((0,-1,0)),.085,'a46121')]:
        tube('Lumen',[u-v*.007,u+v*.003],r,col,steps=1,n=16)
    save()

def microscope():
    start('scope')
    # Optical bench: cast enamel, brushed metal, black anodised focus wheel,
    # interchangeable colour-banded objectives, a slide and a substage lamp.
    def barrel(name,a,b,r,col,n=22):
        return tube(name,[a,b],r,col,n=n,steps=1)
    chrome=('bccbd3',.29,.68);nickel=('708ea3',.34,.46);black=('1b334c',.39,.22)
    foot=ball('Foot',(0,-1.395,0),(1.05,.125,.632),'27445d',e=.2,n=32,m=14)
    ball('UpperCasting',(-.018,-1.316,0),(1.009,.092,.607),'7bb6c7',e=.274,n=32,m=14)
    ball('BaseLip',(0,-1.46,0),(1.056,.038,.633),nickel,e=.185,n=32,m=12)
    for x in [-.78,.76]:
        for z in [-.417,.417]:
            barrel('RubberFeet',(x,-1.562,z),(x,-1.46,z),.105,black,n=12)
    building('Stage',black,-.213,-.38,.0,1.438,.103,1.02)
    building('StageEdge',nickel,-.213,-.362,.51,1.394,.04,.018)
    for i in range(21):
        building('Scale','dae6f4',-.735+.047*i,-.363,.523,.005,.032 if i%5==0 else .018,.007)
    tube('Support',[(.435,-1.285,0),(.83,-1.041,-.024),(.903,-.64,-.023),(.944,.052,0),(.49,.661,0),(-.166,.73,0)],.178,'62a4bc',steps=8,n=22)
    tube('ArchInlay',[(.607,-1.19,.13),(.819,-1.007,.142),(.897,-.64,.15),(.909,.025,.163),(.478,.63,.169),(-.148,.693,.153)],.019,nickel,steps=9,n=8)
    building('Rack','436678',.624,-.481,0,.115,1.17,.22)
    for i in range(14):building('RackTooth',chrome,.567,-.975+.052*i,.004,.043,.018,.213)
    for sign in [-1,1]:
        for startZ,endZ,r,col in [(.057,.303,.226,nickel),(.221,.351,.213,black),(.344,.364,.16,chrome),(.363,.446,.108,black),(.441,.46,.08,'49647a')]:
            barrel('FocusKnob',(.824,-.203,startZ*sign),(.824,-.203,endZ*sign),r,col,28)
        for j in range(24):
            a=j*pi/12
            ball('Grip',(.824+.211*cos(a),-.203+.211*sin(a),.281*sign),(.011,.011,.058),'425b72',n=6,m=6,e=.54)
    startTube=V((-.321,.631,0));axis=V((-.494,.869,0))
    for a,b,r,c in [(0,.76,.145,'496981'),(.415,.453,.15,nickel),(.683,.749,.159,chrome),(.738,1.02,.176,black),(.842,.863,.18,nickel),(.965,1.092,.203,black),(1.092,1.098,.136,'0e2132'),(1.098,1.106,.111,'206b94')]:
        barrel('Eyepiece',startTube+a*axis,startTube+b*axis,r,c,28)
    ball('Head',(-.269,.61,.002),(.33,.304,.327),'7fbbcd',(.06,.01,.074),n=28,m=16,e=.467)
    barrel('NoseEnd',(-.315,.334,0),(-.315,.27,0),.33,nickel,30)
    barrel('Turret',(-.315,.275,0),(-.315,.189,0),.353,black,32)
    barrel('TurretRim',(-.315,.222,0),(-.315,.191,0),.357,chrome,32)
    for i,(side,band) in enumerate([(-1,'d94d3e'),(0,'edb82e'),(1,'2a8cb1')]):
        at=V((-.32+.22*side,.226,-.102 if side else .084))
        d=V((.423*side,-1,0)).normalized()*(.85 if side else 1.18)
        for a,b,r,c in [(0,.113,.112,chrome),(.11,.243,.096,nickel),(.21,.248,.099,band),(.248,.302,.084,chrome),(.3,.333,.066,black),(.333,.338,.042,'1a82a3')]:
            barrel('Objective',at+a*d,at+b*d,r,c,20)
    building('Slide','a0dfed',-.331,-.307,.04,.825,.035,.477)
    for x in [-.775,.169]:
        building('StageClip',chrome,x,-.288,.059,.048,.046,.606)
        barrel('Clamp',(x,-.267,-.165),(x,-.218,-.165),.059,black,14)
    ball('SlideSpecimen',(-.327,-.279,.04),(.111,.01,.077),'469669')
    for a,b,r,c in [(-.44,-.52,.22,nickel),(-.505,-.572,.249,black),(-.571,-.635,.171,nickel),(-1.226,-1.085,.28,black),(-1.098,-1.032,.231,chrome)]:
        barrel('Condenser',(-.323,a,0),(-.323,b,0),r,c)
    ball('Lamp',(-.323,-1.024,0),(.18,.068,.18),'fff5df',n=20,m=10)
    building('Switch',black,.581,-1.339,.61,.214,.119,.042)
    building('SwitchLED','82e8c1',.583,-1.344,.632,.116,.043,.014)
    save()
def other():
    digestion();kidney();microscope()
