"""A reserved place, just inside the last door."""
from atelier import *
import taproom as R, grand as G, transfer as E
def bloom(host,stem,sz,phase=0):
    colors=[surface('Rubied silk '+str(i),c,.091,.431,.189,c,.123) for i,c in enumerate(['c50726','dd1926','8e0719','af0311','ad0c24','840e18'])]
    center=empty('Full blown',stem,host,(.281,-.22,phase))
    center.scale=(sz,)*3
    for j in range(29):
        a=2.39996*j; w=(j+.64)/29
        height=.734-.487*w
        size=.15+.841*w**.841
        radius=.861-.414*w
        vs=[]
        for v in range(8):
            t=v/7.
            for i in range(15):
                s=i/7.-1
                phi=a+s*radius*(.351+.649*t)+.77*(1-t)
                r=size*(.179+.821*t**1.274)*(1-.261*s*s)
                z=height+.241*t+.087*sin(pi*t)-.229*s*s*t+.046*cos(4*s+j)
                vs.append((r*cos(phi),r*sin(phi),z))
        fs=[(i,i+1,i+16,i+15)for v in range(7)for i in range(15*v,15*v+14)]
        mesh('Damask petals',vs,fs,colors[(j*7+1)%6],parent=center,smooth=True)
        if j%3==0:tube('Gilded edge',vs[-15:],.006,R.metal,center,res=1)
def table():
    R.materials()
    obj=E.kit('Reservation',(14.959,3.523,.972),(0.,.0,-pi/2))
    dim=R.blacklead;gold=R.metal;eb=G.jasper;key=R.champ
    # Low, engraved tent card
    p=empty('For tonight',(-.373,.016,.0),obj,(.0,.0,pi*.5-.114))
    rounded('Blackened base',(.0,.011,.006),.641,.144,.04,.012,eb,.002,p)
    rounded('Trim',(.0,.011,.013),.611,.132,.033,.006,gold,.001,p)
    body=empty('Console',(.0,.002,.098),p,(-.147,0,0))
    rounded('Bevel',(.0,.0,.0),.586,.158,.021,.018,gold,.003,body,(pi/2,0.,.0))
    rounded('Black enamel',(.0,-.009,.0),.564,.136,.018,.005,eb,.001,body,(pi/2,0.,.0))
    for s in [-1.,1.]:
        block('Incised border',(.0,-.012,s*.057),(.516,.003,.002),key,.0007,par=body)
        block('Incised border',(s*.263,-.012,.0),(.002,.003,.104),key,.0007,par=body)
        oval('Rivet',(s*.244,-.014,.0),.006,gold,body,res=12)
        for sign in [-1,1]:
            tube('Corner',[(s*.214,-.013,sign*.056),(s*.242,-.013,sign*.046),(s*.253,-.013,sign*.034),(s*.262,-.013,sign*.026)],.002,gold,body,res=2)
    name=E.element(surface('Gilded name','ffdf87',.776,.247,.352,'ffbd5a',.642),group=24)
    text3('KING’S TABLE',(.0,-.013,.003),.073,name,par=body,width=.432,b=.00054,deep=.0015)
    # Brass bud vase, a single signature rose and three curling leaves.
    cup=empty('The first flower',(-.259,-.586,.0),obj)
    lathe('Fluted bronze',(.0,.0,.0),[(.058,.0),(.064,.011),(.059,.018),(.036,.031),(.034,.053),(.049,.114),(.018,.154),(.019,.199),(.027,.213),(.029,.224),(.024,.234),(.018,.232),(.016,.206)],gold,57,par=cup,flutes=19,depth=.004)
    for r,z,w in [(.061,.013,.003),(.036,.04,.003),(.048,.119,.002),(.027,.221,.0024)]:ring('Lip',(.0,.0,z),r,w,key,cup,res=57)
    fern=R.surface('Rose leaves','174d19',.12,.28,.24)
    top=(.013,.033,.357)
    tube('Stem',[(.0,.0,.186),(.004,.002,.228),(.013,.014,.311),top],.0031,fern,cup,res=2)
    for k in range(4):
        a=.136+2.39875*k; z=.248+.021*k
        def point(x,y,h):return (.006+x*cos(a)-y*sin(a),.015+x*sin(a)+y*cos(a),z+h)
        verts=[]
        for i in range(9):
            u=i/8.
            for j in [-1,0,1]:verts.append(point(.102*u,.029*j*sin(u*pi),.032*sin(u*pi)+.027*u-abs(j)*.012*sin(u*pi)))
        mesh('Lance',verts,[(n,n+1,n+4,n+3) for i in range(8)for n in (3*i,3*i+1)],fern,parent=cup,smooth=True)
        tube('Vein',verts[1::3],.00081,key,cup,res=1)
    bloom(cup,top,.074)
    for i in range(6):
        x=.031+.147*cos(2.431*i);y=.051+.122*sin(i*2.39)
        vs=[(x,y,.001)]
        for j in range(10):
            a=j*tau/10
            vs.append((x+.016*cos(a),y+.021*sin(a),.003+.002*cos(2.*a)))
        mesh('Fallen petal',vs,[(0,j+1,(j+1)%10+1) for j in range(10)],R.ruby,parent=cup)
    # A low amber cut glass and two matte brass coasters.
    holder=empty('Nightcap',(-.041,.653,.0),obj)
    cyl('Coaster',(.0,.0,.006),.121,.012,dim,.003,par=holder,res=60)
    for r in [.079,.103,.114]:ring('Engraved',(.0,.0,.013),r,.002,key,holder,res=57)
    p=empty('Glass',(.003,-.007,.014),holder)
    outer=E.kit('CutGlass',parent=p)
    lathe('Facets',(.0,.0,.0),[(.062,.002),(.065,.006),(.066,.019),(.064,.024),(.068,.097),(.069,.112),(.071,.136),(.069,.143),(.066,.144),(.063,.141),(.062,.135),(.053,.029)],R.glassware,96,par=outer,flutes=16,depth=.024,faceted=True)
    for i in range(16):
        f=lambda a,y,h:(y*sin(a*tau/16),y*cos(a*tau/16),h)
        tube('Crosshatch',[f(i,.064,.022),f(i+.543,.068,.052),f(i+1,.067,.077)],.0013,R.glassware,outer,res=1)
        tube('Crosshatch',[f(i,.064,.022),f(i-.543,.068,.052),f(i-1,.067,.077)],.0013,R.glassware,outer,res=1)
    for z,r in [(.009,.068),(.022,.061),(.132,.069),(.142,.068)]:
        ring('Burnished rim',(.0,.0,z),r,.0014,key,p,res=52)
    cyl('Cognac',(.0,.0,.065),.059,.078,E.element(surface("Honey",'782303',.371,.113,.614,'ed4908',.438),group=25),.002,par=p,res=50)
    chill=E.element(surface("Melting ice",'fdba7d',.347,.131,.826,'f48444',.136),group=26)
    for i in range(3):
        a=i*2.0943
        block('Ice',(.029*cos(a),.029*sin(a),.111),(.042,.038,.037),chill,.006,(.21,.51,a),p,4)
    for i in range(23):
        a=i*2.3999;z=.037+.08*((i*.431)%1)
        oval('Condensation',((.063+.04*z)*cos(a),(.063+.04*z)*sin(a),z),(.0019,.0019,.0034),R.glassware,outer,res=7)
    # The gold dial over the street returns as the small centre medallion.
    dial=E.kit('Medallion',(.0,.0,.009),parent=obj)
    brand=E.element(surface('Royal enamel','d49545',.812,.29,.331,'ffa21f',.164),group=23)
    for r,w in [(.105,.001),(.119,.002),(.127,.001)]:ring('Outline',(0.,0.,0.),r,w,brand,dial,res=97)
    for j in range(14):
        a=tau*j/14
        def place(r,w=.0):return (r*cos(a)-w*sin(a),r*sin(a)+w*cos(a),.0019)
        form=[place(.041),place(.082,.012),place(.107),place(.082,-.012)]
        tube('Fan',form,.0017,brand,dial,True,res=2)
        oval('Dimple',place(.112),.0025,brand,dial,res=7)
    cyl('Disk',(0.,0.,.0022),.037,.003,brand,.001,par=dial,res=57)
    text3('K',(.0,.0,.004),.048,dim,par=dial,rot=(.0,.0,pi/2),deep=.00038,b=.00018)
    return obj
