"""Câmeras e luz do exemplo completo. Uso: python3 cenas.py NOME [t|p|m|f]
t = enquadramento (10 s), p = prévia (30 s), m = conferência (2 min), f = final (4 a 5 min em 2 núcleos).
Antes, rode scripts/quadros_arte.py na pasta de trabalho para criar ./tex."""
import sys,os
AQUI=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQUI,os.environ.get('SKILL_SCRIPTS') or os.path.join(AQUI,'..','..','scripts')]
from cena_lib import *
from moveis import *
from casa import *
from casca import foto
import geo as G, planta as PL
def portal(b,z0,z1,out,power,c='#f3f7ff'):
    """luz de céu entrando pela janela"""
    x0,y0,x1,y1=b.bounds; cx,cy=(x0+x1)/2,(y0+y1)/2; rot={'n':(90,0,180),'s':(90,0,0),'e':(90,0,90),'w':(90,0,-90)}[out]; o={'n':(0,.16),'s':(0,-.16),'e':(.16,0),'w':(-.16,0)}[out]; w=(x1-x0) if out in 'ns' else (y1-y0)
    a=area(cx+o[0],cy+o[1],(z0+z1)/2,w,z1-z0,power,c,(0,0,0),glossy=False); d=Vector((-o[0],-o[1],0)); a.matrix_world=Matrix.Translation((cx+o[0],cy+o[1],(z0+z1)/2))@d.to_track_quat('-Z','Y').to_matrix().to_4x4(); return a
def ext_social():
    # vizinho claro atrás da cortina, fundo do corredor
    bx(-4,7.2,-3,1.9,7.4,7,paint('#d9cfbf',.9),0); bx(-6,-7.4,-3,7,-7.2,5,paint('#e3ddd2',.9),0)
def social(canto=True):
    shell(); rodapes(('social',)); sala(armchair=canto); cozinha(); jantar(); ext_social()
    world(None,1.15,tint='#dfe9f5'); sun(52,68,3.2)
    portal(G.janelas['sala'],.9,2.33,'n',85); portal(PL.p_terr,.1,2.2,'n',55); portal(G.portas['servico'],.1,2.05,'s',40); portal(G.janelas['cobogo'],1.62,2.24,'s',46); area(-1.6,-1.6,2.66,1.6,1.6,16,'#fff6ea',(0,0,0),glossy=False); area(.7,-1.4,2.56,.7,1.8,9,'#fff6ea',(0,0,0),glossy=False); portal(G.janelas['blocos'],1.7,2.3,'s',9); portal(G.janelas['coz'],1.65,2.3,'e',7)
S={}
def shot(f): S[f.__name__]=f; return f
@shot
def sala_cozinha(): social(False); camera((1.98,3.80,1.28),(.98,-1.55),18.5,(0,-.035)); return dict(exp=.45)
@shot
def cozinha_sala(): social(); camera((.20,-3.14,1.34),(.80,1.2),19,(0,-.03)); return dict(exp=.45)
@shot
def jantar_(): social(); camera((-2.56,-3.08,1.30),(.30,-.55),18.5,(0,-.03)); return dict(exp=.55)
@shot
def jantar2(): social(); camera((-2.66,-.24,1.30),(.10,-2.55),18,(0,-.03)); return dict(exp=.55)

def predio(x0,x1,y,z0,z1,c='#d9d2c4',seed=1,face=-1):
    """fachada genérica ao longe"""
    r=random.Random(seed); m=paint(c,.9); bx(x0,y,z0,x1,y+3,z1,m,0); g=flat('#2c3136',.15,0,.6); f=flat('#8f8a80',.6); z=z0+1.0
    while z<z1-1.6:
        x=x0+.8
        while x<x1-1.4: bx(x,y-.02,z,x+1.1,y+.02,z+1.2,g,0); bx(x-.06,y-.05,z-.08,x+1.16,y,z,f,0); x+=2.1
        z+=2.9
def ext_norte():
    predio(-14,-3,15,-12,14,'#e2d8c2',1); predio(-1,9,17,-12,17,'#d5d0c6',2)
@shot
def quarto_():
    shell(); rodapes(('quarto',)); quarto(); ext_norte(); world(None,1.1,tint='#dfe9f5'); sun(40,70,2.6)
    portal(G.janelas['janelao'],1.15,2.32,'n',120); area(-1.0,.95,2.30,1.2,.8,9,'#fff1e0',(0,0,0),glossy=False)
    camera((-.38,.86,1.22),(-2.55,3.05),18,(0,-.045)); return dict(exp=.45)
@shot
def quarto2():
    shell(); rodapes(('quarto',)); quarto(); ext_norte(); world(None,1.1,tint='#dfe9f5'); sun(40,70,2.6)
    portal(G.janelas['janelao'],1.15,2.32,'n',120); area(-1.6,3.5,2.30,1.6,.6,9,'#fff1e0',(0,0,0),glossy=False)
    camera((-.36,3.70,1.25),(-2.45,1.05),18,(0,-.045)); return dict(exp=.45)
@shot
def escritorio_():
    shell(); rodapes(('q2',)); escritorio(); terraco(roupas=False); fora(); luz_dia()
    portal(G.janelas['q2'],.98,2.28,'n',95); area(4.9,1.6,2.66,1.4,.8,12,'#fff1e0',(0,0,0),glossy=False)
    camera((3.36,1.16,1.28),(5.05,3.35),18,(0,-.04)); return dict(exp=.45)
@shot
def escritorio2():
    shell(); rodapes(('q2',)); escritorio(planta=False); terraco(roupas=False); fora(); luz_dia()
    portal(G.janelas['q2'],.98,2.28,'n',95); area(4.9,1.6,2.66,1.4,.8,12,'#fff1e0',(0,0,0),glossy=False)
    camera((3.42,3.80,1.28),(5.35,1.45),18,(0,-.04)); return dict(exp=.45)
@shot
def banho_foto():
    shell(); banho_(); world(None,1.0,tint='#dfe9f5')
    portal(G.janelas['banho'],1.72,2.34,'s',28); area(5.0,.05,2.42,1.5,.7,20,'#fff3e4',(0,0,0),glossy=False)
    camera((4.27,.68,1.34),(5.36,-.55),16,(0,-.06)); return dict(exp=.45)
def fora(noite=False):
    bx(-3.2,8.4,-9,1.5,13,3.1,paint('#d8cdb9',.95),0); predio(-15,-5.5,12,-12,15,'#e6dfce',3); predio(3,15,19,-12,20,'#d9d3c8',4)
    # copa de árvore além do muro
    for (cx,cy,cz,s) in ((-1.6,5.2,.3,1.0),(-2.4,6.6,.7,1.2),(-1.2,3.2,-.2,.9)): copa(cx,cy,cz,s)
    if noite: world(None,1.0,tint='#2f4670')
    else: world(None,1.25,tint='#dbe8f6')
def copa(x,y,z,s):
    r=random.Random(int(x*100)); it=[]
    for k in range(420):
        v=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.8))).normalized()*r.uniform(.6,1)*s; d=(v+Vector((r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(-.2,.5)))).normalized(); it.append((Vector((x,y,z))+v,d,(0,0,1),.26,.12,.6,.2))
    _leaves(it,sh_ov,leafm('#4f6e3a','#8ba65a',.5,.35),nu=3,nv=4)
def externo(noite=False,roupas=True):
    shell(); terraco(noite,roupas=roupas); fora(noite); escuro()
def escuro():
    x0,y0,x1,y1=PL.p_terr.bounds; yc=4.085
    for a in ((x0,x0+.045,-.09,2.25),(x1-.045,x1,-.09,2.25),(x0,x1,2.205,2.25)): bx(a[0],yc-.035,a[2],a[1],yc+.035,a[3],BLACK,.002)
    for a in ((x0+.05,x0+.095,.0,2.2),(x1-.095,x1-.05,.0,2.2),(x0+.05,x1-.05,.0,.09),(x0+.05,x1-.05,2.12,2.2)): bx(a[0],yc-.02,a[2],a[1],yc+.02,a[3],BLACK,.002)
    bx(x0+.09,yc-.004,.08,x1-.09,yc+.004,2.13,pane(),0); janela(G.janelas['q2'],.95,2.30,2); area(1.5,2,2.7,2.5,3,40,'#ffe6c8',(0,0,0)); area(4.9,2.4,2.7,1.5,2,25,'#ffe6c8',(0,0,0))
def luz_dia(): sun(56,152,4.0,size=2); area(4.6,5.7,2.60,3.6,1.7,34,'#fffaf2',(0,0,0),glossy=False); a=area(2.40,5.2,1.85,2.0,1.5,46,'#eef5ff',(0,0,0),glossy=False); a.matrix_world=Matrix.Translation((2.42,5.2,1.85))@Vector((1,0,-.15)).to_track_quat('-Z','Y').to_matrix().to_4x4()
@shot
def varanda(): externo(roupas=False); luz_dia(); camera((6.12,4.42,1.26),(3.12,6.22),18.5,(0,-.035)); return dict(exp=.35)
@shot
def churrasco(): externo(roupas=False); luz_dia(); camera((5.02,5.62,1.34),(2.78,6.62),22,(0,-.03)); return dict(exp=.35)
@shot
def varanda2(): externo(); luz_dia(); camera((2.74,4.36,1.27),(6.0,6.25),17.5,(0,-.035)); return dict(exp=.35)
@shot
def varanda_noite():
    externo(True,False); area(4.6,5.6,2.60,3.6,1.8,8,'#ffe0bd',(0,0,0),glossy=False); area(3.6,4.6,2.55,2.4,.7,5,'#ffd9b0',(0,0,0),glossy=False)
    camera((6.12,4.42,1.26),(3.12,6.22),18.5,(0,-.035)); return dict(exp=.95)
@shot
def planta3d():
    CFG['luminarias']=False
    CAP=flat('#3b3733',.8); shell(2.40,False,CAP); rodapes(); sala(cortina=False); cozinha(); jantar(); quarto(cortina=False); escritorio(); banho_(); terraco(teto=False,roupas=False)
    pot(.10,.2,flat('#efe8dc',.7),2.80,-2.7,0)
    for y in (-2.9,-2.3,-1.7,-1.1): bushy(2.80,y,0,34,.30,.03,int(-y*10),None,1,.05,.05)
    world(None,1.15,tint='#eef3fa'); sun(58,120,2.6,'#fff3e2',5)
    camera((2.08,2.06,27),(2.08,2.07,0),76,(0,0),pitch=True); o=SC.camera; o.rotation_euler=(0,0,0); o.data.clip_start=24.0; return dict(exp=.55,look='AgX - Medium High Contrast',alpha=True)
if __name__=='__main__':
    nome=sys.argv[1] if len(sys.argv)>1 else ''; q=sys.argv[2] if len(sys.argv)>2 else 'p'
    if nome not in S: sys.exit('cenas: '+' '.join(S))
    k=S[nome](); foto(f'{nome}_{q}.png' if q!='f' else f'{nome}.png',q,k.pop('exp'),quadrada=nome=='planta3d',**k)
