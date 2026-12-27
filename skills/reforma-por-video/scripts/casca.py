"""Casca 3D (paredes, vãos, pisos, tetos, rodapés) a partir da mesma geometria da planta.
`g` é um módulo ou objeto com:
  externo    Polygon do contorno, com as paredes externas
  ambientes  {nome: Polygon}  piso de cada cômodo JÁ na versão reformada (cômodos integrados = um polígono só)
  vaos       {nome: (Polygon, z0, z1)}  portas (z0=0) e janelas (z0=peitoril)
opcionais: muretas {nome: (Polygon, altura)}, vigas [(Polygon, z_inferior)], pilares [Polygon]"""
from moveis import *
CEIL_H=2.70
def _g(g,k,d): return getattr(g,k,d)
def casca(g,ZT=2.95,teto=True,pisos=None,tetos=None,corte=None,cor=None):
    """pisos/tetos: {ambiente: material}/{ambiente: altura}. teto=False e ZT=2.4 para a vista de cima (corte = cor do topo das paredes)."""
    pisos=pisos or {}; tetos=tetos or {}; cor=cor or WHITE; mur=_g(g,'muretas',{}); W=g.externo.difference(unary_union(list(g.ambientes.values()))).difference(unary_union([v[0] for v in g.vaos.values()]))
    if mur: W=W.difference(unary_union([m[0] for m in mur.values()]))
    for p in _g(g,'pilares',[]): W=W.union(p)
    extr(W.buffer(-.0004).buffer(.0004,join_style=2),-.14,ZT,cor,corte)
    for v,a,b in g.vaos.values():
        v=v.buffer(.0005)
        if a>0: extr(v,-.14,min(a,ZT),cor,corte)
        if b<ZT: extr(v,b,ZT,cor,corte)
    for m,h in mur.values(): extr(m,-.14,h,cor)
    if teto:
        for v,z in _g(g,'vigas',[]): extr(v,z,ZT,cor)
    for n,p in g.ambientes.items():
        so=unary_union([p]+[v for v,a,b in g.vaos.values() if a<=0 and v.buffer(.02).intersects(p)]).buffer(.0006); extr(so,-.13,-.001*list(g.ambientes).index(n),pisos.get(n) or floor_wood(1.2,.20,'y'))  # 1 mm de diferença: dois pisos na mesma altura no vão da porta saem pretos
        if teto and tetos.get(n,CEIL_H): extr(p.buffer(.03),tetos.get(n,CEIL_H),tetos.get(n,CEIL_H)+.06,CEIL)
def rodapes_auto(g,ambientes,livres=()):
    """rodapé em volta dos ambientes, com folga nas portas e nas áreas `livres` (armários, bancadas)"""
    for n in ambientes: rod(g.ambientes[n],[v.buffer(.0455) for v,a,b in g.vaos.values() if a<=0]+list(livres))  # .0455 = largura do alizar da porta: se o rodapé entrar embaixo dele aparece um risco preto
def luz_janela(v,z0,z1,lado,power=70,c='#f3f7ff'):
    """painel de céu do lado de fora do vão. lado = para onde a janela olha: 'n','s','e','w'"""
    x0,y0,x1,y1=v.bounds; ox,oy={'n':(0,.16),'s':(0,-.16),'e':(.16,0),'w':(-.16,0)}[lado]; p=Vector(((x0+x1)/2+ox,(y0+y1)/2+oy,(z0+z1)/2)); a=area(*p,(x1-x0) if lado in 'ns' else (y1-y0),z1-z0,power,c,glossy=False); a.matrix_world=Matrix.Translation(p)@Vector((-ox,-oy,0)).to_track_quat('-Z','Y').to_matrix().to_4x4(); return a
def ceu(forca=1.1,sol=(50,70,3.0)):
    world(None,forca,tint='#dfe9f5')
    if sol: sun(*sol)
def vista_de_cima(cx,cy,larg,altura=27,corte=2.4,lente=None):
    """câmera zenital (planta humanizada). larg = metros visíveis na horizontal"""
    camera((cx,cy,altura),(cx,cy+.01,0),lente or 36*(altura-corte)/larg,(0,0),pitch=True); SC.camera.rotation_euler=(0,0,0); SC.camera.data.clip_start=altura-corte-.6
QUAL={'t':(420,280,10,.15),'p':(600,400,20,.08),'m':(900,600,40,.04),'f':(1320,880,38,.045)}
def foto(saida,q='p',exp=.4,quadrada=False,**k):
    """t = rascunho de enquadramento, p = prévia, m = conferência de detalhes, f = final"""
    w,h,s,t=QUAL[q]; h=1500 if quadrada and q=='f' else h; render(saida,h if quadrada else w,h,s,exp=exp,thr=t,bounces=6,**k)
