"""Plantas baixas em SVG a partir de polígonos shapely. Unidade: metro, x para a direita, y para cima.
quadro(x0,y1,w,h) define a janela do desenho (canto superior esquerdo e tamanho, em metros).
O texto usa var(--plan,Inter), então a fonte acompanha a página onde o SVG for colado."""
import math
from shapely.geometry import Polygon, MultiPolygon, box, LineString, MultiLineString, Point
from shapely.ops import unary_union
from shapely import affinity
import marca
def P(*p): return Polygon(p)
def B(x0,y0,x1,y1): return box(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))
S=100; _Q=[0,10,10,10]
def quadro(x0,y1,w,h): _Q[:]=[x0,y1,w,h]
def X(x): return round((x-_Q[0])*S,1)
def Y(y): return round((_Q[1]-y)*S,1)
INK='#2a2623'; RED='#b8482f'; GRY='#8d867d'; AMA='#f2c230'
WOOD='#dcbd92'; FAB='#ece5da'; VERDE='#8ea183'; PEDRA='#f7f5f1'; AZ='#dfe9ea'
def paredes(externo,ambientes,vaos=(),muretas=()):
    """paredes cheias = contorno externo menos cômodos, vãos e muretas"""
    return externo.difference(unary_union(list(ambientes))).difference(unary_union(list(vaos) or [Polygon()])).difference(unary_union(list(muretas) or [Polygon()]))
def ring(r): return 'M'+' L'.join(f'{X(x)},{Y(y)}' for x,y in r.coords[:-1])+'Z'
def path(g):
    if g.is_empty: return ''
    gs=g.geoms if hasattr(g,'geoms') else [g]
    return ' '.join(ring(p.exterior)+' '.join(ring(i) for i in p.interiors) for p in gs if p.geom_type=='Polygon')
class D:
    def __init__(s): s.o=[]
    def a(s,t): s.o.append(t)
    def poly(s,g,fill,extra=''): s.a(f'<path d="{path(g)}" fill="{fill}" fill-rule="evenodd" {extra}/>')
    def line(s,p,q,w=1.6,c=INK,extra=''): s.a(f'<line x1="{X(p[0])}" y1="{Y(p[1])}" x2="{X(q[0])}" y2="{Y(q[1])}" stroke="{c}" stroke-width="{w}" {extra}/>')
    def pl(s,pts,w=1.6,c=INK,fill='none',close=False,extra=''):
        s.a(f'<path d="M'+' L'.join(f'{X(x)},{Y(y)}' for x,y in pts)+('Z' if close else '')+f'" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" {extra}/>')
    def rect(s,x0,y0,x1,y1,fill='#fff',c=INK,w=1.6,r=0,rot=0,extra=''):
        """rot graus anti-horario em torno do centro"""
        xa,xb=min(x0,x1),max(x0,x1); ya,yb=min(y0,y1),max(y0,y1); cx,cy=X((xa+xb)/2),Y((ya+yb)/2)
        t=f'transform="rotate({-rot} {cx} {cy})"' if rot else ''
        s.a(f'<rect x="{X(xa)}" y="{Y(yb)}" width="{(xb-xa)*S:.1f}" height="{(yb-ya)*S:.1f}" rx="{r*S:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}" {t} {extra}/>')
    def circ(s,x,y,r,fill='#fff',c=INK,w=1.6,extra=''): s.a(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{r*S:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}" {extra}/>')
    def ell(s,x,y,rx,ry,fill='#fff',c=INK,w=1.6,rot=0): s.a(f'<ellipse cx="{X(x)}" cy="{Y(y)}" rx="{rx*S:.1f}" ry="{ry*S:.1f}" fill="{fill}" stroke="{c}" stroke-width="{w}" transform="rotate({-rot} {X(x)} {Y(y)})"/>')
    def txt(s,x,y,t,sz=36,w=600,c=INK,anchor='middle',halo=None,extra=''):
        h=f'stroke="{halo}" stroke-width="9" paint-order="stroke" stroke-linejoin="round"' if halo else ''
        s.a(f'<text x="{X(x)}" y="{Y(y)}" font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="{anchor}" {h} {extra}>{t}</text>')
    def label(s,x,y,name,sub=None,sub2=None,c=INK,halo=None,sz=36):
        s.txt(x,y,name,sz,700,c,halo=halo)
        if sub: s.txt(x,y-.34,sub,29,500,c,halo=halo)
        if sub2: s.txt(x,y-.64,sub2,26,400,c,halo=halo)
    def door(s,hx,hy,u,v,L,ang=90,c=INK,leaf='#fff',arc=True,th=.04):
        """dobradica em (hx,hy); u = direcao fechada; v = lado para onde abre"""
        a=math.radians(ang); dx=u[0]*math.cos(a)+v[0]*math.sin(a); dy=u[1]*math.cos(a)+v[1]*math.sin(a)
        nx,ny=-dy*th,dx*th
        s.pl([(hx,hy),(hx+dx*L,hy+dy*L),(hx+dx*L+nx,hy+dy*L+ny),(hx+nx,hy+ny)],1.6,c,leaf,True)
        if arc:
            pts=[]
            for i in range(25):
                b=a*i/24; pts.append((hx+L*(u[0]*math.cos(b)+v[0]*math.sin(b)),hy+L*(u[1]*math.cos(b)+v[1]*math.sin(b))))
            s.pl(pts,1.3,GRY,extra='stroke-dasharray="7 5"')
    def win(s,b,horiz=True):
        x0,y0,x1,y1=b.bounds
        s.rect(x0,y0,x1,y1,'#fff',INK,1.6)
        if horiz:
            for k in (.38,.62): s.line((x0,y0+(y1-y0)*k),(x1,y0+(y1-y0)*k),1.6)
        else:
            for k in (.38,.62): s.line((x0+(x1-x0)*k,y0),(x0+(x1-x0)*k,y1),1.6)
    def dim(s,p,q,t,off=0,c=GRY,sz=26,vert=False):
        s.line(p,q,1.4,c)
        for a in (p,q):
            s.line((a[0]-.06,a[1]-.06),(a[0]+.06,a[1]+.06),2.2,c)
        mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2
        if vert: s.a(f'<text x="{X(mx)-9}" y="{Y(my)}" font-size="{sz}" font-weight="500" fill="{INK}" text-anchor="middle" transform="rotate(-90 {X(mx)-9} {Y(my)})">{t}</text>')
        else: s.a(f'<text x="{X(mx)}" y="{Y(my)-9}" font-size="{sz}" font-weight="500" fill="{INK}" text-anchor="middle">{t}</text>')
    def tiles(s,g,step,c,ang=0,ox=0,oy=0,step2=None,w=1):
        x0,y0,x1,y1=g.bounds; step2=step2 or step
        import numpy as np
        L=[]
        for x in np.arange(x0-1+ox,x1+1,step): L.append(LineString([(x,y0-1),(x,y1+1)]))
        for y in np.arange(y0-1+oy,y1+1,step2): L.append(LineString([(x0-1,y),(x1+1,y)]))
        m=MultiLineString([l for l in L]); 
        if ang: m=affinity.rotate(m,ang,origin=((x0+x1)/2,(y0+y1)/2))
        k=m.intersection(g); d=''
        for l in getattr(k,'geoms',[k]):
            if l.geom_type=='LineString': d+=f'M{X(l.coords[0][0])},{Y(l.coords[0][1])}L{X(l.coords[1][0])},{Y(l.coords[1][1])}'
        s.a(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none"/>')
    def escala(s,x,y):
        for i in range(3): s.rect(x+i,y,x+i+1,y+.08,INK if i%2==0 else '#fff',INK,1.4)
        for i in range(4): s.txt(x+i,y-.27,f'{i}' if i<3 else '3 m',24,500)
    def svg(s,title,extra='',bg=None):
        w,h=_Q[2]*S,_Q[3]*S; t=h+marca.FAIXA; b=f'<rect width="{w:.0f}" height="{t:.0f}" fill="{bg}"/>' if bg else ''
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {t:.0f}" role="img" aria-label="{title}" font-family="var(--plan,Inter),Inter,Arial,sans-serif" {extra}>{b}{"".join(s.o)}{marca.assinatura(w,h)}</svg>'
def cadeira(d,x,y,rot=0,c=WOOD): d.rect(x-.21,y-.20,x+.21,y+.22,c,INK,1.3,.05,rot)
def planta_verde(d,x,y,r):
    for k in range(7):
        a=k*2*math.pi/7; d.ell(x+r*.55*math.cos(a),y+r*.55*math.sin(a),r*.52,r*.22,VERDE,'#5d7054',1,math.degrees(a))
    d.circ(x,y,r*.22,'#6f8465','#5d7054',1)
def rot_rect(cx,cy,w,h,ang): return affinity.rotate(box(cx-w/2,cy-h/2,cx+w/2,cy+h/2),ang,origin=(cx,cy))
def poly_s(d,g,fill,w=1.5,c=INK,extra=''): d.poly(g,fill,f'stroke="{c}" stroke-width="{w}" {extra}')
def vaso_lavatorio(d,x,y,rot=0):
    """vaso sanitário com fundo em (x,y), saindo para +y; rot em graus"""
    g=lambda p: affinity.rotate(p,rot,origin=(x,y)); poly_s(d,g(box(x-.19,y,x+.19,y+.18)),'#fff'); poly_s(d,g(affinity.scale(Point(x,y+.40).buffer(1),.17,.23)),'#fff')
def cama(d,x,y,w=1.93,l=2.03,rot=0):
    """cama com cabeceira em (x,y) no meio da largura, saindo para +y"""
    g=lambda p: affinity.rotate(p,rot,origin=(x,y)); poly_s(d,g(box(x-w/2,y,x+w/2,y+l)),'#fff'); poly_s(d,g(box(x-w/2,y+.48,x+w/2,y+l)),FAB)
    for s in (-1,1): poly_s(d,g(box(x+s*w/4-.38*w/1.93,y+.06,x+s*w/4+.38*w/1.93,y+.42)),'#fff')
__all__=[k for k in list(globals()) if not k.startswith('__')]
