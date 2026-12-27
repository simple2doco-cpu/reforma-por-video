"""Exemplo completo: cena 3D de um apartamento de 67 m² (sala, cozinha, jantar, quarto, escritório, banho e área externa coberta).
Mostra como montar cada ambiente com cena_lib e moveis. Copie os trechos que servem e troque as coordenadas."""
import sys,os
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQUI,os.environ.get('SKILL_SCRIPTS') or os.path.join(AQUI,'..','..','scripts')]
from cena_lib import *
from moveis import *
import geo as G, planta as PL
xL,xQ,xT,yN=G.xL,G.xQ,G.xT,G.yN
AL=math.degrees(math.atan(.0842)); AQ=math.degrees(math.atan(.183)); AT=math.degrees(math.atan(.1534)); AN=math.degrees(math.atan(.037))
W=PL.paredes_novas(); W=unary_union([W,PL.nova,G.prumada,G.pil_se,G.pil_nw,G.pil_sw,G.pil_c]).difference(G.caixa.buffer(.003,join_style=2)).buffer(-.0004).buffer(.0004,join_style=2)
VAOS={'portao':(G.portas['portao'],-.12,2.12),'entrada':(G.portas['entrada'],-.12,2.12),'servico':(G.portas['servico'],-.12,2.12),'q2':(G.portas['q2'],-.12,2.12),'banho':(G.portas['banho'],-.12,2.12),'quarto':(PL.p_quarto,-.12,2.12),'terraco':(PL.p_terr,-.12,2.25),
 'sala':(G.janelas['sala'],.88,2.35),'janelao':(G.janelas['janelao'],1.12,2.34),'jq2':(G.janelas['q2'],.95,2.30),'jbanho':(G.janelas['banho'],1.70,2.36),'coz':(G.janelas['coz'],1.65,2.30),'blocos':(G.janelas['blocos'],1.70,2.30),'cobogo':(G.janelas['cobogo'],1.62,2.24)}
def shell(ZT=3.0,ceil=True,capm=None,clip=None,low=True):
    f=(lambda g:g.intersection(clip)) if clip is not None else (lambda g:g)
    extr(f(W.difference(G.prumada)),-.14,ZT,WHITE,capm)
    for k,(g,a,b) in VAOS.items():
        g=f(g.buffer(.0005))
        if a>0: extr(g,-.14,min(a,ZT),WHITE,capm)
        if b<ZT: extr(g,b,ZT,WHITE,capm)
    if ZT>2.45: extr(f(G.B(-.002,-.17,1.872,0)),2.45,ZT,WHITE,capm); extr(f(G.B(-.27,G.SY,0,-.62)),2.40,ZT,WHITE,capm)
    if low: extr(f(PL.baixo_u.difference(G.portas['portao'])),-.14,1.05,WHITE)
    pi=unary_union([PL.social,G.q2,G.janelao,PL.p_quarto,G.portas['q2'],G.portas['entrada'],G.portas['servico'],G.prumada]).buffer(.0006)
    extr(f(pi),-.13,0,floor_wood(1.2,.20,'y'))
    extr(f(unary_union([G.banho,G.portas['banho']])),-.13,-.004,tiles(.6,.6,'#d5cfc4','#c6bfb2','#b3ab9d'))
    extr(f(unary_union([G.corredor,G.portas['portao']])),-.13,-.012,tiles(.6,.6,'#b9b1a4','#a69e91','#8d8579',rough=.6))
    extr(f(unary_union([G.terraco_full,PL.p_terr])),-.24,-.10,tiles(.6,.6,'#cbc3b5','#b7ae9f','#9d9486',rough=.55,scale=3.0))
    if ceil:
        extr(f(unary_union([G.sala,G.hall]).buffer(.03)),2.78,2.84,CEIL); extr(f(G.coz_full.buffer(.02)),2.60,2.66,CEIL); extr(f(G.q3.buffer(.02)),2.70,2.76,CEIL)
        extr(f(G.q2.buffer(.03)),2.76,2.82,CEIL); extr(f(G.janelao.buffer(.03)),2.38,2.44,CEIL); extr(f(G.banho.buffer(.03)),2.44,2.50,CEIL)
def rodapes(which=('social','q2','quarto')):
    if 'social' in which:
        g=[G.portas[k].buffer(.0455) for k in ('entrada','servico','q2','banho')]+[PL.p_quarto.buffer(.0455),PL.p_terr.buffer(.03),G.B(1.2,-3.0,1.9,.02),G.B(-.5,-2.35,.35,-.60)]; rod(PL.social,g)
    if 'q2' in which: rod(G.q2,[G.portas['q2'].buffer(.0455)])
    if 'quarto' in which: rod(G.janelao,[PL.p_quarto.buffer(.0455),G.B(-3.1,0,-.2,.72)])
# ------------------------------------------------------------------ peças
# ------------------------------------------------------------------ AMBIENTES
def sala(porta_quarto=True,cortina=True,det=True,armchair=True):
    LW=lime('#cdbfab','#bfb09b')
    for a,b_,z0,z1 in ((.002,2.35,0,2.775),(3.15,3.998,0,2.775),(2.35,3.15,2.12,2.775)): bx(0,a,z0,.006,b_,z1,LW,0)
    janela(G.janelas['sala'],.88,2.35,2,tr=1.95); x0,y0,x1,y1=G.janelas['sala'].bounds; bx(x0-.03,y0-.02,.86,x1+.03,y1-.06,.885,quartz(),.003)
    # porta de vidro da varanda
    x0,y0,x1,y1=PL.p_terr.bounds; yc=4.085
    for a in ((x0,x0+.045,-.09,2.25),(x1-.045,x1,-.09,2.25),(x0,x1,2.205,2.25)): bx(a[0],yc-.035,a[2],a[1],yc+.035,a[3],BLACK,.002)
    for a in ((x0+.05,x0+.095,.0,2.2),(x1-.095,x1-.05,.0,2.2),(x0+.05,x1-.05,.0,.09),(x0+.05,x1-.05,2.12,2.2)): bx(a[0],yc-.02,a[2],a[1],yc+.02,a[3],BLACK,.002)
    bx(x0+.09,yc-.004,.08,x1-.09,yc+.004,2.13,pane(),0); bx(x0,4.0,-.02,x1,4.17,.0,concrete('#8f8a82','#7c776f'),.002); tube([(x0+.12,yc-.02,.95),(x0+.12,yc-.065,.95),(x0+.12,yc-.065,1.35),(x0+.12,yc-.02,1.35)],.008,BLACK)
    porta(G.portas['entrada'],side=1); porta(G.portas['q2'],mat=wood('oak','z'),side=1,yy=.80); porta(G.portas['banho'],axis='y')
    if porta_quarto:
        with at(.012,2.75,0,90): ripado(-.45,.45,.01,2.17,w=.026,g=.010,t=.016,y=-.012); bx(-.45,-.012,.01,.45,.0,2.17,wood('oak','z'),.002); bx(-.62,-.03,2.20,1.24,-.012,2.245,BLACK,.002); tube([(-.40,-.036,.92),(-.40,-.075,.92),(-.40,-.075,1.22),(-.40,-.036,1.22)],.007,BLACK)
        for yy in (2.45,3.05): bx(.012,yy-.02,2.10,.04,yy+.02,2.25,BLACK,.002)
    if cortina:
        curtain((.10,3.90),(1.20,3.90),.012,2.74,sheer(),13,.034,3); curtain((1.20,3.905),(2.30,3.90),.012,2.74,sheer(),13,.034,5); bx(.02,3.93,2.72,2.34,3.96,2.78,TRIM,0)
    # sofá
    with at(.03,1.16,0,90): sofa(2.08,.92,cus=((-.72,0,.48,6,fabric('#a96a50','#9a5e46',b=.5),1),(-.36,0,.42,-8,boucle('#ece4d6','#d6cab7'),2),(.70,0,.48,-5,fabric('#858c7a','#787f6d',b=.5),3)))
    manta_braco(.56,.46,2.022,2.205,.590,.10,.36,fabric('#c9b79c','#b8a486',weave=300,b=.7))
    # tapete, mesas
    bx(.55,.18,0,2.14,2.14,.016,rug('#e6dccb','#d2c5b0',.30,'#b3a48b'),.006)
    trav=travertine(); rprism(1.52,1.32,.70,.70,.29,.345,.34,trav,.008); 
    for a in (0,120,240): cyl(1.52+.17*math.cos(rad(a+20)),1.32+.17*math.sin(rad(a+20)),.016,.29,.055,trav,seg=36)
    cyl(1.66,.74,.016,.46,.05,wood('walnut','z')); cyl(1.66,.74,.44,.475,.22,wood('walnut','x'),seg=64,bev=.006); cyl(1.66,.74,.016,.035,.15,wood('walnut','x'),seg=48)
    if det:
        q=livros_deitados(1.42,1.38,.345,2,3,.27,.20,20); vaso(1.42,1.38,q,'baixo','#a96a50',.55); tigela(1.66,1.20,.345,.085,.045,'#3a3631'); vela(1.60,1.45,.345,.03,.07); vaso(1.66,.75,.475,'bojo','#e9e1d3',.75); capim(1.66,.75,.62,16,.42,4)
        with at(.012,1.16,1.62,90): frame(-.40,0,.62,.82,T+'a2.png'); frame(.36,0,.62,.82,T+'a1.png')
    # painel tv
    with at(xL(1.90),1.90,0,-(90+AL)):
        ripado(-1.02,1.02,0,2.775); 
        with at(0,-.032,.30): bx(-.95,-.30,0,.95,0,.27,wood('oak','x'),.002); fronts(-.945,.945,-.30,.012,.258,[(1,'v'),(1,'v'),(1,'v')],wood('oak','x'),htype='')
        with at(0,-.040,1.22): tv(); 
        area(0,-.045,1.22,1.15,.60,3.2,'#ffcf9e',(90,0,180),glossy=False); area(0,-.18,.292,1.7,.10,1.5,'#ffe6cc',(0,0,0),glossy=False)
        if det: livros_deitados(-.70,-.18,.57,3,5,.25,.18,4); vaso(-.70,-.18,.655,'baixo','#8b9a7f',.5); vaso(.74,-.17,.57,'alto','#e5dbc9',.75); ramos(.74,-.17,.82,5,.34,8,leaf=.045); snake(-.0,-.17,.57,.01,2,1) if False else None
    # canto de leitura
    if armchair:
        with at(1.40,3.40,0,14): poltrona()
        ficus(.40,3.52,0,2.05,7,.17,.34,flat('#d8cbb6',.75),nl=78,leafs=.22); luminaria_piso(2.10,3.62,1.55,-.30,-.12)
    # luz
    for x,y in ((.75,.55),(.75,2.0),(2.2,.55),(2.2,2.0),(.75,3.3),(2.2,3.3),(3.45,.40)): downlight(x,y,2.78,11)

def cozinha(det=True,geladeira=True):
    SG=flat('#98a08e',.42); SG2=wood('oak','x'); Q=quartz(); zel=zellige('#e7dfd0','#f2ece0',.10,.10,'yz','#d9d0c1',.14)
    bx(1.862,-2.24,.90,1.871,-.002,1.655,zel,0); bx(1.862,-.77,1.655,1.871,-.002,2.60,zel,0); bx(1.862,-2.24,1.655,1.871,-1.47,2.60,zel,0)
    janela(G.janelas['coz'],1.65,2.30,2,axis='y',gl=fluted()); bx(1.855,-1.47,1.635,1.95,-.77,1.655,Q,.002)
    with at(1.862,0,0,-90):
        base(.0,2.22,.595,.86,[(.10,'v'),(.60,'v'),(.72,'g3'),(.52,'d'),(.28,'dl')],SG)
        # forno embutido
        bx(.105,-.600,.16,.695,-.574,.845,flat('#0f0f10',.12,0,.4),.003); bx(.13,-.605,.24,.67,-.598,.68,flat('#050505',.05,0,.5),.002); tube([(.16,-.602,.735),(.16,-.64,.735),(.64,-.64,.735),(.64,-.602,.735)],.008,inox(.25,'x')); bx(.30,-.603,.775,.50,-.599,.815,flat('#1c2a2c',.1),.001)
        # tampo com cuba
        for a in ((0,1.45,-.62,0),(1.95,2.22,-.62,0),(1.45,1.95,-.62,-.52),(1.45,1.95,-.12,0)): bx(a[0],a[2],.86,a[1],a[3],.90,Q,0)
        bx(-.018,-.62,0,.0,0,.90,Q,.002); IN=inox(.3,'x')
        for a in ((1.45,-.52,.68,1.95,-.12,.684),(1.45,-.52,.68,1.453,-.12,.862),(1.947,-.52,.68,1.95,-.12,.862),(1.45,-.52,.68,1.95,-.517,.862),(1.45,-.123,.68,1.95,-.12,.862)): bx(*a[:3],*a[3:],IN,0)
        tube([(1.70,-.07,.90),(1.70,-.07,1.22),(1.70,-.10,1.30),(1.70,-.19,1.32),(1.70,-.26,1.27),(1.70,-.27,1.17)],.0125,BLACK,bez=True); cyl(1.70,-.07,.90,.915,.028,BLACK); tube([(1.70,-.07,.98),(1.76,-.07,.985),(1.80,-.075,1.01)],.007,BLACK)
        # cooktop
        bx(.11,-.56,.90,.69,-.06,.906,flat('#0a0a0b',.06,0,.6),.003); ir=flat('#1c1b1a',.6)
        for cx,cy,r in ((.26,-.20,.05),(.54,-.20,.05),(.26,-.43,.05),(.54,-.43,.038),(.40,-.31,.062)):
            cyl(cx,cy,.906,.918,r*.75,ir); cyl(cx,cy,.916,.924,r*.55,flat('#2a2928',.4))
            for k in range(4): a=rad(45+90*k); bx_r(cx+math.cos(a)*r*.95,cy+math.sin(a)*r*.95,.928,r*1.1,.010,.012,45+90*k,ir)
            tube([(cx+r*1.35*math.cos(rad(t)),cy+r*1.35*math.sin(rad(t)),.922) for t in range(0,360,15)],.004,ir,closed=True)
        # coifa
        bx(.10,-.48,1.68,.70,-.0,1.735,BLACK,.003); bx(.28,-.27,1.735,.52,-.0,2.60,BLACK,.002); area(.40,-.24,1.675,.45,.10,2.6,'#ffe0bd',(0,0,0))
        # armário alto + nicho
        bx(1.49,-.33,1.74,2.22,-.0,2.595,wood('oak','z'),.001); fronts(1.49,2.22,-.33,1.742,2.592,[(1,'dl'),(1,'d')],wood('oak','z')); area(1.85,-.20,1.735,.65,.05,3.2,'#ffd9ae',(0,0,0))
        bx(-.01,-.16,1.40,.0,0,1.41,OAKX,0) if False else None
        if geladeira: refrig(2.25,2.95)
        bx(2.235,-.70,0,2.249,0,2.595,wood('oak','z'),.001); bx(2.951,-.70,0,2.965,-.0,2.595,wood('oak','z'),.001); bx(2.25,-.62,1.86,2.95,-.0,2.595,wood('oak','z'),.001); fronts(2.25,2.95,-.62,1.862,2.592,[(1,'dl'),(1,'d')],wood('oak','z'))
        if det:
            tabua(.86,-.035,.90,.26,.40); tabua(.98,-.075,.90,.20,.30,mat=wood('oak','y')); garrafa(1.12,-.10,.90,'#6e6a1c',.27,.030); garrafa(1.20,-.13,.90,'#c9a24a',.22,.028); vaso(1.33,-.12,.90,'cil','#efe8dc',.8); utensilios(1.33,-.12,.95); trailing(2.06,-.14,.90,0) if False else None
            pot(.07,.12,flat('#c06a48',.8),2.08,-.15,.90); bushy(2.08,-.15,1.0,70,.17,.012,6,leafm('#5d7d3c','#8fae58',.5,.3),1.0,.03,.03); cyl(1.99,-.30,.90,1.05,.028,flat('#3a3631',.4)) 
    peninsula(det)
    for y in (-.6,-1.6,-2.6): downlight(.80,y,2.60,12)
def peninsula(det=True):
    Q=quartz(); SG=flat('#98a08e',.42); x0,x1,y0,y1=-.47,.33,-2.30,-.62
    bx(x0+.03,y0+.03,.10,x1-.03,y1-.002,.86,SG,.001); bx(x0+.05,y0+.05,0,x1-.07,y1-.01,.10,DARK,0)
    with at(x1-.03,y1-.004,0,90): fronts(-1.64,0,0,.102,.856,[(1,'g3'),(1,'g3'),(.7,'dl')],SG)
    with at(x0+.03,(y0+y1)/2,0,-90): ripado(-.81,.835,.0,.86,w=.026,g=.012,t=.014)
    ob=extr(PL.B(x0,y0,x1,y1).difference(G.prumada),.86,.90,Q); bx(x0,y0,0,x1,y0+.03,.86,Q,.001)
    # prumada revestida
    a,b,c,d=G.prumada.bounds; bx(a-.012,b-.012,.90,c+.012,d+.012,2.60,wood('oak','z'),.002)
    if det:
        tigela(.02,-1.10,.90,.16,.085,'#3a3631'); frutas(.02,-1.10,.915,8,2,R0=.085); 
        with at(.05,-1.98,.90,16): ob=prism(rrect(.42,.26,.03,8),0,.018,wood('walnut','x')); bevel(ob,.003); pao(-.08,.0,.018); bx(.10,-.02,.018,.115,.10,.022,flat('#d9d9d6',.2,1),.001)
        garrafa(-.28,-.86,.90,'#2f3a24',.30); taca(-.20,-.98,.90); taca(-.30,-1.06,.90)
def jantar(det=True,cadeiras=True,cob=True):
    LW=lime('#d6cbba','#c9bca9'); bx(-3.07,-.056,0,-.47,-.05,2.70,LW,0)
    m=wood('oak','x',.34); bx(-2.17,-1.90,.715,-.47,-1.05,.752,m,.008,3)
    for y in (-1.80,-1.15): leg((-2.02,y,.715),(-2.10,y-.02 if y<-1.5 else y+.02,0),.028,.019,wood('oak','z')); leg((-.60,y,.715),(-.56,y,0),.026,.019,wood('oak','z'))
    bx(-2.0,-1.50,.655,-.6,-1.45,.715,m,.003)
    if cadeiras:
        r=random.Random(5)
        for x in (-.86,-1.36,-1.86):
            with at(x,-.86+r.uniform(-.01,.03),0,180+r.uniform(-5,5)): 
                with at(rz=180): cadeira()
            with at(x,-2.09+r.uniform(-.03,.01),0,r.uniform(-5,5)):
                with at(rz=180): cadeira()
    with at(-3.07,-1.50,0,90): # aparador
        bx(-.95,-.37,.16,.95,-.005,.80,wood('oak','x'),.002); fw=1.88/4
        for i in range(4):
            a=-.94+i*fw; fr=wood('oak','z')
            for q in ((a+.004,a+.044,.17,.79),(a+fw-.044,a+fw-.004,.17,.79),(a+.044,a+fw-.044,.17,.21),(a+.044,a+fw-.044,.75,.79)): bx(q[0],-.388,q[2],q[1],-.370,q[3],fr,.0015)
            bx(a+.04,-.372,.20,a+fw-.04,-.371,.76,flat('#5b4630',.9),0); uvplane((a+.04,-.378,.20),(1,0,0),(0,0,1),fw-.08,.56,cane()); cyl_x(a+(fw-.02 if i%2==0 else .02),-.40,.48)
        for x in (-.88,.88):
            for y in (-.05,-.32): cyl(x,y,0,.16,.012,BLACK)
        if det:
            luminaria_mesa(-.66,-.19,.80,.46); livros_deitados(-.26,-.19,.80,3,2,.27,.2,6); tigela(-.26,-.19,.885,.07,.045,'#a96a50'); vaso(.52,-.18,.80,'alto','#efe8dc',.95); ramos(.52,-.18,1.12,8,.55,11,leaf=.055); vaso(.72,-.20,.80,'bojo','#3a3631',.62)
            frame(.10,1.62,1.12,.80,T+'a6.png')
    broad_pot(-2.78,-.32)
    pendente_palha(-1.02,-1.475,1.52,2.70,.21,.20); pendente_palha(-1.66,-1.475,1.52,2.70,.21,.20)
    if cob: cobogo(G.janelas['cobogo']); bx(-2.53,-3.235,1.585,-.52,-3.20,1.62,Qz(),.003)
    if det:
        bx(-1.72,-1.50,.753,-.94,-1.45,.756,flat('#cfc0a6',1),0) if False else None
        vaso(-1.34,-1.475,.752,'bojo','#efe8dc',.9); ramos(-1.34,-1.475,.95,7,.40,21,leaf=.05)
        for x in (-.86,-1.86):
            for y,s in ((-1.18,1),(-1.77,-1)): cyl(x,y,.752,.757,.17,rug('#c9b28a','#b0986f'),seg=64); prato(x,y,.757,.13); prato(x,y,.766,.095,'#8b9a7f'); taca(x+.17*s,y-.10*s,.752)
    # porta de serviço (vidro canelado) e blocos
    x0,y0,x1,y1=G.portas['servico'].bounds; yc=y0+.075
    for a in ((x0,x0+.05,0,2.12),(x1-.05,x1,0,2.12),(x0,x1,2.07,2.12),(x0,x1,.0,.12),(x0,x1,1.0,1.05)): bx(a[0],yc-.025,a[2],a[1],yc+.025,a[3],BLACK,.002)
    bx(x0+.05,yc-.004,.1,x1-.05,yc+.004,2.08,fluted(),0); x0,y0,x1,y1=G.janelas['blocos'].bounds; janela(G.janelas['blocos'],1.70,2.30,2,gl=fluted())
    for p in ((-2.45,-.6),(-2.45,-2.5),(-.75,-2.6)): downlight(*p,2.70,9)
def Qz(): return quartz()

# ------------------------------------------------------------------ QUARTO KING
def ripado_v(x0,x1,z0,z1,**k): return ripado(x0,x1,z0,z1,**k)
def quarto(det=True,cortina=True):
    WX=G.WX; LN=fabric('#e9e2d6','#ddd4c5',weave=700,b=.22,mott=.05); 
    janela(G.janelas['janelao'],1.12,2.34,3); x0,y0,x1,y1=G.janelas['janelao'].bounds; bx(x0-.02,3.97,1.095,x1+.02,4.06,1.12,quartz(),.003)
    # vista real do vídeo, desfocada atrás da cortina
    # painel ripado de cabeceira
    with at(WX,2.31,0,90):
        ripado(-1.52,1.50,0,2.375); H=fabric('#c9b9a2','#bba98f',b=.5)
        for i in range(7):
            with at(-1.08+.36*i,-.075,.38): cushion(.354,.09,.80,H,.035,.012,.002,seed=40+i)
        area(0,-.10,1.215,2.45,.03,3.0,'#ffcf9e',(180,0,0),glossy=False)
    # cama
    with at(WX+.115,2.365,0,90):
        w,d=1.93,2.03; bs=fabric('#b9aa94','#ab9b84',b=.5)
        with at(0,-d/2,.06): cushion(w+.02,d,.24,bs,.03,.0,.0015,seed=50)
        for x in (-.8,.8):
            for y in (-.2,-1.8): cyl(x,y,0,.07,.03,DARK)
        with at(0,-d/2,.30): cushion(w,d,.27,flat('#f4f0e8',.9),.06,.006,.001,seed=51)
        edredom(w,d,LN)
        for sx in (-1,1):
            with at(sx*.48,-.21,.80,0,66): pillow(.74,.54,.22,fabric('#f3eee5','#ebe5d9',weave=800,b=.15,mott=.03),60+sx,wr=.010)
            with at(sx*.47,-.42,.76,0,58): pillow(.68,.46,.20,fabric('#d9cdb9','#cdbfa8',weave=700,b=.2,mott=.04),64+sx,wr=.010)
        with at(-.30,-.60,.73,8,56): pillow(.50,.34,.17,fabric('#a9634a','#9a563e',b=.5),70,wr=.006)
        with at(.26,-.62,.72,-6,56): pillow(.44,.32,.16,boucle('#e6ddcf','#cfc3b1'),71,wr=.004)
        manta_cama(w,fabric('#8b957f','#7f8a73',weave=260,b=.8))
    # criados e pendentes
    for y,k in ((1.07,0),(3.63,1)):
        bx(WX+.035,y-.21,.32,WX+.44,y+.21,.52,wood('oak','y'),.003); bx(WX+.438,y-.20,.335,WX+.456,y+.20,.505,wood('oak','y'),.002); bx(WX+.452,y-.04,.41,WX+.47,y+.04,.42,BLACK,.002)
        pendente_globo(WX+.24,y,1.02,2.38)
        if det and k==0: livros_deitados(WX+.24,y+.03,.52,2,4,.22,.16,85); vaso(WX+.22,y+.02,.575,'baixo','#a96a50',.45)
        if det and k==1: copo(WX+.32,y-.08,.52); vaso(WX+.18,y+.06,.52,'bojo','#efe8dc',.55); ramos(WX+.18,y+.06,.63,5,.24,33,leaf=.035)
    # guarda-roupa de correr
    LQ=flat('#e9e3d8',.45); bx(WX+.002,.104,0,-.272,.64,2.375,LQ,.001); n=3; w=(-.27-WX)/n
    for i in range(n):
        a=WX+i*w; o=.030 if i%2 else .0; bx(a+.002,.645+o,.02,a+w+.02 if i<n-1 else -.274,.668+o,2.34,LQ if i!=1 else wood('oak','z'),.002)
        hx=a+w-.05 if i!=2 else a+.07; bx(hx-.011,.668+o-.004,.90,hx+.011,.668+o+.004,1.35,BLACK,.001)
    bx(WX,.64,2.34,-.27,.715,2.378,LQ,.001); bx(WX,.64,0,-.27,.70,.02,DARK,0)
    # tv
    with at(-.275,1.50,1.18,-90): tv(1.10,.63)
    bx(-.29,1.0,.40,-.272,2.0,.40,OAK,0) if False else None
    # porta de correr (lado do quarto) - vão
    if True:
        x0,y0,x1,y1=PL.p_quarto.bounds; m=wood('oak','z')
        for a,b_ in ((y0,y0+.025),(y1-.025,y1)): bx(x0-.01,a,0,x1+.005,b_,2.12,m,.002)
        bx(x0-.01,y0,2.095,x1+.005,y1,2.12,m,.002); bx(-.02,y0,.01,.02,y1,2.10,m,.002)
    bx(-2.55,.98,0,-.52,3.78,.014,rug('#e9e0d0','#d6cab6'),.006)
    if cortina:
        curtain((WX+.28,3.90),(-.34,3.90),.015,2.36,sheer('#f7f2ea',.62),22,.036,7); LC=fabric('#cbbda7','#bfae95',weave=420,b=.4,mott=.05)
        curtain((WX+.20,3.80),(WX+.62,3.80),.015,2.36,LC,5,.045,8); curtain((-.72,3.80),(-.30,3.80),.015,2.36,LC,5,.045,9); bx(WX+.18,3.93,2.33,-.275,3.96,2.38,TRIM,0)
    for p in ((-.75,1.15),(-.75,2.4),(-.75,3.5),(-2.0,1.15),(-2.0,3.5)): downlight(*p,2.38,6)
# ------------------------------------------------------------------ ESCRITORIO
def escritorio(det=True,planta=True):
    x0,y0,x1,y1=G.janelas['q2'].bounds; janela(G.janelas['q2'],.95,2.30,2); bx(x0-.03,3.965,.925,x1+.03,4.05,.95,quartz(),.003)
    # mesa
    m=wood('oak','x',.36); bx(4.05,3.39,.71,5.85,3.99,.75,m,.004); 
    for x in (4.12,5.78): bx(x-.02,3.44,0,x+.02,3.48,.71,BLACK,.002); bx(x-.02,3.90,0,x+.02,3.94,.71,BLACK,.002); bx(x-.02,3.44,.02,x+.02,3.94,.05,BLACK,.002)
    bx(5.33,3.45,.52,5.74,3.93,.70,wood('oak','x'),.002); bx(5.325,3.432,.525,5.745,3.45,.695,wood('oak','x'),.0015); bx(5.48,3.42,.60,5.59,3.434,.608,BLACK,.001)
    # monitor, teclado, luminaria
    with at(4.90,3.86,.75): bx(-.12,-.09,0,.12,.09,.012,metal('#2a2a2b',.4,.8),.003); bx(-.02,.0,.01,.02,.02,.24,metal('#2a2a2b',.4,.8),.002); bx(-.36,-.035,.13,.36,-.010,.55,flat('#121213',.4),.004); uvplane((-.352,-.0355,.140),(1,0,0),(0,0,1),.704,.40,picture(T+'tela.png',emit=.85))
    bx(4.68,3.50,.75,5.10,3.62,.765,flat('#e9e6df',.5),.004); bx(4.70,3.512,.765,5.08,3.608,.769,flat('#f5f3ee',.5),.002); cushion_at(5.20,3.56,.75,.06,.10,.028,flat('#f0ede6',.4)); bx(4.60,3.46,.7495,5.32,3.70,.7525,fabric('#8b957f','#7f8a73',b=.5),.001)
    if det:
        lumin_mesa_art(5.62,3.84,.75); xicara(4.42,3.60,.75,'#a96a50'); 
        with at(4.28,3.70,.75,12): bx(-.10,-.14,0,.10,.14,.018,flat('#2f2c28',.6),.003); tube([(.04,-.12,.024),(.05,.10,.024)],.004,metal('#b08a4e',.3,1))
        vaso(4.16,3.88,.75,'cil','#efe8dc',.75); ramos(4.16,3.88,.88,6,.34,41,leaf=.045)
    with at(4.92,2.92,0,14): 
        with at(rz=180): cadeira_escritorio()
    # estante na parede do corredor
    st=wood('oak','x'); W0,W1=4.10,5.98; y=.952; d=.32
    with at(W0,.945,0,180): pass
    bx(W0,y,0,W1,y+.02,2.50,wood('light','z'),0)
    for x in (W0,4.72,5.35,W1-.02): bx(x,y,0,x+.02,y+d,2.50,wood('oak','z'),.0015)
    for z in (.02,.78,1.16,1.54,1.92,2.48): bx(W0+.02,y,z,W1-.02,y+d-.002,z+.02,st,.001)
    for i,(a,b_) in enumerate(((W0+.02,4.72),(4.74,5.35),(5.37,W1-.02))): bx(a+.003,y+d-.004,.045,b_-.003,y+d+.014,.775,flat('#98a08e',.42) if True else st,.0015); bx((a+b_)/2-.06,y+d+.014,.70,(a+b_)/2+.06,y+d+.026,.708,BLACK,.001)
    if det:
        with at(4.42,y+.03,0,180):
            livros(-.24,0,.80,7,11); livros(.05,0,1.18,5,12); livros(-.26,0,1.56,8,13)
        with at(5.04,y+.03,0,180): livros(-.22,0,1.18,9,14); livros(-.05,0,1.94,6,15)
        with at(5.68,y+.03,0,180): livros(-.25,0,.80,6,16); livros(-.02,0,1.56,7,17)
        vaso(4.30,y+.17,1.94,'bojo','#a96a50',.9); vaso(4.90,y+.17,.80,'alto','#efe8dc',.75); tigela(5.18,y+.17,.80,.09,.055,'#3a3631'); livros_deitados(4.98,y+.17,1.56,3,7,.24,.18,4); vaso(5.20,y+.17,1.56,'baixo','#8b9a7f',.6); trailing(5.62,y+.20,2.08,7,.50,6,.05,.04,.05); pot(.06,.11,flat('#efe8dc',.6),5.62,y+.18,1.94,soil=True); vaso(5.82,y+.16,1.18,'cil','#c98f6b',.9); frame_solto(5.55,y+.05,1.18,.24,.30,T+'a5.png'); vaso(4.55,y+.17,1.18,'baixo','#efe8dc',.7) if False else None
        for z in (1.90,1.52,1.14):
            for a,b_ in ((W0+.03,4.71),(4.75,5.34),(5.38,W1-.03)): area((a+b_)/2,y+.27,z-.004,b_-a-.03,.012,.45,'#ffd2a0',(-30,0,0),glossy=False)
    # sofá-cama
    ym=2.33
    with at(xQ(ym)-.03,ym,0,-(90+AQ)):
        sofa(1.72,.86,m=fabric('#a9a08f','#9b917f',b=.5),seatn=2,cus=((-.55,0,.44,5,fabric('#a96a50','#9a5e46',b=.5),1),(.52,0,.46,-6,boucle('#ece4d6','#d6cab7'),3)))
        frame(-.42,1.62,.52,.70,T+'a4.png'); frame(.20,1.62,.52,.70,T+'a5.png')
    bx(4.05,1.72,0,5.45,3.20,.014,rug('#ddd2bf','#c8bba4'),.006)
    if planta: ficus(3.60,3.60,0,1.55,9,.14,.28,flat('#a96a50',.8),nl=54,leafs=.19)
    # cortina romana recolhida
    LC=fabric('#d8cdba','#cbbfa9',weave=420,b=.4)
    for k in range(4): 
        with at((x0+x1)/2,3.955,2.30-.05*k-.0): bx(-(x1-x0)/2-.04,-.035-.006*k,-.06,(x1-x0)/2+.04,.02,.0,LC,.012,3)
    porta(G.portas['q2'],side=1,yy=.90)
    
    for p in ((4.0,1.6),(4.0,3.0),(5.3,1.6),(5.3,3.0)): downlight(*p,2.76,9)
# ------------------------------------------------------------------ BANHO
def banho_():
    WT=zellige('#e9e3d7','#f3eee3',.075,.30,'xz','#d8d0c2',.16,var=.07); WT2=zellige('#8b9a83','#a4b099',.075,.30,'yz','#d8d0c2',.14,var=.12); WT3=zellige('#e9e3d7','#f3eee3',.075,.30,'yz','#d8d0c2',.16,var=.07); g=G.banho
    bx(4.18,-.672,0,xQ(-.67),-.664,1.70,WT,0); bx(4.18,-.672,2.36,xQ(-.67),-.664,2.44,WT,0); bx(4.18,-.672,1.70,4.45,-.664,2.36,WT,0); bx(5.05,-.672,1.70,xQ(-.67),-.664,2.36,WT,0); bx(4.18,.774,0,xQ(.78),.782,2.44,WT,0); bx(4.176,-.67,0,4.188,.06,2.44,WT3,0); bx(4.176,.66,0,4.188,.78,2.44,WT3,0); bx(4.176,.06,2.12,4.188,.66,2.44,WT3,0)
    y=.055
    with at(xQ(.055),.055,0,-(90+AQ)): bx(-.74,-.010,0,.74,.004,2.44,WT2,0)
    janela(G.janelas['banho'],1.70,2.36,2,gl=fluted())
    # bancada
    bx(4.19,-.66,.55,4.62,-.16,.83,wood('oak','x'),.002); fronts2=None; bx(4.618,-.655,.555,4.636,-.165,.825,wood('oak','y'),.0015); bx(4.632,-.50,.80,4.642,-.32,.812,BLACK,.001); bx(4.188,-.664,.83,4.65,-.14,.86,quartz(),.002); cuba(4.41,-.40,.86); 
    with at(4.24,-.40,.86): tube([(0,0,0),(0,0,.24),(.05,0,.27),(.12,0,.265),(.13,0,.23)],.010,BLACK,bez=True)
    # espelho redondo na parede esquerda
    with at(4.192,-.40,1.52,0,0,90): cyl(0,0,0,.018,.30,BLACK,seg=72); cyl(0,0,.018,.021,.288,mirror(),seg=72)
    with at(4.192,-.40,1.52,90): area(0,-.02,0,.5,.5,2.0,'#ffd9b0',(90,0,180),glossy=False)
    # vaso
    vaso_sanit(4.86,-.665)
    # box de vidro
    xb=5.14; bx(xb-.004,.06,.01,xb+.004,.774,2.05,pane('#eef5f3',.12),0); bx(xb+.012,-.655,.01,xb+.020,.10,2.05,pane('#eef5f3',.12),0); bx(xb-.02,-.66,2.04,xb+.03,.776,2.075,BLACK,.002); bx(xb-.03,-.66,0,xb+.03,.776,.012,quartz(),.002)
    tube([(xb-.012,.0,.95),(xb-.045,.0,.95),(xb-.045,.0,1.25),(xb-.012,.0,1.25)],.007,BLACK)
    tube([(5.62,.77,1.05),(5.62,.72,1.05),(5.62,.72,2.12),(5.62,.62,2.16),(5.62,.42,2.16)],.011,BLACK,bez=False); cyl(5.62,.42,2.125,2.14,.11,BLACK,seg=48); cyl(5.62,.42,2.14,2.16,.02,BLACK)
    for z in (1.05,): 
        with at(5.62,.772,z,0,90): cyl(0,0,0,.03,.045,BLACK)
    bx(5.75,.70,1.10,6.05,.774,1.125,quartz(),.002); garrafa(5.84,.735,1.125,'#8a5a2a',.16,.026); garrafa(5.95,.735,1.125,'#efe8dc',.14,.026,False)
    vaso(4.30,-.58,.86,'cil','#efe8dc',.55); ramos(4.30,-.58,.95,5,.26,51,leaf=.035); garrafa(4.56,-.60,.86,'#8a5a2a',.15,.026); vela(4.55,-.22,.86,.03,.07)
    # toalheiro
    with at(4.70,.774,1.35): tube([(-.25,-.01,0),(-.25,-.06,0),(.25,-.06,0),(.25,-.01,0)],.007,BLACK); toalha(-.02,-.06,0,.34,.62)
    for p in ((4.5,.05),(5.65,.05)): downlight(*p,2.44,8)
# ------------------------------------------------------------------ AREA EXTERNA
def terraco(noite=False,det=True,teto=True,roupas=True):
    Z=-.10; SG=flat('#98a08e',.5); Q=quartz(); xb=lambda y:xT(y)
    # paredes: tijolinho claro no fundo, reboco areia na direita
    ang=AN
    with at(2.34,yN(2.34)-.004,0,AN): 
        L=4.93; bx(0,-.03,Z,2.92,0,2.95,brick(0,'xz',('#b3937a','#c4a78f','#d8c2ae'),'#d9cfc2'),0)
    LW=lime('#d8cebd','#cabda9')
    with at(xT(5.7),5.7,0,-(90+AT)): bx(-1.75,-.012,Z,1.75,0,2.95,LW,0)
    with at(2.34,yN(2.34)-.004,0,AN): bx(2.92,-.012,Z,4.95,0,2.95,LW,0)
    # caixa de alvenaria revestida
    cx=G.caixa.buffer(.012,join_style=2); extr(cx,Z,1.30,LW); extr(G.caixa.buffer(.03,join_style=2),1.30,1.33,Q); c=G.caixa.centroid
    broad_v(c.x-.02,c.y-.20,1.33,.13,.22,'#a96a50',61); 
    pot(.12,.17,flat('#efe8dc',.7),c.x+.0,c.y+.18,1.33); trailing(c.x-.27,c.y+.18,1.40,6,.55,62,.02,.10,.055); bushy(c.x,c.y+.18,1.48,40,.22,.018,63,None,1.1,.05,.05)
    # janela do escritorio e porta vistas de fora
    # churrasqueira
    with at(2.40,yN(2.40)-.035,Z,AN):
        B1=brick(0,'xz',('#8c4b35','#a5614a','#b9806a'),'#c3b6a7'); st=concrete('#4b4743','#3a3734',.6); 
        bx(0,-.64,0,.80,0,.62,LW,.002); bx(.10,-.645,.06,.70,-.60,.54,flat('#1b1714',.9),.002); lenha(.12,-.60,.08); bx(-.01,-.66,.62,.81,0,.66,st,.004)
        for a in ((0,.09),(.71,.80)): bx(a[0],-.62,.66,a[1],0,1.34,LW,.002)
        fb=brick(0,'xz',('#c9b08a','#d8c3a2','#e3d3b6'),'#a08a6b'); bx(.085,-.05,.66,.715,-.005,1.34,fb,0); bx(.085,-.60,.66,.715,-.05,.70,fb,0); bx(.08,-.60,.66,.10,-.02,1.34,fb,0); bx(.70,-.60,.66,.72,-.02,1.34,fb,0)
        brasas(.12,-.52,.70,.68,-.08,noite)
        for k in range(15): tube([(.105+.0423*k,-.56,.955),(.105+.0423*k,-.09,.955)],.004,inox(.3,'y'))
        for yy in (-.56,-.09): tube([(.09,yy,.955),(.71,yy,.955)],.006,inox(.3,'x'))
        if det: carnes(.16,-.48,.965)
        # coifa trapezoidal preta e chaminé
        hood((-.01,-.64,1.34),(.81,.0,1.34),(.24,-.42,1.92),(.56,-.10,1.92),flat('#22201e',.45,.5)); bx(-.012,-.645,1.27,.812,.0,1.345,flat('#22201e',.45,.5),.003); bx(.25,-.41,1.92,.55,-.11,3.6,flat('#22201e',.45,.5),.002)
        # bancada
        base(.81,2.69,.60,.82,[(1.05,'d'),(.78,'x'),(.9,'g3')],SG); tampo(.805,2.70,-.64,0,.82,.86,(1.10,-.46,1.52,-.16),Q)
        w=1.88*1.05/2.73; a=.81+w; b=a+1.88*.78/2.73; bx(a+.004,-.618,.105,b-.004,-.596,.81,flat('#0d0e0f',.08,0,.5),.002); bx(a+.05,-.6195,.15,b-.05,-.618,.77,frigobar_vidro(noite),0); tube([(a+.03,-.622,.25),(a+.03,-.65,.25),(a+.03,-.65,.68),(a+.03,-.622,.68)],.006,inox(.25,'z')); area((a+b)/2,-.60,.74,.30,.02,1.2 if noite else .6,'#ffe7c4',(90,0,0),glossy=False)
        cub(1.10,-.46,1.52,-.16,.862); tube([(1.31,-.08,.86),(1.31,-.08,1.16),(1.31,-.12,1.22),(1.31,-.22,1.22),(1.31,-.24,1.14)],.011,BLACK,bez=True)
        # prateleiras
        for z in (1.52,1.88): bx(.98,-.26,z,2.62,-.03,z+.03,wood('freijo','x'),.002); area(1.80,-.06,z-.004,1.55,.02,5 if noite else 2.2,'#ffcf96',(18,0,0),glossy=False)
        if det:
            for i in range(5): copo(1.06+.085*i,-.14,1.55,.032,.11)
            livros_deitados(1.70,-.14,1.55,2,8,.24,.18,2); vaso(1.92,-.14,1.55,'bojo','#a96a50',.7); garrafa(2.10,-.14,1.55,'#2f3a24',.29); garrafa(2.19,-.13,1.55,'#6e3a1c',.27); garrafa(2.28,-.14,1.55,'#c9a24a',.25); trailing(2.50,-.13,1.60,6,.45,71,.04,.03,.05); pot(.06,.10,flat('#efe8dc',.6),2.50,-.14,1.55)
            vaso(1.10,-.14,1.91,'alto','#efe8dc',.7); tigela(1.36,-.14,1.91,.10,.06,'#8b9a7f'); pot(.065,.11,flat('#c06a48',.8),1.62,-.14,1.91); broad(1.62,-.14,2.01,20,.12,72,None,.18,.03,.03); prato(1.90,-.14,1.91,.12,'#efe8dc'); prato(1.90,-.14,1.925,.12,'#efe8dc'); prato(1.90,-.14,1.94,.11,'#a96a50'); vaso(2.40,-.14,1.91,'baixo','#3a3631',.8)
            tabua_deitada(1.92,-.32,.86); tigela(2.38,-.30,.86,.14,.075,'#efe8dc'); frutas(2.38,-.30,.875,7,5,cols=('#d9b32c','#8aa23a','#8aa23a'),R0=.07); garrafa(.92,-.12,.86,'#6e6a1c',.27,.03); vaso(2.60,-.14,.86,'cil','#3a3631',.7); utensilios(2.60,-.14,.90)
    # painel vazado entre gourmet e lavanderia
    xs=5.275; 
    for k in range(17): yy=6.22+.052*k; bx(xs-.02,yy,Z,xs+.02,yy+.026,2.62,wood('freijo','z'),.002)
    bx(xs-.024,6.21,2.58,xs+.024,yN(5.27)-.01,2.63,wood('freijo','y'),.002)
    # lavanderia na parede direita (frente para -x)
    ym=6.28
    with at(xT(ym)-.012,ym,Z,-(90+AT)):  # x local cresce para -y
        for a in (-.96,.94): bx(a,-.62,0,a+.025,-.0,.88,SG,.001)
        tampo(-.975,.98,-.64,0,.88,.92,(-.86,-.38,-.52,-.12),Q)
        maquina(.34,.93,'lava'); maquina(-.28,.32,'roupa'); 
        base(-.94,-.30,.60,.88,[(1,'d')],SG); cub(-.86,-.52,-.38,-.12,.922,.24); tube([(-.62,-.06,.92),(-.62,-.06,1.18),(-.62,-.10,1.24),(-.62,-.20,1.24),(-.62,-.22,1.17)],.011,BLACK,bez=True)
        zt=zellige('#8b9a83','#a4b099',.10,.10,'yz','#d8d2c6',.14,ang=-0); bx(-.97,-.020,.92,.97,-.011,1.52,zt,0)
        bx(-.97,-.36,1.52,.97,-.012,2.18,SG,.001); fronts(-.97,.97,-.36,1.522,2.178,[(1,'dl'),(1,'d'),(1,'dl'),(1,'d')],SG); area(0,-.20,1.515,1.8,.03,6 if noite else 3.2,'#ffd6a4',(0,0,0),glossy=False)
        if det:
            with at(.20,-.30,.92): cesto(.0,0,0)
            garrafa(-.16,-.12,.92,'#8a5a2a',.21,.034); garrafa(-.06,-.12,.92,'#efe8dc',.19,.034,False); pot(.055,.10,flat('#c06a48',.8),.72,-.13,.92); bushy(.72,-.13,1.01,46,.17,.012,81,None,1.1,.03,.03); toalhas_dobradas(.50,-.30,.92)
    # varal de teto
    for k in range(6): xx=5.56+.13*k; tube([(xx,5.42,2.16),(xx+.03,6.98,2.16)],.006,TRIM)
    for yy in (5.42,6.98): tube([(5.50,yy,2.16),(6.28,yy,2.16)],.009,TRIM); 
    for (a,b_) in ((5.60,5.42),(6.18,5.42),(5.62,6.98),(6.20,6.98)): tube([(a,b_,2.16),(a,b_,2.62)],.0025,TRIM)
    if det and roupas:
        for (xx,y0,w,c1,c2,L) in ((5.56,5.60,.42,'#f1ebe0','#e6dfd2',.55),(5.69,6.18,.46,'#b9a990','#ab9a80',.60),(5.95,5.70,.40,'#8b957f','#7f8a73',.48)): pano(xx,y0,2.16,w,L,fabric(c1,c2,weave=300,b=.6))
    # banco sob a janela do escritorio, mesa e bancos
    bx(3.42,4.19,Z,5.58,4.60,.30,wood('freijo','x'),.003); 
    with at(4.50,4.39,.30): cushion(2.12,.40,.09,fabric('#cfc4b2','#c1b5a1',b=.6),.03,.008,.0015,seed=90,n=26)
    for i,(xx,mt,s) in enumerate(((3.66,fabric('#a96a50','#9a5e46',b=.5),.44),(4.02,boucle('#ece4d6','#d6cab7'),.40),(5.30,fabric('#858c7a','#787f6d',b=.5),.44))):
        with at(xx,4.27,.39+s*.47,0,0,0):
            with at(0,0,0,(6,-7,5)[i],-74+180): pillow(s,s,.15,mt,100+i)
    mt=wood('freijo','x',.42); 
    for k in range(5): bx(3.55,4.74+.146*k,.61,5.05,4.74+.146*k+.138,.65,mt,.004)
    for x in (3.70,4.86): bx(x,4.80,Z,x+.05,4.85,.61,BLACK,.002); bx(x,5.36,Z,x+.05,5.41,.61,BLACK,.002); bx(x,4.80,.56,x+.05,5.41,.61,BLACK,.002)
    for i,x in enumerate((3.84,4.30,4.76)):
        with at(x,5.72+(.03 if i==1 else 0),Z,(4,-6,3)[i]):
            cadeira(wood('freijo','z'),fabric('#e6dccb','#d9cebb',b=.5))
    if det:
        with at(0,0,-.10): pass
        zt=.65
        for x in (3.84,4.76): cyl(x,5.32,zt,zt+.005,.16,rug('#c9b28a','#b0986f'),seg=56); prato(x,5.32,zt+.005,.125); prato(x,5.32,zt+.014,.09,'#8b9a7f')
        for x in (3.90,4.70): cyl(x,4.92,zt,zt+.005,.16,rug('#c9b28a','#b0986f'),seg=56); prato(x,4.92,zt+.005,.125); prato(x,4.92,zt+.014,.09,'#a96a50')
        vaso(4.30,5.12,zt,'bojo','#efe8dc',.85); ramos(4.30,5.12,zt+.18,9,.36,95,leaf=.05); 
        for x,y in ((4.05,5.17),(4.56,5.17),(4.12,4.90),(4.92,5.10)): taca(x,y,zt)
        if noite:
            for x in (4.12,4.50): vela(x,5.06,zt,.03,.08)
    # muro esquerdo: capeamento, floreira e brise
    bx(2.17,4.17,1.05,2.36,yN(2.3),1.08,Q,.002); 
    for k in range(24): yy=4.24+.085*k; bx(2.21,yy,1.08,2.30,yy+.022,2.62,wood('freijo','z'),.002)
    bx(2.20,4.18,2.58,2.31,6.36,2.64,wood('freijo','y'),.002)
    bx(2.345,4.30,Z,2.63,6.30,.38,LW,.003); bx(2.365,4.32,.34,2.61,6.28,.36,flat('#2f241b',.95),0)
    s=101; r=random.Random(7)
    for k,y in enumerate((4.48,4.84,5.18,5.52,5.84,6.14)):
        kd=k%3
        if kd==0: broad(2.48,y,.34,34,.24,s+k,leafm('#31562b','#5f8a42',.32,.28),.62,.06,.08)
        elif kd==1: bushy(2.48,y,.34,60,.55,.040,s+k,leafm('#55763a','#94b05c',.42,.32),.95,.06,.10)
        else: broad(2.48,y,.34,30,.18,s+k,leafm('#48703a','#86a653',.36,.3),.45,.06,.08)
    trailing(2.62,5.0,.36,8,.36,111,.01,.5,.05); trailing(2.62,5.9,.36,6,.34,112,.01,.3,.05)
    if teto: cobertura(noite)
def cobertura(noite=False):
    # forro ripado de madeira sob painel isolado + faixa de vidro junto à casa
    y0=5.05; MT=flat('#1d1b1a',.45,.5); fr=wood('freijo','x')
    pts=lambda y:(2.20,xT(y)); 
    extr(Polygon([(2.19,y0),(xT(y0)+.02,y0),(xT(7.3)+.02,yN(7.2)-.0),(2.19,yN(2.19)-.0)]).difference(sbox(2.60,6.62,3.02,7.05)),2.72,2.84,flat('#e9e5dd',.6))
    y=y0+.03
    while y<7.05:
        x1=min(xT(y),7.18)-.02; x0=2.34
        if y+.045>6.60: segs=[(2.34,2.58),(3.04,x1)]
        else: segs=[(x0,x1)]
        if y<yN(4.5)-.05:
            for a,b_ in segs: bx(a,y,2.685,b_,y+.050,2.715,fr,.002)
        y+=.062
    bx(2.34,y0+.0,2.715,7.1,7.25,2.7195,flat('#2a1f16',.9),0) if False else None
    for yy in (4.19,y0-.03): bx(2.20,yy,2.62,xT(yy)-.0,yy+.05,2.72,MT,.002)
    for x in (2.24,3.36,4.48,5.60,6.72): bx(x,4.2,2.64,x+.04,y0,2.72,MT,.002)
    bx(2.20,4.18,2.722,xT(4.6)-.0,y0+.0,2.732,pane('#e9f2f1'),0)
    for x in (3.10,3.95,4.80): 
        for y in (5.55,6.35): downlight(x,y,2.685,16 if noite else 7,'#ffd9ae',85)
    for x in (5.95,6.5): downlight(x,6.0,2.685,14 if noite else 8,'#ffe2c2',85)
    if noite: 
        for i in range(2): pendente_palha(3.92+.76*i,5.10,1.45,2.70,.17,.17,power=14)
        festao()
def festao():
    n=16
    for j,(p,q) in enumerate((((2.36,4.30,2.45),(6.60,4.30,2.45)),((2.36,4.95,2.48),(6.72,4.95,2.48)))):
        p,q=Vector(p),Vector(q); pts=[p.lerp(q,i/40)-Vector((0,0,.10*math.sin(math.pi*((i/40*4)%1)))) for i in range(41)]; tube(pts,.003,BLACK)
        for i in range(n): a=pts[int((i+.5)/n*40)]; cyl(a.x,a.y,a.z-.035,a.z-.005,.010,BLACK); lathe([(0,-.075),(.018,-.068),(.026,-.05),(.018,-.035),(.009,-.03)],glow('#ffc985',22),18,a.x,a.y,a.z)
        for i in range(4): a=pts[5+10*i]; point(a.x,a.y,a.z-.05,5,'#ffc27a',.03)
@memo
def _fv(n): return flat('#0b0c0d',.03,0,.8)
def frigobar_vidro(noite): return _fv(noite)
