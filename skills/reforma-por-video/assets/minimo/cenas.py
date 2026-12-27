"""python3 cenas.py sala p     (cena: sala | cima ; qualidade: t p m f)"""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.environ.get('SKILL_SCRIPTS') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','scripts')]
from casca import *
import casca as K, geo as G
nome,q=sys.argv[1],(sys.argv[2] if len(sys.argv)>2 else 'p'); cima=nome=='cima'; CFG['luminarias']=not cima; saida=nome+('' if q=='f' else '_'+q)+'.png'
casca(G,ZT=2.4 if cima else 2.95,teto=not cima,pisos=dict(banho=tiles(.6,.6)),tetos=dict(banho=2.45),corte=flat('#3b3733',.8) if cima else None)
rodapes_auto(G,('social','quarto'),[G.B(1.28,.1,3.3,.8)])
for k in ('jsala','jquarto'): v,a,b=G.vaos[k]; janela(v,a,b)
v,a,b=G.vaos['jbanho']; janela(v,a,b,1,axis='y',gl=fluted()); porta(G.vaos['entrada'][0]); porta(G.vaos['quarto'][0],axis='y'); porta(G.vaos['banho'][0],axis='y')
with at(.17,3.6,0,90): sofa(2.0,.90,cus=((-.62,0,.46,6,fabric('#a96a50','#9a5e46',b=.5),1),(.60,0,.44,-6,boucle('#ece4d6','#d6cab7'),2)))
bx(.7,2.7,0,2.3,4.5,.015,rug('#e6dccb','#d2c5b0'),.006); cyl(1.65,3.6,.015,.33,.10,travertine()); cyl(1.65,3.6,.33,.37,.35,travertine(),bev=.008,seg=64); livros_deitados(1.6,3.65,.37,2,3); vaso(1.75,3.45,.37,'bojo','#efe8dc',.7); ramos(1.75,3.45,.52,6,.35)
ficus(.45,4.75,0,1.7,7)
Q=quartz()
with at(3.20,.152,0,180):   # bancada no fundo, olhando para +y; x local corre para -x
    base(0,1.90,.58,.86,[(1,'d'),(1.2,'g3'),(1,'dl')],VERDE); tampo(0,1.90,-.61,0,.86,.90,(.70,-.50,1.15,-.12),Q); cub(.70,-.50,1.15,-.12,.90); bx(0,-.33,1.45,1.90,0,2.2,OAK,.001); fronts(0,1.90,-.33,1.452,2.198,[(1,'d'),(1,'d'),(1,'dl')],OAK); garrafa(.25,-.15,.90); tabua(1.6,-.04,.90)
with at(4.75,5.02,0,0):
    with at(rz=0): cushion(1.60,1.98,.26,fabric('#b9aa94'),.03,0,.001,y=-.99,z=.08); cushion(1.58,1.96,.24,flat('#f4f0e8',.9),.06,.006,.001,y=-.99,z=.34); edredom(1.58,1.98,fabric('#e9e2d6','#ddd4c5',weave=700,b=.22))
    for s in (-1,1):
        with at(s*.40,-.20,.80,0,66): pillow(.66,.50,.20,fabric('#f3eee5'),s+3)
if not cima:
    for x,y in ((1.0,1.0),(1.0,2.4),(2.2,2.4),(1.0,4.2),(2.2,4.2)): downlight(x,y,2.70,11)
    if nome!='sala': curtain((.35,4.97),(3.05,4.97),.01,2.66,sheer(),24,.03,3)
    ceu(); v,a,b=G.vaos['jsala']; luz_janela(v,a,b,'n',90); v,a,b=G.vaos['jquarto']; luz_janela(v,a,b,'n',60)
    camera((2.95,4.72,1.28),(1.35,.6),18.5,(0,-.035)); foto(saida,q,.45)
else:
    ceu(1.15,(58,120,2.6)); vista_de_cima(3.0,2.6,6.8); foto(saida,q,.55,quadrada=True,alpha=True)
