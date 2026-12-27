"""Móveis e objetos paramétricos. Origem no centro do fundo (peças de encostar) ou no centro (peças soltas); frente para -y.
Exemplo: with at(.03,1.16,0,90): sofa(2.08,.92)   -> sofá encostado na parede x=0, olhando para +x"""
from cena_lib import *
from shapely.geometry import Polygon, box as sbox, LineString
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
WHITE=paint('#efebe3'); CEIL=paint('#f7f5f1',.85,.01); TRIM=flat('#f4f1ea',.4); BLACK=metal('#1a1918',.42,.6); OAK=wood('oak','z'); OAKX=wood('oak','x'); OAKY=wood('oak','y'); DARK=flat('#171513',.6); VERDE=flat('#98a08e',.42)
def polys(g): return [g] if g.geom_type=='Polygon' else [p for p in getattr(g,'geoms',[]) if p.geom_type=='Polygon' and p.area>2e-5]
def extr(g,z0,z1,mat,capmat=None,cap=True):
    for p in polys(g):
        p=orient(p.simplify(.0005)); rings=[list(p.exterior.coords)[:-1]]+[list(i.coords)[:-1] for i in p.interiors]; V=[];F=[];I=[];o=0
        for r in rings:
            n=len(r); V+=[(x,y,z0) for x,y in r]+[(x,y,z1) for x,y in r]
            for i in range(n): j=(i+1)%n; F.append((o+i,o+j,o+n+j,o+n+i)); I.append(0)
            o+=2*n
        if cap:
            flatv=[]; mp=[]; o=0
            for r in rings: n=len(r); flatv.append([Vector((x,y,0)) for x,y in r]); mp+=[(o+i,o+n+i) for i in range(n)]; o+=2*n
            for tri in tessellate_polygon(flatv):
                a,b,c=tri; pa,pb,pc=[V[mp[k][0]] for k in tri]; ccw=((pb[0]-pa[0])*(pc[1]-pa[1])-(pc[0]-pa[0])*(pb[1]-pa[1]))>0
                t=(a,b,c) if ccw else (c,b,a); F.append(tuple(mp[k][1] for k in t)); I.append(1); F.append(tuple(mp[k][0] for k in t[::-1])); I.append(1)
        mobj(V,F,mat,mats=[mat,capmat or mat],idx=I,name='extr')
def rod(room,gaps=(),h=.07,t=.012,z=0,mat=None):
    s=room.boundary.buffer(t,cap_style=2,join_style=2).intersection(room)
    for g in gaps: s=s.difference(g)
    extr(s,z,z+h,mat or TRIM)
def janela(b,z0,z1,n=2,axis='x',fm=None,gl=None,f=.045,dep=.06,mul=True,off=0,sill=True,tr=None):
    fm=fm or BLACK; gl=gl or pane(); x0,y0,x1,y1=b.bounds
    if axis=='x': c=(y0+y1)/2+off; L0,L1=x0,x1; put=lambda a,b_,za,zb,d0,d1,m,bv=.002: bx(a,c+d0,za,b_,c+d1,zb,m,bv)
    else: c=(x0+x1)/2+off; L0,L1=y0,y1; put=lambda a,b_,za,zb,d0,d1,m,bv=.002: bx(c+d0,a,za,c+d1,b_,zb,m,bv)
    d=dep/2
    put(L0,L1,z0,z0+f,-d,d,fm); put(L0,L1,z1-f,z1,-d,d,fm); put(L0,L0+f,z0+f,z1-f,-d,d,fm); put(L1-f,L1,z0+f,z1-f,-d,d,fm)
    zt=z1-f
    if tr: put(L0+f,L1-f,tr,tr+f,-d,d,fm); zt=tr
    w=(L1-L0-2*f)/n
    for i in range(n):
        a=L0+f+i*w; o=.012*(1 if i%2 else -1)
        for q in ((a,a+.035,z0+f+.035,zt-.035),(a+w-.035,a+w,z0+f+.035,zt-.035),(a,a+w,z0+f,z0+f+.035),(a,a+w,zt-.035,zt)): put(q[0],q[1],q[2],q[3],o-.012,o+.012,fm,.001)
    put(L0+f,L1-f,z0+f,z1-f,-.002,.002,gl,0)
def cobogo(b,z0=1.62,z1=2.24):
    """cobogó original: blocos com furo redondo"""
    x0,y0,x1,y1=b.bounds; m=flat('#efe9dc',.8); nx=10; nz=3; w=(x1-x0)/nx; h=(z1-z0)/nz; N=28; r=.072
    for i in range(nx):
        for j in range(nz):
            cx=x0+w*(i+.5); cz=z0+h*(j+.5); V=[];F=[]
            sq=[]
            for k in range(N):
                a=2*math.pi*k/N; c,s=math.cos(a),math.sin(a); q=1/max(abs(c)/(w/2-.002),abs(s)/(h/2-.002)); sq.append((cx+c*q,cz+s*q))
            ci=[(cx+r*math.cos(2*math.pi*k/N),cz+r*math.sin(2*math.pi*k/N)) for k in range(N)]; ci2=[(cx+(r+.018)*math.cos(2*math.pi*k/N),cz+(r+.018)*math.sin(2*math.pi*k/N)) for k in range(N)]
            for yy in (y0+.035,y1-.035): V+=[(x,yy,z) for x,z in sq]
            for yy in (y0+.045,y1-.045): V+=[(x,yy,z) for x,z in ci]
            for yy in (y0+.035,y1-.035): V+=[(x,yy,z) for x,z in ci2]
            for k in range(N):
                l=(k+1)%N; F+=[(k,l,4*N+l,4*N+k),(4*N+k,4*N+l,2*N+l,2*N+k),(N+l,N+k,5*N+k,5*N+l),(5*N+l,5*N+k,3*N+k,3*N+l),(2*N+k,2*N+l,3*N+l,3*N+k)]
            mobj(V,F,m,name='cobogo')
    bx(x0,y0+.04,z0,x1,y1-.04,z0+.004,m,0)
def fronts(x0,x1,y,z0,z1,spec,mat,hm=None,gap=.0035,t=.019,htype='bar'):
    """frentes de armário; spec=[(peso,'d'|'g3'|'g2'|'v')]"""
    hm=hm or BLACK; tot=sum(s[0] for s in spec); x=x0
    for wgt,k in spec:
        w=(x1-x0)*wgt/tot; a,b=x+gap/2,x+w-gap/2
        rows=[(z0,z1)]
        if k[0]=='g': n=int(k[1:]); hs=[1]*n if n!=3 else [.62,1,1.05]; s=sum(hs); q=z1; rows=[]
        if k[0]=='g':
            for h in hs: hh=(z1-z0)*h/s; rows.append((q-hh+gap/2,q-gap/2)); q-=hh
        for (p,q_) in rows:
            bx(a,y-t,p,b,y,q_,mat,.0012)
            if htype=='bar':
                if k[0]=='g': cx=(a+b)/2; bx(cx-.08,y-t-.016,q_-.004,cx+.08,y-t+.004,q_+.001,hm,.001); bx(cx-.08,y-t-.016,q_-.022,cx+.08,y-t-.012,q_+.001,hm,.001)
                else:
                    s=1 if k.endswith('l') else -1; xx=(b-.03) if s>0 else (a+.03); 
                    if z0>1.2: bx(xx-.006,y-t-.022,p+.03,xx+.006,y-t-.012,p+.19,hm,.002); bx(xx-.004,y-t-.014,p+.05,xx+.004,y-t,p+.058,hm,0); bx(xx-.004,y-t-.014,p+.162,xx+.004,y-t,p+.17,hm,0)
                    else: bx(xx-.006,y-t-.022,q_-.19,xx+.006,y-t-.012,q_-.03,hm,.002); bx(xx-.004,y-t-.014,q_-.17,xx+.004,y-t,q_-.162,hm,0); bx(xx-.004,y-t-.014,q_-.058,xx+.004,y-t,q_-.05,hm,0)
        x+=w
def base(x0,x1,d,z1,spec,mat,z0=.10,toe=.05,side=True,hm=None,htype='bar'):
    bx(x0+.002,-d+.02,z0,x1-.002,-.002,z1,mat if side else DARK,.001); bx(x0+.004,-d+.03,z0+.004,x1-.004,-d+.019,z1-.002,DARK,0); bx(x0+.01,-d+toe+.02,0,x1-.01,-.01,z0,DARK,0); fronts(x0,x1,-d+.019,z0+.002,z1-.004,spec,mat,hm,htype=htype)
def ripado(x0,x1,z0,z1,mat=None,w=.028,g=.014,t=.022,y=0,back=None,axis='x'):
    n=int((x1-x0+g)/(w+g)); s=(x1-x0-n*(w+g)+g)/2; bx(x0,y-.008,z0,x1,y,z1,back or flat('#2b211a',.8),0)
    for i in range(n): a=x0+s+i*(w+g); bx(a,y-.008-t,z0,a+w,y-.008,z1,mat or OAK,.0018)
def livros(x,y,z,n=6,seed=1,h=.22,d=.16,lean=True,pal=('#e8dfcf','#b4623f','#8b9a7f','#2f2c28','#d8b48c','#f3eee5','#6b7565')):
    r=random.Random(seed); X=x
    for i in range(n):
        w=r.uniform(.016,.040); hh=h*r.uniform(.80,1.08); dd=d*r.uniform(.85,1.05); c=r.choice(pal); bx(X,y-dd,z,X+w,y,z+hh,flat(c,.65),.0025); bx(X+.002,y-dd+.003,z+.003,X+w-.002,y-.002,z+hh+.0004,flat('#efe8da',.9),0); X+=w+.0012
    return X
def livros_deitados(x,y,z,n=3,seed=1,w=.26,d=.19,rz=8,pal=('#e8dfcf','#b4623f','#8b9a7f','#2f2c28','#d8b48c')):
    r=random.Random(seed); q=z
    for i in range(n):
        h=r.uniform(.018,.034); s=1-.08*i
        with at(x,y,q,rz+r.uniform(-7,7)): bx(-w/2*s,-d/2*s,0,w/2*s,d/2*s,h,flat(pal[(seed+i)%len(pal)],.6),.002); bx(-w/2*s+.004,-d/2*s-.0004,.003,w/2*s+.0004,d/2*s+.0004,h-.003,flat('#f1ebdf',.9),0)
        q+=h
    return q
def vaso(x,y,z,k='bojo',c='#efe8dc',s=1.0,rough=.7):
    P={'bojo':[(0,0),(.045,0),(.07,.03),(.085,.09),(.075,.15),(.04,.195),(.03,.215),(.034,.235),(.027,.235),(.024,.21),(0,.20)],'alto':[(0,0),(.05,0),(.055,.02),(.06,.15),(.05,.28),(.032,.34),(.036,.36),(.03,.36),(.026,.33),(0,.3)],'cil':[(0,0),(.05,0),(.052,.004),(.052,.19),(.049,.192),(.046,.19),(.046,.02),(0,.02)],'baixo':[(0,0),(.05,0),(.09,.03),(.10,.07),(.085,.11),(.06,.125),(.054,.12),(.075,.10),(0,.09)]}[k]
    return lathe([(a*s,b*s) for a,b in P],flat(c,rough) if isinstance(c,str) else c,56,x,y,z)
def ramos(x,y,z,n=7,L=.55,seed=3,mat=None,leaf=.05,spread=.32,W=.55,st='#6e6a45',den=.045):
    r=random.Random(seed); items=[]; S=flat(st,.7)
    for k in range(n):
        a=k*2.399+r.uniform(-.4,.4); l=L*r.uniform(.7,1.1); sp=spread*r.uniform(.5,1.2); pts=[Vector((x+math.cos(a)*sp*l*t**1.5,y+math.sin(a)*sp*l*t**1.5,z+l*t*(1-.10*t*sp*3))) for t in [i/7 for i in range(8)]]; tube(pts,.0016,S)
        m=int(l*.75/den)
        for i in range(m):
            t=.28+.72*i/m; q=t*7; i0=min(6,int(q)); p=pts[i0].lerp(pts[i0+1],q-i0); b=i*2.4+k; s=leaf*r.uniform(.7,1.15)*(1.1-.4*t); items.append((p,(math.cos(b)*.8,math.sin(b)*.8,.55),(0,0,1),s,s*W,.5,.2))
        items.append((pts[-1],(math.cos(a)*.4,math.sin(a)*.4,1),(math.cos(a+1),math.sin(a+1),0),leaf,leaf*W,.3,.2))
    _leaves(items,sh_ov,mat or leafm('#6d7f55','#a3b08a',.55,.3),nu=3,nv=5)
def capim(x,y,z,n=26,L=.65,seed=5,c1='#c9ab7c',c2='#e6d3ae',spread=.35):
    r=random.Random(seed); items=[]; S=flat('#c6ab7d',.8)
    for k in range(n):
        a=r.uniform(0,6.28); l=L*r.uniform(.7,1.1); sp=spread*r.uniform(.1,1.1); pts=[Vector((x+math.cos(a)*sp*l*t**1.8,y+math.sin(a)*sp*l*t**1.8,z+l*t)) for t in [i/6 for i in range(7)]]; tube(pts,.0011,S)
        d=(pts[-1]-pts[-2]).normalized()
        for i in range(26): b=i*2.4; t=i/26; p=pts[-1]+d*(.17*t-.10); items.append((p,(math.cos(b)*.45+d.x,math.sin(b)*.45+d.y,1.0*d.z),(math.cos(b+1),math.sin(b+1),0),.055*(1-.4*t),.010,.6,.1))
    _leaves(items,sh_ov,leafm(c1,c2,.8,.4),nu=3,nv=4)
def tigela(x,y,z,r=.15,h=.08,c='#efe8dc',m=None): return lathe([(0,0),(r*.4,0),(r*.45,.006),(r*.8,h*.45),(r,h),(r-.006,h),(r*.76,h*.48),(r*.4,.014),(0,.012)],m or flat(c,.5),56,x,y,z)
def frutas(x,y,z,n=7,seed=1,r=.034,cols=('#d9b32c','#c7a01e','#8aa23a'),R0=.075):
    q=random.Random(seed)
    for i in range(n):
        a=i*2.4; k=(R0*math.sqrt((i%6+.3)/6)); zz=z+r*(1.0 if i<6 else 2.25); c=q.choice(cols); 
        with at(x+k*math.cos(a),y+k*math.sin(a),zz,q.uniform(0,360),q.uniform(0,180)): lathe([(0,-r*1.18),(r*.25,-r*1.1),(r*.7,-r*.75),(r,-r*.1),(r*.93,r*.45),(r*.55,r*.92),(r*.18,r*1.1),(0,r*1.2)],flat(c,.42),28)
def tabua(x,y,z,w=.28,h=.42,rz=0,lean=9,mat=None,t=.02):
    """tábua apoiada na parede (parede atrás em +y)"""
    with at(x,y,z,rz,-lean): ob=prism(rrect(w,h,.035,8,0,h/2),-t/2,t/2,mat or wood('walnut','y')); bevel(ob,.003); ob.matrix_world=ob.matrix_world@Matrix.Rotation(rad(90),4,'X')
def garrafa(x,y,z,c='#2f3a24',h=.29,r=.036,glassy=True):
    m=glass(c,.0) if glassy else flat(c,.35); lathe([(0,0),(r-.003,0),(r,.004),(r,h*.58),(r*.85,h*.67),(r*.40,h*.76),(r*.36,h*.95),(r*.44,h*.955),(r*.44,h),(0,h)],m,36,x,y,z)
def taca(x,y,z,s=1.0,vinho=None):
    p=[(0,.002),(.034,.002),(.034,.0),(.006,.007),(.0035,.02),(.0035,.085),(.012,.098),(.034,.125),(.040,.155),(.036,.20),(.0345,.20),(.0385,.155),(.0325,.127),(.010,.101),(0,.100)]; lathe([(a*s,b*s) for a,b in p],glass(),40,x,y,z)
    if vinho: lathe([(0,.1015*s),(.010*s,.1025*s),(.031*s,.1275*s),(.0365*s,.147*s),(0,.147*s)],glass(vinho,.0),36,x,y,z)
def copo(x,y,z,r=.034,h=.10,m=None): lathe([(0,.0),(r*.86,0),(r,h),(r-.0018,h),(r*.86-.002,.008),(0,.008)],m or glass(),36,x,y,z)
def xicara(x,y,z,c='#efe8dc',r=.038,h=.07): lathe([(0,0),(r*.7,0),(r*.95,.02),(r,h),(r-.003,h),(r*.9,.022),(0,.012)],flat(c,.45),36,x,y,z); cyl(x,y,z+h*.75,z+h*.76,r*.95,flat('#3a2418',.2),seg=28)
def vela(x,y,z,r=.035,h=.09,lit=False): cyl(x,y,z,z+h,r,flat('#efe4cf',.6)); tube([(x,y,z+h),(x,y,z+h+.008)],.001,DARK)
def prato(x,y,z,r=.135,c='#f3eee4'): lathe([(0,.004),(r*.6,.004),(r*.68,.008),(r,.018),(r,.021),(r*.67,.011),(0,.007)],flat(c,.4),64,x,y,z)
def manta(x,y,z,w,L1,L2,mat,rz=0,folds=5,seed=1,t=.012):
    """manta dobrada caindo pela borda: corre em x (w), desce em -y. L1 deitado, L2 pendurado"""
    n=30; m=34; V=[];F=[]; r=random.Random(seed); ph=r.uniform(0,6); Rr=.035
    path=[]; 
    for j in range(m+1):
        s=(L1+L2)*j/m
        if s<L1: path.append((-s,0.0,0))
        else:
            q=s-L1; a=min(q/Rr,math.pi/2); path.append((-L1-Rr*math.sin(a),-Rr*(1-math.cos(a))-(max(0,q-Rr*math.pi/2)),1))
    for j,(py,pz,fl) in enumerate(path):
        for i in range(n+1):
            u=i/n; k=j/m; wv=math.sin(u*folds*6.28+ph+k*1.2)*(.004+.012*k)+.004*math.sin(u*31+k*9); V.append(((u-.5)*w*(1-.03*k)+.006*math.sin(k*7+u*5),py-(wv if fl else 0),pz+(0 if fl else abs(wv)+.002)))
    for j in range(m):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+n+1,a+n+2,a+1))
    with at(x,y,z,rz): ob=mobj(V,F,mat,True,'manta')
    s=ob.modifiers.new('s','SOLIDIFY'); s.thickness=t; s.offset=1; return ob
def manta_braco(xc,w,y0,y1,zt,din,dout,mat):
    """manta dobrada sobre o braço do sofá, caindo dos dois lados"""
    P=[]; r=.045; e=.012
    for k in range(7): P.append((y0-e,zt-r-din*(1-k/6)))
    for k in range(1,8): a=math.pi/2*k/7; P.append((y0-e+r*(1-math.cos(a)),zt-r+r*math.sin(a)+e*.5))
    for k in range(1,6): P.append((y0-e+r+(y1-y0+2*e-2*r)*k/6,zt+e*.5))
    for k in range(8): a=math.pi/2*k/7; P.append((y1+e-r+r*math.sin(a),zt-r+r*math.cos(a)+e*.5))
    for k in range(1,17): P.append((y1+e,zt-r-dout*k/16))
    n=34; V=[];F=[]; m=len(P)
    for j,(y,z) in enumerate(P):
        k=max(0,(j-m+16)/16)
        for i in range(n+1): u=i/n; f=math.sin(u*31+1.1)*(.003+.010*k)+.004*math.sin(u*13+j*.12); V.append((xc-w/2+w*u*(1-.02*k),y+f*(1 if y>y0+.05 else -.4),z+(.003*math.sin(u*22) if k==0 else .010*math.sin(u*9)*k)))
    for j in range(m-1):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    ob=mobj(V,F,mat,True,'manta'); s=ob.modifiers.new('s','SOLIDIFY'); s.thickness=.010; s.offset=1
def sofa(w=2.08,d=.92,m=None,seatn=2,cus=()):
    m=m or fabric('#d9cfbf','#cabfad',b=.45); a=.17; bk=.20
    for x in (-w/2+.10,w/2-.10):
        for y in (-.10,-d+.10): cyl(x,y,0,.12,.018,wood('walnut','z'),.013)
    with at(0,-d/2,.11): cushion(w-.02,d-.02,.17,m,.025,.0,.001,seed=1)
    for s in (-1,1):
        with at(s*(w/2-a/2),-d/2,.115): cushion(a,d,.47,m,.055,.006,.0025,seed=3+s)
    with at(0,-bk/2,.24): cushion(w-2*a+.02,bk,.52,m,.06,.004,.002,seed=7)
    sw=(w-2*a)/seatn
    for i in range(seatn):
        cx=-w/2+a+sw*(i+.5)
        with at(cx,-d/2-.075,.275): cushion(sw-.006,d-bk+.03,.17,m,.045,.020,.004,seed=10+i,n=18)
        with at(cx,-bk-.10,.445,0,-13): cushion(sw-.012,.17,.42,m,.065,.012,.007,seed=20+i,n=18,ws=5)
    for (px,pz,sz,rot,mt,sd) in cus:
        with at(px,-bk-.245,.45+sz*.48,0,0,0):
            with at(0,0,0,rot,72): pillow(sz,sz,.17,mt,sd)
def cadeira(m1=None,seat=None,back='cane'):
    """cadeira de jantar; origem no centro do assento no chão; frente -y"""
    w=.46; d=.45; o=m1 or wood('oak','z'); s=seat or boucle('#e4dbcc','#cdc1ae')
    for sx in (-1,1):
        leg((sx*.195,-.195,.44),(sx*.215,-.215,0),.016,.011,o); tube([(sx*.215,.235,0),(sx*.20,.205,.25),(sx*.197,.20,.44),(sx*.20,.225,.62),(sx*.195,.265,.82)],.0145,o,bez=True); tube([(sx*.20,-.198,.39),(sx*.20,.20,.39)],.011,o)
    tube([(-.20,-.198,.40),(.20,-.198,.40)],.012,o); tube([(-.197,.20,.40),(.197,.20,.40)],.012,o)
    with at(0,0,.425): cushion(w,d,.055,s,.025,.012,.001,seed=2)
    # encosto curvo
    def arc(z,y,r=.0125): tube([(-.195,y,z),(-.10,y+.028,z),(0,y+.036,z),(.10,y+.028,z),(.195,y,z)],r,o,bez=True)
    arc(.80,.262,.016); arc(.585,.216,.012)
    n=12; V=[];F=[]
    for i in range(n+1):
        u=-1+2*i/n; bow=.036*(1-u*u); V+=[(u*.19,.218+bow,.59),(u*.19,.26+bow,.80)]
    for i in range(n): F.append((2*i,2*i+2,2*i+3,2*i+1))
    ob=mobj(V,F,cane() if back=='cane' else s,True)
def mesa_retangular(x0,y0,x1,y1,h=.75,m=None,pe=None,t=.038):
    m=m or wood('oak','x',.36); pe=pe or wood('oak','z'); bx(x0,y0,h-t,x1,y1,h,m,.007,3)
    for x,s in ((x0+.14,-1),(x1-.14,1)):
        for y,q in ((y0+.10,-1),(y1-.10,1)): leg((x,y,h-t),(x+.06*s,y+.02*q,0),.027,.018,pe)
def pendente_palha(x,y,zc,zt,r=.24,h=.22,c='#dcc199',power=15):
    if not CFG['luminarias']: return
    t=NT('palha'); v=t.obj(); s=t.sep(v); ang=t.math('ARCTAN2',s[1],s[0]); w=t.math('SINE',t.math('MULTIPLY',ang,90)); w2=t.math('SINE',t.math('MULTIPLY',s[2],620)); k=t.math('MULTIPLY',w,w2); c0=t.mix(t.math('ADD',t.math('MULTIPLY',k,.5),.5),'#a98a5e',c); b=t.bsdf(c0,.7,normal=t.bump(k,.8,.003)); tl=t.n('ShaderNodeBsdfTranslucent'); t.l(c0,tl.inputs[0]); mx=t.n('ShaderNodeMixShader'); mx.inputs[0].default_value=.35; t.l(b,mx.inputs[1]); t.l(tl.outputs[0],mx.inputs[2]); mat=t.done(mx.outputs[0])
    with at(x,y,zc): lathe([(.035,h),(r*.45,h*.93),(r*.78,h*.62),(r*.95,h*.25),(r,0),(r-.006,0),(r*.94,h*.24),(r*.76,h*.60),(r*.44,h*.905),(.03,h*.97)],mat,64); cyl(0,0,h-.02,h+.05,.03,BLACK); 
    with at(x,y,zc): lathe([(0,.02),(.03,.03),(.047,.07),(.03,.11),(.014,.13),(0,.13)],glow('#ffe6c6',14),28)
    tube([(x,y,zc+h+.04),(x,y,zt)],.0025,BLACK); cyl(x,y,zt-.025,zt,.055,BLACK); point(x,y,zc+.03,power,'#ffe0bd',.045)
def luminaria_mesa(x,y,z,h=.44,c='#efe6d6',base='#b4623f',power=7):
    lathe([(0,0),(.06,0),(.075,.03),(.07,.10),(.03,.17),(.016,.20),(.012,h*.62),(0,h*.62)],flat(base,.6),48,x,y,z)
    t=NT('cup'); b=t.bsdf(c,.9); tl=t.n('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=col('#f5dfbd'); mx=t.n('ShaderNodeMixShader'); mx.inputs[0].default_value=.55; t.l(b,mx.inputs[1]); t.l(tl.outputs[0],mx.inputs[2]); mat=t.done(mx.outputs[0])
    lathe([(.145,h*.54),(.115,h),(.113,h),(.143,h*.54)],mat,56,x,y,z); point(x,y,z+h*.75,power,'#ffc98f',.04)
def luminaria_piso(x,y,h=1.55,dx=-.35,dy=0,power=16):
    cyl(x,y,0,.022,.14,BLACK); tube([(x,y,.02),(x,y,h-.25),(x+dx*.25,y+dy*.25,h),(x+dx*.75,y+dy*.75,h+.02),(x+dx,y+dy,h-.06)],.009,BLACK,bez=True)
    t=NT('cupp'); b=t.bsdf('#efe5d3',.9); tl=t.n('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=col('#f7e2c2'); mx=t.n('ShaderNodeMixShader'); mx.inputs[0].default_value=.5; t.l(b,mx.inputs[1]); t.l(tl.outputs[0],mx.inputs[2]); mat=t.done(mx.outputs[0])
    with at(x+dx,y+dy,h-.34): lathe([(.17,0),(.10,.26),(.098,.26),(.168,0)],mat,56); lathe([(0,.05),(.03,.07),(.035,.11),(.015,.15),(0,.15)],glow('#ffd8a6',10),24); point(0,0,.09,power,'#ffcb92',.05)
def tv(w=1.23,h=.70,on=True):
    """centro em 0,0; parede atrás em y=0"""
    bx(-w/2,-.045,-h/2,w/2,-.012,h/2,flat('#0d0d0e',.35),.004); uvplane((-w/2+.008,-.0455,-h/2+.012),(1,0,0),(0,0,1),w-.016,h-.022,flat('#050507',.07,0,.6)); bx(-.2,-.012,-.15,.2,0,.15,BLACK,0)
def porta(b,z1=2.10,axis='x',mat=None,side=1,hx=None,frame_=.055,yy=0,fm=None):
    """folha fechada com batente; b=vão"""
    x0,y0,x1,y1=b.bounds; m=mat or wood('oak','z'); fm=fm or m
    if axis=='x':
        for a,b_ in ((x0,x0+.03),(x1-.03,x1)): bx(a,y0-.008,0,b_,y1+.008,z1-.03,fm,.001)
        bx(x0,y0-.008,z1-.03,x1,y1+.008,z1,fm,.002)
        for yy_ in (y0-.012,y1): 
            bx(x0-.045,yy_,0,x0+.012,yy_+.012,z1-.012,fm,.001); bx(x1-.012,yy_,0,x1+.045,yy_+.012,z1-.012,fm,.001); bx(x0-.045,yy_,z1-.012,x1+.045,yy_+.012,z1+.045,fm,.002)
        yc=yy or (y1-.045); bx(x0+.032,yc-.018,.006,x1-.032,yc+.018,z1-.033,m,.002)
        h=x1-.10 if side>0 else x0+.10
        for s in (1,-1): cyl_h(h,yc+s*.018,1.02,s,-side)
    else:
        for a,b_ in ((y0,y0+.03),(y1-.03,y1)): bx(x0-.008,a,0,x1+.008,b_,z1-.03,fm,.001)
        bx(x0-.008,y0,z1-.03,x1+.008,y1,z1,fm,.002)
        for xx in (x0-.012,x1): bx(xx,y0-.045,0,xx+.012,y0+.012,z1-.012,fm,.001); bx(xx,y1-.012,0,xx+.012,y1+.045,z1-.012,fm,.001); bx(xx,y0-.045,z1-.012,xx+.012,y1+.045,z1+.045,fm,.002)
        xc=(x0+x1)/2; bx(xc-.018,y0+.032,.006,xc+.018,y1-.032,z1-.033,m,.002)
def cyl_h(x,y,z,s,dx):
    """maçaneta preta"""
    with at(x,y,z,0,90 if s<0 else -90): cyl(0,0,0,.008,.026,BLACK)
    tube([(x,y,z),(x,y+s*.05,z),(x+dx*.02,y+s*.055,z),(x+dx*.13,y+s*.055,z)],.009,BLACK)
def trilho_cortina(x0,x1,y,z): bx(x0,y-.015,z-.02,x1,y+.015,z,TRIM,.002)
def bx_r(x,y,z,w,d,h,rz,mat):
    with at(x,y,z,rz): bx(-w/2,-d/2,-h/2,w/2,d/2,h/2,mat,.001)
def utensilios(x,y,z):
    r=random.Random(4)
    for k in range(5): a=k*1.3; tube([(x,y,z),(x+.045*math.cos(a),y+.03*math.sin(a),z+.21+.03*r.random())],.0045,wood('oak','z')); 
    for k in (0,2,4): a=k*1.3; 
    with at(x+.045,y,z+.23): cushion(.045,.012,.07,wood('oak','z'),.005,.002,0)
def refrig(x0,x1,h=1.83,d=.70):
    IN=inox(.30,'z','#bdbcb9'); bx(x0+.006,-d+.06,.03,x1-.006,-.02,h,flat('#4a4a4a',.5),.003); zs=.70
    for z0,z1 in ((.05,zs-.004),(zs+.004,h)): bx(x0+.006,-d,z0,x1-.006,-d+.055,z1,IN,.007,3)
    for z0,z1 in ((zs-.42,zs-.05),(zs+.05,zs+.60)): bx(x0+.035,-d-.028,z0,x0+.050,-d-.014,z1,inox(.2,'z'),.004); bx(x0+.038,-d-.016,z0+.03,x0+.047,-d+.002,z0+.05,inox(.2,'z'),0); bx(x0+.038,-d-.016,z1-.05,x0+.047,-d+.002,z1-.03,inox(.2,'z'),0)
def pao(x,y,z):
    with at(x,y,z,20): cushion(.17,.075,.055,crosta(),.026,.010,.004,seed=5,ws=22)
@memo
def crosta(): t=NT('pao'); v=t.obj(); n=t.noise(v,30,5,.6); return t.done(t.bsdf(t.ramp(n,[(.35,'#8a4f22'),(.6,'#c98a48')]),.7,normal=t.bump(n,.6,.004)))
def cyl_x(x,y,z):
    with at(x,y,z,0,90): cyl(0,0,-.012,0,.012,metal('#b08a4e',.3,1),seg=20)
def broad_pot(x,y): pot(.15,.30,flat('#a96a50',.8),x,y,0); broad(x,y,.27,34,.24,9,leafm('#2f5529','#5f8a42',.32,.28),.55,.07,.07)
def pendente_globo(x,y,zc,zt,r=.075,power=6):
    if not CFG['luminarias']: return
    tube([(x,y,zc+r),(x,y,zt)],.0022,BLACK); cyl(x,y,zt-.02,zt,.04,BLACK); cyl(x,y,zc+r-.012,zc+r+.05,.018,metal('#b08a4e',.3,1)); lathe([(r*math.sin(math.pi*i/20),r-r*math.cos(math.pi*i/20)-r) for i in range(21)],glow('#ffe0b8',7),40,x,y,zc); point(x,y,zc,power,'#ffcf9a',r)
def edredom(w,d,mat):
    """edredom com caimento lateral e dobra perto dos travesseiros"""
    nx,ny=90,80; V=[];F=[]; top=.585; over=.30; W=w/2+.02; y0=-.62; y1=-d-.02
    for j in range(ny+1):
        t=j/ny; s=t*(abs(y1-y0)+.26)
        for i in range(nx+1):
            u=-1+2*i/nx; a=u*(W+over); fall=0; X=a
            if abs(a)>W: q=abs(a)-W; r=.07; th=min(q/r,math.pi/2); X=math.copysign(W+r*math.sin(th),a); fall=r*(1-math.cos(th))+max(0,q-r*math.pi/2)
            L=abs(y1-y0); Y=y0-s; fy=0
            if s>L: q=s-L; r=.07; th=min(q/r,math.pi/2); Y=y1-r*math.sin(th); fy=r*(1-math.cos(th))+max(0,q-r*math.pi/2)
            f=max(fall,fy) if min(fall,fy)<.01 else (fall**1.6+fy**1.6)**(1/1.6)
            p=Vector((a*3.0,s*3.0,2.2)); wr=noise.noise(p)*.022+noise.noise(p*2.3)*.011+noise.noise(Vector((a*7+s*4,s*9,5)))*.006
            edge=1 if f<.02 else .5; dr=math.sin((s if fall>fy else a)*17+noise.noise(p)*3)*.013*min(1,f*8)
            Z=top+.035*(1-min(1,abs(a)/W)**4)*edge+wr*edge-f; 
            if fall>fy: X+=math.copysign(dr+.012,a)
            elif fy>0: Y-=dr+.012
            V.append((X,Y,max(Z,.12)))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; F.append((a,a+nx+1,a+nx+2,a+1))
    ob=mobj(V,F,mat,True,'edredom'); s=ob.modifiers.new('s','SOLIDIFY'); s.thickness=.035; s.offset=-1; ss=ob.modifiers.new('ss','SUBSURF'); ss.levels=ss.render_levels=1
    # dobra
    V=[];F=[];n=70
    for j in range(13):
        a=math.pi*j/12*1.0
        for i in range(n+1):
            u=-1+2*i/n; k=noise.noise(Vector((u*5,j*.3,9)))*.012; x=u*(W+.03); zf=0 if abs(u)<.97 else -.02; V.append((x,y0-.02+.0-(.17*(j/12) if j>3 else 0)+.045*math.sin(min(a*2,math.pi))*(1 if j<4 else 0),top+.050+.035*math.sin(a)+k+zf))
    for j in range(12):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+n+1,a+n+2,a+1))
    ob=mobj(V,F,fabric('#f3eee5','#ebe5d9',weave=800,b=.15,mott=.03),True,'dobra'); s=ob.modifiers.new('s','SOLIDIFY'); s.thickness=.03; s.offset=-1
def manta_cama(w,mat):
    n,m=80,22; V=[];F=[]; y0,y1=-1.42,-1.86; W=w/2+.045; over=.34
    for j in range(m+1):
        t=j/m
        for i in range(n+1):
            u=-1+2*i/n; a=u*(W+over); X=a; f=0
            if abs(a)>W: q=abs(a)-W; r=.08; th=min(q/r,math.pi/2); X=math.copysign(W+.02+r*math.sin(th),a); f=r*(1-math.cos(th))+max(0,q-r*math.pi/2)
            wr=noise.noise(Vector((a*3.0,(1.42+t*.44)*3.0,2.2)))*.020+math.sin(t*22+a*1.5)*.005; V.append((X+(math.copysign(math.sin(t*20)*.010+.02,a) if f>.02 else 0),y0+(y1-y0)*t+.02*math.sin(a*2.4),.585+.052+.035*(1-min(1,abs(a)/W)**4)+wr-f))
    for j in range(m):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+n+1,a+n+2,a+1))
    ob=mobj(V,F,mat,True,'manta'); s=ob.modifiers.new('s','SOLIDIFY'); s.thickness=.014; s.offset=1
def cadeira_escritorio():
    m=flat('#26282a',.55); mesh=fabric('#3b3f40','#2f3233',weave=380,b=.8)
    for k in range(5):
        a=rad(72*k+18); leg((0,0,.085),(.29*math.cos(a),.29*math.sin(a),.06),.020,.013,m); cyl(.29*math.cos(a),.29*math.sin(a)-.0,0,.055,.026,flat('#111',.4))
    cyl(0,0,.08,.42,.024,metal('#9a9a98',.25,1)); cyl(0,0,.08,.26,.034,m)
    with at(0,-.01,.42): cushion(.50,.48,.075,mesh,.035,.012,.001)
    for s in (-1,1): tube([(s*.20,.05,.42),(s*.29,.04,.44),(s*.29,.03,.62)],.012,m,bez=True); bx(s*.29-.035,-.14,.62,s*.29+.035,.12,.645,m,.01,3)
    tube([(0,.16,.42),(0,.27,.46),(0,.285,.70)],.018,m,bez=True)
    n=12; V=[];F=[]
    for j in range(13):
        t=j/12; z=.54+.56*t; hw=.23-.03*abs(t-.4)
        for i in range(n+1): u=-1+2*i/n; V.append((u*hw,.27+.05*t*t+.035*math.sin(t*3)-.055*u*u*1.0+.0,z))
    for j in range(12):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    ob=mobj(V,F,mesh,True); s=ob.modifiers.new('s','SOLIDIFY'); s.thickness=.022
def cushion_at(x,y,z,w,d,h,mat):
    with at(x,y,z): return cushion(w,d,h,mat,.012,.006,0)
def frame_solto(x,y,z,w,h,path):
    with at(x,y,z,180,8):
        frame(0,h/2,w,h,path,mat_w=.025,ft=.012,fd=.018)
def lumin_mesa_art(x,y,z):
    cyl(x,y,z,z+.018,.075,BLACK); tube([(x,y,z+.01),(x+.05,y+.02,z+.30),(x-.20,y-.06,z+.50)],.006,BLACK,smooth=False)
    with at(x-.22,y-.066,z+.46,0,0,-18): lathe([(.012,.07),(.05,.055),(.075,0),(.073,0),(.048,.052),(.01,.066)],BLACK,40); cyl(0,0,.012,.03,.03,glow('#ffe0b8',14)); spot(0,0,.0,7,'#ffd2a0',110)
def toalha(x,y,z,w,L):
    m=fabric('#a96a50','#9a5e46',weave=200,b=.9); V=[];F=[];n=16;M=30
    for j in range(M+1):
        s=(j/M-.5)*2*L*.75
        for i in range(n+1): u=i/n; V.append((x-w/2+w*u,y+(-.013 if s<0 else .013)*min(1,abs(s)*30)+.004*math.sin(u*14+s*6),z+.010-abs(s) if abs(s)>.01 else z+.012))
    for j in range(M):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    ob=mobj(V,F,m,True); s=ob.modifiers.new('s','SOLIDIFY'); s.thickness=.008
def cuba(x,y,z): lathe([(0,.0),(.12,0),(.155,.02),(.185,.12),(.178,.122),(.147,.026),(.02,.016),(0,.014)],flat('#f5f2ec',.12,0,.6),64,x,y,z)
def vaso_sanit(x,y):
    m=flat('#f6f4ef',.10,0,.6)
    with at(x,y,0): 
        ob=prism([(-.18,.01),(.18,.01),(.185,.30),(.165,.46),(.10,.55),(0,.575),(-.10,.55),(-.165,.46),(-.185,.30)],0,.40,m); bevel(ob,.03,4); ob=prism([(-.185,.10),(.185,.10),(.19,.32),(.17,.48),(.105,.57),(0,.595),(-.105,.57),(-.17,.48),(-.19,.32)],.405,.435,m); bevel(ob,.012,3); bx(-.185,.005,.38,.185,.17,.80,m,.03,4); cyl(0,.09,.80,.808,.022,BLACK)
def tampo(x0,x1,y0,y1,z0,z1,h,mat):
    hx0,hy0,hx1,hy1=h
    for a in ((x0,y0,x1,hy0),(x0,hy1,x1,y1),(x0,hy0,hx0,hy1),(hx1,hy0,x1,hy1)): bx(a[0],a[1],z0,a[2],a[3],z1,mat,0)
def broad_v(x,y,z,r,h,c,seed): pot(r*.75,h*.8,flat(c,.8),x,y,z); broad(x,y,z+h*.75,26,.17,seed,leafm('#3a6230','#7ea04f',.34,.3),.34,.05,.05)
def hood(a0,a1,b0,b1,mat):
    x0,y0,z0=a0; x1,y1,_=a1; X0,Y0,z1=b0; X1,Y1,_=b1
    v=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(X0,Y0,z1),(X1,Y0,z1),(X1,Y1,z1),(X0,Y1,z1)]; ob=mobj(v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],mat); bevel(ob,.004)
def cub(x0,y0,x1,y1,zt,dep=.18):
    IN=inox(.3,'x'); bx(x0,y0,zt-dep,x1,y1,zt-dep+.003,IN,0); t=.003
    bx(x0-.012,y0-.012,zt-.0015,x1+.012,y1+.012,zt+.0010,flat('#0c0c0c',.6),0) if False else None
    for a in ((x0,y0,x0+t,y1),(x1-t,y0,x1,y1),(x0,y0,x1,y0+t),(x0,y1-t,x1,y1)): bx(a[0],a[1],zt-dep,a[2],a[3],zt+.002,IN,0)
def brasas(x0,y0,z,x1,y1,noite):
    r=random.Random(3); t=NT('brasa'); v=t.obj(); n=t.noise(v,42,5,.7); g=t.ramp(n,[(.46,0),(.66,1)]); i=t.isl(); k=t.math('MULTIPLY',g,t.math('GREATER_THAN',i,.25)); c=t.mix(n,'#ff5a14','#ffb04a'); b=t.bsdf(t.mix(n,'#1a1614','#5c5652'),.95,normal=t.bump(n,.8,.006),Emission_Color=c,Emission_Strength=t.math('MULTIPLY',k,14 if noite else 9)); m=t.done(b)
    bm=bmesh.new()
    for i in range(95):
        s=r.uniform(.022,.040); lay=0 if i<60 else 1; mm=Matrix.Translation((r.uniform(x0,x1),r.uniform(y0,y1),z+.018+lay*.030))@Euler((r.uniform(0,6),r.uniform(0,6),r.uniform(0,6))).to_matrix().to_4x4()@Matrix.Diagonal((s*r.uniform(.9,1.5),s*r.uniform(.6,.9),s*r.uniform(.5,.8),1)); q=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1,matrix=mm)
        for vv in q['verts']: vv.co+=Vector((noise.noise(vv.co*60),noise.noise(vv.co*60+Vector((3,1,2))),noise.noise(vv.co*60+Vector((7,4,1)))))*.006
    me=bpy.data.meshes.new('brasas'); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new('brasas',me); o.matrix_world=TM[-1].copy(); link(o); point((x0+x1)/2,(y0+y1)/2,z+.12,9 if noite else 4,'#ff7a30',.10)
def lenha(x0,y,z):
    r=random.Random(9); w=wood('walnut','y')
    for row in range(3):
        for i in range(5-row%2):
            xx=x0+.06+.115*i+(.055 if row%2 else 0); 
            with at(xx,y+.02,z+.05+.095*row,r.uniform(0,3),-90): cyl(0,0,-.38,0,.048*r.uniform(.85,1.05),flat('#6b4d35',.9),seg=14); cyl(0,0,.0,.002,.042,flat('#c9a478',.8),seg=14)
@memo
def carne(): t=NT('carne'); v=t.obj(); n=t.noise(v,38,6,.65); return t.done(t.bsdf(t.ramp(n,[(.35,'#3a1a10'),(.55,'#7a3a20'),(.72,'#a85a30')]),.42,normal=t.bump(n,.7,.004)))
def carnes(x,y,z):
    r=random.Random(5)
    for i,(dx,dy,w,d,h) in enumerate(((.10,.10,.17,.11,.040),(.30,.08,.15,.12,.038),(.46,.20,.12,.10,.034),(.13,.30,.13,.10,.036))):
        with at(x+dx,y+dy,z,r.uniform(-25,25)): cushion(w,d,h,carne(),.018,.006,.008,seed=i,ws=18)
    for k in range(3):
        with at(x+.30+.045*k,y+.29,z+.0): 
            tube([(0,-.05,.015),(.004,0,.018),(0,.06,.015)],.015,flat('#9a4a2a',.35),bez=True)
def tabua_deitada(x,y,z):
    with at(x,y,z,6): ob=prism(rrect(.42,.27,.03,8),0,.022,wood('walnut','x')); bevel(ob,.003); frutas(-.09,.02,.022,3,8,r=.030,cols=('#b8372a','#c4472f'),R0=.05); bx(.05,-.08,.022,.075,.06,.045,flat('#2a211b',.5),.004); bx(.055,.06,.030,.070,.20,.0335,flat('#d8d8d4',.2,1),.001)
def maquina(x0,x1,k):
    W=flat('#ebe9e4',.35) if k=='roupa' else inox(.3,'x','#c4c3c0'); w=x1-x0; d=.585; cx=(x0+x1)/2
    bx(x0+.004,-d,.012,x1-.004,-.02,.865,W,.008,3)
    if k=='roupa':
        with at(cx,-d-.001,.42,0,90): lathe([(.0,.012),(.13,.014),(.155,.030),(.185,.034),(.205,.024),(.21,.0)],flat('#2a2b2d',.25,.3),64); lathe([(0,.031),(.09,.028),(.145,.020),(.15,.016)],flat('#0b0c0e',.03,0,.9),64)
        bx(x0+.03,-d-.004,.765,x0+.20,-d+.004,.845,flat('#dcdad4',.35),.002); bx(cx+.02,-d-.003,.775,x1-.03,-d+.004,.838,flat('#0c0d0f',.08,0,.5),.002); 
        with at(cx-.03,-d,.805,0,90): cyl(0,0,0,.022,.026,inox(.25,'z'))
    else:
        bx(x0+.004,-d-.012,.10,x1-.004,-d+.004,.745,W,.004); bx(x0+.004,-d-.012,.75,x1-.004,-d+.004,.862,flat('#1c1d1f',.2,.2),.003); tube([(x0+.08,-d-.012,.70),(x0+.08,-d-.045,.70),(x1-.08,-d-.045,.70),(x1-.08,-d-.012,.70)],.008,inox(.22,'x')); bx(cx-.05,-d-.0135,.79,cx+.05,-d-.011,.825,glow('#cfe8ff',.7),0)
def cesto(x,y,z):
    m=wood('light','z'); r=.17
    t=NT('cesto'); v=t.obj(); s=t.sep(v); a=t.math('ARCTAN2',s[1],s[0]); k=t.math('MULTIPLY',t.math('SINE',t.math('MULTIPLY',a,46)),t.math('SINE',t.math('MULTIPLY',s[2],260))); mt=t.done(t.bsdf(t.mix(t.math('ADD',t.math('MULTIPLY',k,.5),.5),'#9a7a50','#d8bd92'),.8,normal=t.bump(k,.9,.006)))
    lathe([(0,.0),(r*.85,0),(r,.02),(r*1.04,.20),(r*1.0,.205),(r*.96,.03),(0,.02)],mt,56,x,y,z)
    with at(x-.03,y,z+.10,20): cushion(.22,.16,.13,fabric('#f1ebe0','#e6dfd2',weave=300,b=.6),.05,.02,.012,seed=3,ws=14)
    with at(x+.06,y+.03,z+.13,-30): cushion(.16,.14,.10,fabric('#a96a50','#9a5e46',b=.5),.04,.02,.012,seed=5,ws=14)
def toalhas_dobradas(x,y,z):
    for i,c in enumerate((('#f1ebe0','#e6dfd2'),('#8b957f','#7f8a73'),('#f1ebe0','#e6dfd2'))):
        with at(x,y,z+.055*i,3*i): cushion(.26,.30,.055,fabric(*c,weave=240,b=.9),.022,.006,.002,seed=i)
def pano(x,y,z,w,L,mat):
    V=[];F=[];n=18;M=26
    for j in range(M+1):
        s=(j/M-.5)*2*L
        for i in range(n+1): u=i/n; V.append((x+(.010 if s>0 else -.010)*min(1,abs(s)*20)+.010*math.sin(u*11+s*5)*min(1,abs(s)*3),y+w*u+.012*s*math.sin(u*3),z+.008-abs(s)))
    for j in range(M):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    ob=mobj(V,F,mat,True); s=ob.modifiers.new('s','SOLIDIFY'); s.thickness=.004
def poltrona(m=None,pe=None):
    """poltrona com estrutura de madeira e almofadas; frente -y, centro na origem"""
    m=m or boucle('#e8dfd1','#d2c6b4'); o=pe or wood('oak','z')
    for s in (-1,1):
        x=s*.33; tube([(x,-.34,0),(x,-.33,.30),(x,-.32,.55)],.016,o); tube([(x,.36,0),(x,.31,.30),(x,.30,.56)],.016,o); tube([(x,-.34,.555),(x,-.05,.575),(x,.32,.56)],.020,o,bez=True); tube([(x,-.33,.27),(x,.31,.23)],.014,o)
    for y,z in ((-.31,.27),(.29,.23)): tube([(-.33,y,z),(.33,y,z)],.014,o)
    with at(0,-.02,.27,0,-5): cushion(.62,.62,.15,m,.05,.02,.003,seed=5)
    with at(0,.27,.36,0,-17): cushion(.62,.15,.50,m,.06,.015,.004,seed=6)
__all__=[k for k in list(globals()) if not k.startswith("__")]
