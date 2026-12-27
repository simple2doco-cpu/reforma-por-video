"""Exemplo completo: planta atual, demolir/construir e proposta mobiliada."""
import sys,os
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQUI,os.environ.get('SKILL_SCRIPTS') or os.path.join(AQUI,'..','..','scripts')]
from planta_lib import *
from geo import *
quadro(-4.05,8.05,12.05,12.25)
allrooms=unary_union([sala,hall,q2,banho,janelao,cozinha,q3,corredor,terraco])
baixo_u=unary_union(baixos)

def cotas(d):
    yb=SY-eS-.55
    d.dim((WX,yb),(-.27,yb),'2,80'); d.dim((0,yb),(1.87,yb),'1,87'); d.dim((2.02,yb),(2.94,yb),'0,92')
    xl=WX-eW-.32
    d.dim((xl,SY),(xl,-.05),'3,17',vert=True); d.dim((xl,.10),(xl,NY),'3,90',vert=True)
    yt=yN(4.7)+.50
    d.dim((2.34,yt),(xT(7.3),yt),'4,86')
    d.dim((1.98,4.17),(1.98,yN(2.34)),'2,95',vert=True)

def louca_banho(d,novo=False):
    # chuveiro
    d.pl([(5.07,-.67),(5.07,.78)],1.6)
    if not novo: d.pl([(5.17,-.67),(5.17,.78)],1.6)
    for a,b in (((5.17,-.67),(xQ(.78),.78)),((5.17,.78),(xQ(-.67),-.67))): d.line(a,b,.9,GRY)
    # vaso e lavatório
    d.rect(4.64,-.67,5.02,-.49,'#fff',r=.04); d.ell(4.83,-.27,.17,.23)
    if novo: d.rect(4.18,-.67,4.62,-.28,'#fff',r=.02); d.ell(4.40,-.48,.14,.11)
    else: d.rect(4.20,-.67,4.62,-.27,'#fff',r=.12); d.ell(4.41,-.47,.14,.11)

def atual():
    d=D()
    d.poly(outer,'#fff')
    for r,c in ((sala,'#fbf9f5'),(hall,'#fbf9f5'),(q2,'#fbf9f5'),(q3,'#fbf9f5'),(banho,'#eef1f0'),(cozinha,'#f3ece2'),(janelao,'#dcdcdd'),(corredor,'#d5d8d8'),(terraco,'#f0cdbf')): d.poly(r,c)
    for v in portas.values(): d.poly(v,'#fbf9f5')
    lt='#e6e1d9'
    d.tiles(sala.union(hall),.335,lt,oy=.05,ox=.05); d.tiles(q2,.335,lt); d.tiles(q3,.335,lt); d.tiles(janelao,.335,'#c6c6c9'); d.tiles(cozinha,.355,'#e0d5c6')
    d.tiles(banho,.275,'#dbe0df'); d.tiles(corredor,.41,'#c1c6c6'); d.tiles(terraco,.157,'#e8b9a7',step2=.08,w=.7)
    vaos=unary_union(list(portas.values())+list(janelas.values()))
    walls=outer.difference(allrooms).difference(vaos).difference(baixo_u)
    d.poly(walls,INK)
    d.poly(unary_union([stub,prumada,pil_se,pil_nw,pil_sw,pil_c]),INK)
    d.poly(baixo_u.difference(portas['portao']),'#b9b2a8',f'stroke="{INK}" stroke-width="1.6"')
    for k in ('sala','janelao','q2','banho','cobogo','blocos','interna'): d.win(janelas[k])
    d.win(janelas['coz'],False)
    # portas
    d.door(2.93,0,(-1,0),(0,1),.80,86); d.door(.96,0,(1,0),(0,1),.70,112); d.door(0,3.15,(0,-1),(1,0),.60,146); d.door(0,1.95,(0,1),(1,0),.60,158)
    d.door(3.12,4.0,(-1,0),(0,-1),.70,86); d.door(3.26,.94,(1,0),(0,1),.70,84); d.door(4.18,.66,(0,-1),(1,0),.60,88)
    d.door(-.27,-2.55,(0,1),(-1,0),.70,172,arc=False); d.door(.86,SY,(-1,0),(0,1),.80,8,arc=False); d.door(2.88,SY,(-1,0),(0,1),.80,8,arc=False)
    # louças e fixos
    d.rect(0.0,-1.49,.58,-.17,'#fff'); d.rect(.14,-1.06,.46,-.62,'#e8ecec',r=.05)
    louca_banho(d)
    d.rect(WX,.10,-.27,.68,'#f2d9b8'); d.rect(-.80,.16,-.34,.60,'#fff',r=.05); d.line((-1.0,.10),(-1.0,.68),1.2)
    d.rect(-.59,-.96,-.27,-.62,'#fff',GRY)
    d.poly(caixa,'#f4f2ee',f'stroke="{INK}" stroke-width="1.8"'); x0,y0,x1,y1=caixa.bounds; d.line((x0+.02,y0),(x1-.06,y1),1,GRY); d.line((x0+.13,y1),(x1-.08,y0),1,GRY)
    d.circ(5.45,6.05,.08,'#fff'); d.txt(5.45,5.72,'ralo',22,500,GRY); 
    # toldo existente
    d.pl([(2.42,4.17),(2.42,5.25),(6.55,5.25),(6.55,4.17)],1.6,RED,extra='stroke-dasharray="12 8"')
    # rótulos
    d.label(1.55,2.18,'Sala','12,4 m²')
    d.label(-1.68,2.75,'Quarto 1','10,9 m²','janelão')
    d.label(4.86,2.75,'Quarto 2','9,6 m²',None)
    d.label(-1.80,-1.40,'Quarto 3','8,7 m²','pela cozinha')
    d.txt(1.12,-2.42,'Cozinha',33,700); d.txt(1.12,-2.74,'5,6 m²',29,500)
    d.line((5.75,.05),(6.42,.05),1.4,GRY); d.circ(5.75,.05,.035,INK); d.txt(6.48,.08,'Banho',33,700,anchor='start'); d.txt(6.48,-.24,'2,6 m²',28,500,anchor='start')
    d.txt(3.62,.33,'Hall',26,600)
    d.label(3.95,6.55,'Área externa','13,7 m²','sem cobertura'); d.txt(3.55,5.02,'toldo existente',24,500,RED); d.txt(6.22,4.62,'caixa de alvenaria',24,500,anchor='end')
    d.a(f'<g transform="rotate(-90 {X(2.52)} {Y(-1.75)})">'); d.txt(2.52,-1.75,'Entrada',33,700); d.a('</g>')
    d.a(f'<g transform="rotate(-90 {X(2.80)} {Y(-1.75)})">'); d.txt(2.80,-1.75,'3,3 m²',26,500); d.a('</g>')
    cotas(d); d.escala(4.35,-2.55)
    d.txt(5.85,-3.25,'Medidas estimadas pelo vídeo',24,500,GRY)
    d.pl([(2.48,SY-eS-.27),(2.48,SY-eS-.06)],3.4,RED); d.pl([(2.40,SY-eS-.15),(2.48,SY-eS-.05),(2.56,SY-eS-.15)],3.4,RED)
    return d

# ---------------------------------------------------------------- proposta
demo=unary_union([B(0,-.17,1.87,0).difference(portas['coz']),stub,B(-.27,SY,0,-.62).difference(portas['q3']),B(2.36,NY,2.42,NY+eN),B(3.12,NY,3.20,NY+eN)])
nova=unary_union([B(-.27,1.95,0,2.35),janelas['interna']])
p_quarto=B(-.27,2.35,0,3.15); p_terr=B(2.36,NY,3.20,NY+eN)
vaos_novos=unary_union([portas['portao'],portas['entrada'],portas['servico'],portas['q2'],portas['banho'],p_quarto,p_terr]+[v for k,v in janelas.items() if k!='interna'])
aberto=unary_union([B(-.001,-.18,1.871,.001),B(-.271,SY,.001,-.62)])
social=unary_union([sala,hall,coz_full.difference(unary_union([prumada,pil_se])),q3,aberto.difference(prumada)])
def paredes_novas(): return outer.difference(allrooms).difference(vaos_novos).difference(baixo_u).difference(aberto).difference(stub)
def fixas(d,c=INK): d.poly(unary_union([prumada,pil_se,pil_nw,pil_sw,pil_c]),c)

def obra():
    """demolir / construir"""
    d=D(); d.poly(outer,'#fff')
    keep=outer.difference(allrooms).difference(unary_union(list(portas.values())+list(janelas.values())+[vaos_novos])).difference(baixo_u).difference(demo)
    d.poly(keep,'#cfc9c0'); fixas(d,'#8f8779'); d.poly(baixo_u.difference(portas['portao']),'#e9e5de','stroke="#cfc9c0" stroke-width="1.4"')
    for k in ('sala','janelao','q2','banho','cobogo','blocos'): d.win(janelas[k])
    d.win(janelas['coz'],False)
    d.poly(demo,'#f2c230','stroke="#8a6a00" stroke-width="2"'); d.poly(nova,RED)
    d.rect(WX,.10,-.27,.68,'#f2c23055','#8a6a00',1.6)
    d.pl([(2.42,4.17),(2.42,5.25),(6.55,5.25),(6.55,4.17)],2,'#8a6a00',extra='stroke-dasharray="12 8"')
    d.poly(caixa,'#e9e5de','stroke="#8f8779" stroke-width="1.6"')
    def nota(x,y,t,tx,ty,ex,ey):
        d.line((x,y),(ex,ey),1.6,INK); d.circ(x,y,.05,INK)
        for i,l in enumerate(t.split('|')): d.txt(tx,ty-.32*i,l,28,600,INK,halo='#fff')
    nota(.95,-.085,'abre sala|e cozinha',.95,-.80,.95,-.52); nota(-.135,-1.25,'abre cozinha|e jantar',-1.55,-1.32,-.66,-1.25)
    nota(-.135,2.15,'fecha parte|do vão duplo',-1.55,2.20,-.74,2.23); nota(-1.63,.03,'fecha a janela',-1.68,-.52,-1.63,-.26)
    nota(-1.68,.45,'sai o armário|com tanque',-1.68,1.40,-1.68,.98); nota(3.16,4.085,'porta de vidro|mais larga',4.70,3.30,4.45,3.57); nota(4.6,5.25,'sai o toldo',4.6,5.72,4.6,5.62)
    nota(.31,-1.71,'sai o ressalto',.94,-2.42,.72,-2.16)
    d.txt(4.05,-1.75,'Amarelo: demolir',29,700,'#8a6a00',anchor='start'); d.txt(4.05,-2.15,'Vermelho: construir',29,700,RED,anchor='start'); d.txt(4.05,-2.55,'Cinza escuro: pilares',29,700,'#6f675b',anchor='start'); d.txt(4.05,-2.88,'e prumada, ficam',29,700,'#6f675b',anchor='start')
    return d


def proposta(rotulos=True):
    d=D(); d.poly(outer,'#fff')
    d.poly(social,'#f1e4cf'); d.poly(q2,'#f1e4cf'); d.poly(janelao,'#f1e4cf'); d.poly(banho,'#e9ecea'); d.poly(corredor,'#dfdcd5'); d.poly(terraco_full,'#e4e0d8')
    d.poly(vaos_novos,'#f1e4cf')
    lt='#e2d0b4'
    d.tiles(social,.2,lt,step2=1.2,oy=.3,w=1); d.tiles(q2,.2,lt,step2=1.2,oy=.5,w=1); d.tiles(janelao,.2,lt,step2=1.2,oy=.1,w=1)
    d.tiles(banho,.6,'#d3d9d6'); d.tiles(corredor,.6,'#cbc7be'); d.tiles(terraco_full,.6,'#d2cdc3',ox=.1,oy=.2)
    # tapetes
    d.rect(.55,.22,2.12,2.08,'#fbf8f2','#cdbfa8',1.4,.03); d.rect(-2.55,.98,-.52,3.78,'#fbf8f2','#cdbfa8',1.4,.03); d.rect(4.15,1.75,5.55,3.25,'#fbf8f2','#cdbfa8',1.4,.03)
    d.poly(paredes_novas(),INK); d.poly(nova,INK); fixas(d)
    d.poly(baixo_u.difference(portas['portao']),'#b9b2a8',f'stroke="{INK}" stroke-width="1.6"')
    for k in ('sala','janelao','q2','banho','cobogo','blocos'): d.win(janelas[k])
    d.win(janelas['coz'],False)
    # vigas projetadas
    for a in (B(0,-.17,1.87,0),B(-.27,SY,0,-.62)):
        x0,y0,x1,y1=a.bounds; d.rect(x0,y0,x1,y1,'none',GRY,1.4,extra='stroke-dasharray="14 7"')
    # portas
    d.door(2.13,0,(1,0),(0,1),.80,90); d.door(3.20,4.0,(-1,0),(0,-1),.84,84); d.door(3.26,.94,(1,0),(0,1),.70,84); d.door(4.18,.66,(0,-1),(1,0),.60,88)
    d.door(.86,SY,(-1,0),(0,1),.80,8,arc=False); d.door(2.88,SY,(-1,0),(0,1),.80,8,arc=False)
    d.rect(.015,2.95,.055,3.80,'#fff',INK,1.5); d.line((.035,2.35),(.035,3.95),1.2,INK,'stroke-dasharray="6 5"')
    # SALA
    d.rect(.06,.12,.96,2.20,FAB,r=.08); d.rect(.06,.12,.28,2.20,FAB,r=.06); d.rect(.06,.12,.96,.32,FAB,r=.06); d.rect(.06,2.00,.96,2.20,FAB,r=.06); d.line((.28,1.16),(.96,1.16),1.2)
    d.circ(1.52,1.32,.36,PEDRA); d.circ(1.66,.74,.22,WOOD)
    a=math.degrees(math.atan(.0842)); m=1.85; poly_s(d,rot_rect(xL(m)-.16,m,.28,1.90,-a),WOOD); poly_s(d,rot_rect(xL(m)-.05,m,.06,1.24,-a),INK)
    d.rect(1.02,3.12,1.74,3.84,FAB,r=.12,rot=0); d.rect(1.02,3.66,1.74,3.84,FAB,r=.08); planta_verde(d,.42,3.62,.30); d.circ(2.02,3.72,.14,'#fff')
    # COZINHA
    d.rect(1.27,-2.22,1.87,0,PEDRA); d.rect(1.17,-2.95,1.87,-2.25,'#e7e7e6'); d.line((1.17,-2.60),(1.87,-2.60),1.1); d.rect(1.40,-1.95,1.74,-1.45,AZ,r=.04)
    d.rect(1.34,-.70,1.80,-.10,'#3a3633',INK,1.4,.02)
    for cx,cy in ((1.46,-.25),(1.67,-.25),(1.46,-.55),(1.67,-.55)): d.circ(cx,cy,.07,'none','#fff',1.4)
    d.rect(-.47,-2.30,.33,-.62,PEDRA); d.poly(prumada,INK)
    # JANTAR
    d.rect(-2.17,-1.90,-.47,-1.05,WOOD,r=.03)
    for x in (-.80,-1.32,-1.84): cadeira(d,x,-.86); cadeira(d,x,-2.10,180)
    d.rect(WX,-2.45,-2.70,-.55,WOOD); planta_verde(d,-2.86,-.30,.20)
    # QUARTO
    d.rect(WX,.10,-.27,.70,'#f7f2ea'); d.line((WX,.62),(-.27,.62),1.1); 
    for x in (-2.37,-1.67,-.97): d.line((x,.10),(x,.70),1.1)
    d.rect(WX,.78,WX+.06,3.80,WOOD); d.rect(-3.00,1.40,-.97,3.33,'#fff',r=.05); d.rect(-2.52,1.40,-.97,3.33,FAB,r=.05)
    d.rect(-2.94,1.52,-2.58,2.30,'#fff',r=.08); d.rect(-2.94,2.43,-2.58,3.21,'#fff',r=.08)
    for y in (.86,3.42): d.rect(-3.0,y,-2.62,y+.42,WOOD); d.circ(-2.82,y+.21,.11,'#fff')
    d.rect(-.33,.95,-.27,2.05,INK)
    # ESCRITORIO
    d.rect(4.05,3.38,5.85,3.98,WOOD); d.rect(4.60,3.74,5.30,3.80,INK); cadeira(d,4.95,2.98,180,'#6b6660'); d.rect(4.05,.95,5.95,1.28,WOOD)
    for x in (4.68,5.32): d.line((x,.95),(x,1.28),1.1)
    b=math.degrees(math.atan(.183)); poly_s(d,rot_rect(xQ(2.40)-.46,2.40,.88,1.80,-b),FAB); poly_s(d,rot_rect(xQ(2.40)-.13,2.40+.06,.22,1.80,-b),FAB); planta_verde(d,3.62,3.62,.22)
    louca_banho(d,True)
    # AREA EXTERNA
    g=math.degrees(math.atan(.037)); cy=lambda x:yN(x)-.325
    poly_s(d,rot_rect(2.80,cy(2.80),.80,.63,g),'#6d5a4e'); poly_s(d,rot_rect(2.80,cy(2.80)-.02,.56,.36,g),'#2b2320'); 
    for k in range(6): d.line((2.56+.095*k,cy(2.8)-.18),(2.56+.095*k,cy(2.8)+.15),1.6,'#e0703a')
    poly_s(d,rot_rect(4.14,cy(4.14),1.86,.63,g),PEDRA); poly_s(d,rot_rect(3.62,cy(3.62),.46,.34,g),AZ); 
    poly_s(d,P((5.24,yN(5.24)),(5.30,yN(5.3)),(5.30,6.28),(5.24,6.28)),WOOD)
    L=lambda y0,y1,dp=.62,o=0:P((xT(y0)-dp-o,y0),(xT(y0)-o,y0),(xT(y1)-o,y1),(xT(y1)-dp-o,y1))
    poly_s(d,L(5.32,7.24),PEDRA); poly_s(d,L(5.36,5.94,.56,.03),'#eceff0'); poly_s(d,L(5.98,6.56,.56,.03),'#eceff0'); poly_s(d,L(6.66,7.14,.40,.10),AZ)
    d.circ(xT(6.27)-.31,6.27,.17,'#fff'); 
    for k in range(4): d.line((xT(5.65)-.50,5.45+.13*k),(xT(5.65)-.12,5.45+.13*k),1.1)
    for k in range(5): d.line((5.50+.14*k,5.45),(5.56+.14*k,6.95),1.4,GRY,'stroke-dasharray="10 6"')
    poly_s(d,caixa,'#d9d4ca'); planta_verde(d,6.62,4.86,.24)
    d.rect(3.40,4.19,5.60,4.62,FAB,r=.03); d.rect(3.55,4.72,5.05,5.47,WOOD,r=.03)
    for x in (3.85,4.30,4.75): cadeira(d,x,5.66,0,'#f4efe6')
    d.rect(2.36,4.35,2.62,6.30,'#cdbb9f')
    for y in (4.55,4.95,5.35,5.75,6.12): planta_verde(d,2.52,y,.15)
    d.pl([(2.38,5.06),(6.82,5.06)],1.8,'#6f8c93',extra='stroke-dasharray="16 7"')
    # ENTRADA
    d.rect(3.60,-.36,3.98,-.18,'#fff'); 
    for y in (-2.9,-2.35,-1.8,-1.25): planta_verde(d,2.82,y,.16)
    if rotulos:
        h='#f1e4cf'
        d.label(1.55,2.62,'Sala','12,4 m²',halo=h); d.txt(.56,-2.60,'Cozinha',32,700,halo=h); d.txt(.56,-2.90,'5,7 m²',27,500,halo=h)
        d.txt(-1.60,-2.72,'Jantar',34,700,halo=h); d.txt(-1.60,-3.03,'8,7 m²',27,500,halo=h)
        d.txt(-1.74,2.52,'Quarto',35,700); d.txt(-1.74,2.20,'cama king',28,500); d.txt(-1.74,1.90,'10,9 m²',28,500)
        d.txt(4.50,2.28,'Escritório',34,700,halo='#f6eedf'); d.txt(4.50,1.96,'9,6 m²',28,500,halo='#fbf8f2')
        d.txt(4.05,6.13,'Gourmet',34,700,halo='#e4e0d8'); d.txt(7.30,5.95,'Lavanderia',32,700,anchor='start',halo='#fff') if False else None
        d.a(f'<g transform="rotate(-81.3 {X(7.46)} {Y(6.15)})">'); d.txt(7.46,6.15,'Lavanderia',33,700); d.a('</g>')
        d.line((5.75,.05),(6.42,.05),1.4,GRY); d.circ(5.75,.05,.035,INK); d.txt(6.48,.08,'Banho',33,700,anchor='start'); d.txt(6.48,-.24,'2,6 m²',28,500,anchor='start')
        d.line((3.80,-.30),(4.12,-1.28),1.4,GRY); d.txt(4.12,-1.52,'aquecedor a gás',26,500,anchor='start'); d.txt(4.12,-1.80,'sai do banheiro',26,500,anchor='start')
        d.a(f'<g transform="rotate(-90 {X(2.40)} {Y(-1.75)})">'); d.txt(2.40,-1.75,'Entrada',32,700,halo='#dfdcd5'); d.a('</g>')
        d.txt(4.72,5.17,'vidro',22,500,'#5d7a81') if False else None
    d.escala(4.35,-2.75)
    d.pl([(2.48,SY-eS-.27),(2.48,SY-eS-.06)],3.4,RED); d.pl([(2.40,SY-eS-.15),(2.48,SY-eS-.05),(2.56,SY-eS-.15)],3.4,RED)
    cotas(d)
    return d
if __name__=='__main__':
    for n,f,t in (('atual',atual,'Planta baixa atual'),('obra',obra,'Planta de demolir e construir'),('proposta',proposta,'Planta baixa proposta, mobiliada')):
        open(n+'.svg','w',encoding='utf-8').write(f().svg(t,bg='#ffffff'))
    print('social',round(social.area,2))
