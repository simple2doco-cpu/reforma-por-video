"""Biblioteca de cena para o Blender (bpy + Cycles): materiais, formas, plantas, luz, câmera e render.
Unidade: metro. x para a direita, y para cima na planta, z para cima. Use `with at(x,y,z,rz):` para posicionar.
Cores sempre em hexadecimal sRGB. Tudo funciona só com CPU."""
import bpy, bmesh, math, random, os, sys
import numpy as np
from mathutils import Vector, Matrix, Euler, noise
from mathutils.geometry import tessellate_polygon
import warnings; warnings.filterwarnings('ignore')
rad=math.radians
T=os.environ.get('CENA_TEX',os.path.join(os.getcwd(),'tex'))+'/'   # quadros e telas gerados por quadros_arte.py
CFG=dict(luminarias=True)   # False: vista de cima (sem spots nem pendentes)
R=random.Random(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
SC=bpy.context.scene
TM=[Matrix.Identity(4)]
class at:
    def __init__(s,x=0,y=0,z=0,rz=0,rx=0,ry=0,sc=1): s.m=Matrix.Translation((x,y,z))@Euler((rad(rx),rad(ry),rad(rz))).to_matrix().to_4x4()@Matrix.Scale(sc,4)
    def __enter__(s): TM.append(TM[-1]@s.m); return s
    def __exit__(s,*a): TM.pop()
def link(ob): SC.collection.objects.link(ob); return ob
def mobj(v,f,mat,smooth=False,name='m',mats=None,idx=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v],[],f)
    for m in (mats or [mat]): me.materials.append(m)
    if idx is not None: me.polygons.foreach_set('material_index',idx)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.update(); ob=bpy.data.objects.new(name,me); ob.matrix_world=TM[-1].copy(); return link(ob)
# ------------------------------------------------------------------ nós
class NT:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear()
        s.out=s.t.nodes.new('ShaderNodeOutputMaterial')
    def n(s,ty,**k):
        x=s.t.nodes.new(ty)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def put(s,sock,v):
        if isinstance(v,bpy.types.NodeSocket): s.l(v,sock)
        elif v is not None:
            try: sock.default_value=v
            except Exception:
                sock.default_value=(*v,1) if hasattr(v,'__len__') else (v,v,v)
    def math(s,op,a,b=0,c=None,clamp=False):
        x=s.n('ShaderNodeMath',operation=op,use_clamp=clamp); s.put(x.inputs[0],a); s.put(x.inputs[1],b)
        if c is not None: s.put(x.inputs[2],c)
        return x.outputs[0]
    def mix(s,f,a,b,blend='MIX'):
        x=s.n('ShaderNodeMix',data_type='RGBA',blend_type=blend); s.put(x.inputs[0],f); s.put(x.inputs[6],col(a)); s.put(x.inputs[7],col(b)); return x.outputs[2]
    def fmix(s,f,a,b):
        x=s.n('ShaderNodeMix',data_type='FLOAT'); s.put(x.inputs[0],f); s.put(x.inputs[2],a); s.put(x.inputs[3],b); return x.outputs[0]
    def ramp(s,f,stops,interp='LINEAR'):
        x=s.n('ShaderNodeValToRGB'); s.l(f,x.inputs[0]); r=x.color_ramp; r.interpolation=interp
        while len(r.elements)<len(stops): r.elements.new(.5)
        for e,(p,c) in zip(r.elements,stops): e.position=p; e.color=col(c) if hasattr(c,'__len__') else (c,c,c,1)
        return x.outputs[0]
    def pos(s): return s.n('ShaderNodeNewGeometry').outputs['Position']
    def obj(s): return s.n('ShaderNodeTexCoord').outputs['Object']
    def uv(s): return s.n('ShaderNodeTexCoord').outputs['UV']
    def isl(s): return s.n('ShaderNodeNewGeometry').outputs['Random Per Island']
    def map(s,v,scale=(1,1,1),rot=(0,0,0),loc=(0,0,0)):
        x=s.n('ShaderNodeMapping'); s.l(v,x.inputs['Vector']); s.put(x.inputs['Scale'],scale); s.put(x.inputs['Rotation'],rot); s.put(x.inputs['Location'],loc); return x.outputs[0]
    def sep(s,v): x=s.n('ShaderNodeSeparateXYZ'); s.l(v,x.inputs[0]); return x.outputs
    def comb(s,a,b,c): x=s.n('ShaderNodeCombineXYZ'); s.put(x.inputs[0],a); s.put(x.inputs[1],b); s.put(x.inputs[2],c); return x.outputs[0]
    def noise(s,v,scale=5,detail=4,rough=.5,dist=0):
        x=s.n('ShaderNodeTexNoise'); s.l(v,x.inputs['Vector']); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough; x.inputs['Distortion'].default_value=dist; return x.outputs[0]
    def white(s,v): x=s.n('ShaderNodeTexWhiteNoise',noise_dimensions='3D'); s.l(v,x.inputs['Vector']); return x.outputs
    def voro(s,v,scale,feature='F1'): x=s.n('ShaderNodeTexVoronoi',feature=feature); s.l(v,x.inputs['Vector']); x.inputs['Scale'].default_value=scale; return x.outputs
    def wave(s,v,scale,dist=0,dirn='X',prof='SIN'): x=s.n('ShaderNodeTexWave',bands_direction=dirn,wave_profile=prof); s.l(v,x.inputs['Vector']); x.inputs['Scale'].default_value=scale; x.inputs['Distortion'].default_value=dist; return x.outputs[1]
    def bump(s,h,strength=.2,dist=.01,normal=None):
        x=s.n('ShaderNodeBump'); s.l(h,x.inputs['Height']); x.inputs['Strength'].default_value=strength; x.inputs['Distance'].default_value=dist
        if normal is not None: s.l(normal,x.inputs['Normal'])
        return x.outputs[0]
    def img(s,path,v=None,non=False,proj='FLAT',interp='Cubic'):
        if not os.path.exists(path): raise SystemExit(f'Falta a imagem {path}. Rode quadros_arte.py nesta pasta para criar os quadros, ou troque o nome no código da cena.')
        x=s.n('ShaderNodeTexImage',interpolation=interp,projection=proj); x.image=bpy.data.images.load(path,check_existing=True)
        if non: x.image.colorspace_settings.name='Non-Color'
        if v is not None: s.l(v,x.inputs[0])
        if proj=='BOX': x.projection_blend=.2
        return x
    def bsdf(s,base,rough=.5,metal=0,normal=None,**k):
        x=s.n('ShaderNodeBsdfPrincipled'); s.put(x.inputs['Base Color'],col(base)); s.put(x.inputs['Roughness'],rough); s.put(x.inputs['Metallic'],metal)
        if normal is not None: s.l(normal,x.inputs['Normal'])
        for a,b in k.items(): s.put(x.inputs[a.replace('_',' ')],col(b) if ('Color' in a or 'Tint' in a) else b)
        return x.outputs[0]
    def done(s,sh): s.l(sh,s.out.inputs[0]); return s.m
def srgb(h):
    h=h.lstrip('#'); h=h if len(h)==6 else ''.join(k*2 for k in h); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
def col(c):
    if isinstance(c,bpy.types.NodeSocket) or c is None: return c
    if isinstance(c,str): c=srgb(c)
    return (*c[:3],1) if hasattr(c,'__len__') else (c,c,c,1)
_M={}
def memo(f):
    def g(*a,**k):
        key=(f.__name__,a,tuple(sorted(k.items())))
        if key not in _M: _M[key]=f(*a,**k)
        return _M[key]
    return g
@memo
def paint(c='#ebe6dd',rough=.75,b=.03):
    t=NT('paint'); p=t.pos(); return t.done(t.bsdf(c,rough,normal=t.bump(t.noise(p,260,2),b,.002)))
@memo
def lime(c1='#cfc5b6',c2='#b9ad9c'):
    t=NT('lime'); p=t.pos(); a=t.noise(p,1.6,8,.62,.6); b=t.noise(t.map(p,(3,3,1)),5,6,.6)
    f=t.math('ADD',t.math('MULTIPLY',a,.65),t.math('MULTIPLY',b,.35)); c=t.ramp(f,[(.36,c2),(.64,c1)])
    return t.done(t.bsdf(c,.82,normal=t.bump(b,.12,.004)))
@memo
def flat(c,rough=.5,metal=0,coat=0,spec=.5): t=NT('flat'); return t.done(t.bsdf(c,rough,metal,Coat_Weight=coat,Specular_IOR_Level=spec))
@memo
def glow(c='#ffd9a8',s=6): 
    t=NT('glow'); e=t.n('ShaderNodeEmission'); e.inputs[0].default_value=col(c); e.inputs[1].default_value=s; return t.done(e.outputs[0])
def _grain(t,v,axis):
    sc={'x':(.7,14,14),'y':(14,.7,14),'z':(14,14,.7)}[axis]; fi={'x':(3,170,170),'y':(170,3,170),'z':(170,170,3)}[axis]
    a=t.noise(t.map(v,sc),1.0,7,.55,1.6); b=t.noise(t.map(v,fi),1.0,3,.6); big=t.noise(t.map(v,tuple(x*.22 for x in sc)),1.0,3,.5,.8)
    return a,b,big
@memo
def wood(kind='oak',axis='z',rough=.42):
    pal={'oak':('#a87e52','#c79f70','#dcbb8e'),'light':('#c3a27a','#d9bd97','#e8d3b3'),'walnut':('#4a2f1f','#6b4730','#8a6144'),'freijo':('#94704c','#b48f67','#cfae86'),'dark':('#2a1d15','#3a2a1f','#4b372a')}[kind]
    t=NT('wood_'+kind); v=t.obj(); a,b,big=_grain(t,v,axis)
    f=t.math('ADD',t.math('ADD',t.math('MULTIPLY',a,.55),t.math('MULTIPLY',b,.17)),t.math('MULTIPLY',big,.28))
    c=t.ramp(f,[(.33,pal[0]),(.5,pal[1]),(.68,pal[2])])
    return t.done(t.bsdf(c,t.fmix(b,rough-.06,rough+.1),normal=t.bump(b,.10,.0012),Specular_IOR_Level=.4))
@memo
def floor_wood(L=1.2,W=.20,dirn='x',tone=0):
    t=NT('piso'); s=t.sep(t.pos()); u,v=(s[0],s[1]) if dirn=='x' else (s[1],s[0])
    row=t.math('FLOOR',t.math('DIVIDE',v,W)); off=t.math('MULTIPLY',t.math('FRACT',t.math('MULTIPLY',row,.381)),L)
    uu=t.math('ADD',u,off); cl=t.math('FLOOR',t.math('DIVIDE',uu,L)); idv=t.comb(row,cl,3.3); wn=t.white(idv)
    fu=t.math('FRACT',t.math('DIVIDE',uu,L)); fv=t.math('FRACT',t.math('DIVIDE',v,W))
    du=t.math('MULTIPLY',t.math('MINIMUM',fu,t.math('SUBTRACT',1,fu)),L); dv=t.math('MULTIPLY',t.math('MINIMUM',fv,t.math('SUBTRACT',1,fv)),W)
    d=t.math('MINIMUM',du,dv); j=t.math('SMOOTHSTEP',d,.0008,.0024) if False else t.math('DIVIDE',d,.0022,clamp=True)
    sh=t.math('MULTIPLY',wn[0],37.0); g=t.comb(t.math('ADD',uu,sh),t.math('ADD',v,t.math('MULTIPLY',sh,1.7)),sh)
    a=t.noise(t.map(g,(.9,11,1)),1.0,8,.58,1.8); b=t.noise(t.map(g,(4,150,1)),1.0,3,.6); k=t.noise(t.map(g,(1.5,3.2,1)),1.0,3,.5,2.5)
    f=t.math('ADD',t.math('ADD',t.math('MULTIPLY',a,.52),t.math('MULTIPLY',b,.18)),t.math('MULTIPLY',k,.30))
    c=t.ramp(f,[(.32,'#a07a52'),(.5,'#c2a077'),(.70,'#dcc19b')])
    hsv=t.n('ShaderNodeHueSaturation'); t.l(c,hsv.inputs['Color']); t.put(hsv.inputs['Value'],t.fmix(wn[0],.86,1.12)); hsv.inputs['Saturation'].default_value=.86
    c=t.mix(j,'#7d654b',hsv.outputs[0]); h=t.math('ADD',t.math('MULTIPLY',j,1.0),t.math('MULTIPLY',b,.05))
    return t.done(t.bsdf(c,t.fmix(b,.30,.44),normal=t.bump(h,.35,.0016),Specular_IOR_Level=.45))
@memo
def tiles(sx=.6,sy=.6,c1='#cfc8bc',c2='#bdb5a7',grout='#a49b8d',gw=.003,rough=.45,stag=0,var=.05,ang=0,plane='xy',scale=2.2):
    t=NT('tile'); p=t.pos()
    if ang: p=t.map(p,rot=(0,0,rad(ang)))
    s=t.sep(p); u,v={'xy':(s[0],s[1]),'xz':(s[0],s[2]),'yz':(s[1],s[2])}[plane]
    row=t.math('FLOOR',t.math('DIVIDE',v,sy)); uu=t.math('ADD',u,t.math('MULTIPLY',t.math('MODULO',row,2),stag*sx)) if stag else u
    cl=t.math('FLOOR',t.math('DIVIDE',uu,sx)); wn=t.white(t.comb(row,cl,1.7))
    fu=t.math('FRACT',t.math('DIVIDE',uu,sx)); fv=t.math('FRACT',t.math('DIVIDE',v,sy))
    d=t.math('MINIMUM',t.math('MULTIPLY',t.math('MINIMUM',fu,t.math('SUBTRACT',1,fu)),sx),t.math('MULTIPLY',t.math('MINIMUM',fv,t.math('SUBTRACT',1,fv)),sy)); j=t.math('DIVIDE',d,gw,clamp=True)
    q=t.comb(t.math('ADD',u,t.math('MULTIPLY',wn[0],50)),t.math('ADD',v,t.math('MULTIPLY',wn[0],31)),0)
    f=t.math('ADD',t.math('MULTIPLY',t.noise(q,scale,8,.62,.7),.7),t.math('MULTIPLY',t.noise(q,scale*14,4,.6),.3))
    c=t.ramp(f,[(.34,c2),(.66,c1)]); hsv=t.n('ShaderNodeHueSaturation'); t.l(c,hsv.inputs['Color']); t.put(hsv.inputs['Value'],t.fmix(wn[0],1-var,1+var))
    c=t.mix(j,grout,hsv.outputs[0]); return t.done(t.bsdf(c,rough,normal=t.bump(t.math('ADD',j,t.math('MULTIPLY',f,.08)),.4,.002)))
@memo
def zellige(c1='#7f8f76',c2='#a3b098',sx=.10,sy=.10,plane='xz',grout='#d8d2c6',rough=.12,ang=0,stag=0,var=.16):
    t=NT('zel'); p=t.pos(); 
    if ang: p=t.map(p,rot=(0,0,rad(ang)))
    s=t.sep(p); u,v={'xy':(s[0],s[1]),'xz':(s[0],s[2]),'yz':(s[1],s[2])}[plane]
    row=t.math('FLOOR',t.math('DIVIDE',v,sy)); uu=t.math('ADD',u,t.math('MULTIPLY',t.math('MODULO',row,2),stag*sx)) if stag else u
    cl=t.math('FLOOR',t.math('DIVIDE',uu,sx)); wn=t.white(t.comb(row,cl,.7))
    fu=t.math('FRACT',t.math('DIVIDE',uu,sx)); fv=t.math('FRACT',t.math('DIVIDE',v,sy))
    d=t.math('MINIMUM',t.math('MULTIPLY',t.math('MINIMUM',fu,t.math('SUBTRACT',1,fu)),sx),t.math('MULTIPLY',t.math('MINIMUM',fv,t.math('SUBTRACT',1,fv)),sy)); j=t.math('DIVIDE',d,.0022,clamp=True)
    c=t.mix(wn[0],c1,c2); hsv=t.n('ShaderNodeHueSaturation'); t.l(c,hsv.inputs['Color']); t.put(hsv.inputs['Value'],t.fmix(t.white(t.comb(cl,row,9.1))[0],1-var,1+var))
    c=t.mix(j,grout,hsv.outputs[0]); q=t.comb(t.math('ADD',u,t.math('MULTIPLY',wn[0],9)),t.math('ADD',v,t.math('MULTIPLY',wn[0],7)),wn[0])
    h=t.math('ADD',t.math('MULTIPLY',j,.6),t.math('MULTIPLY',t.noise(q,14,2,.5),.9))
    return t.done(t.bsdf(c,t.fmix(j,.8,rough),normal=t.bump(h,.35,.004)))
@memo
def brick(ang=0,plane='xz',c=('#8a4a33','#a9634a','#c08a6e'),grout='#b9ab9b',sx=.235,sy=.065):
    t=NT('brick'); p=t.pos()
    if ang: p=t.map(p,rot=(0,0,rad(ang)))
    s=t.sep(p); u,v={'xz':(s[0],s[2]),'yz':(s[1],s[2])}[plane]
    w=t.math('MULTIPLY',t.math('SUBTRACT',t.noise(p,9,2),.5),.006); v=t.math('ADD',v,w)
    row=t.math('FLOOR',t.math('DIVIDE',v,sy)); uu=t.math('ADD',u,t.math('MULTIPLY',t.math('MODULO',row,2),.5*sx)); cl=t.math('FLOOR',t.math('DIVIDE',uu,sx)); wn=t.white(t.comb(row,cl,2.7))
    fu=t.math('FRACT',t.math('DIVIDE',uu,sx)); fv=t.math('FRACT',t.math('DIVIDE',v,sy))
    d=t.math('MINIMUM',t.math('MULTIPLY',t.math('MINIMUM',fu,t.math('SUBTRACT',1,fu)),sx),t.math('MULTIPLY',t.math('MINIMUM',fv,t.math('SUBTRACT',1,fv)),sy)); nn=t.noise(p,45,5,.7)
    j=t.math('DIVIDE',t.math('SUBTRACT',d,.0045),t.math('ADD',.002,t.math('MULTIPLY',nn,.005)),clamp=True)
    c1=t.ramp(wn[0],[(0,c[0]),(.55,c[1]),(1,c[2])]); c2=t.mix(t.math('MULTIPLY',nn,.55),c1,'#d9c3b0'); cc=t.mix(j,grout,c2)
    h=t.math('ADD',t.math('MULTIPLY',j,1),t.math('MULTIPLY',nn,.35)); return t.done(t.bsdf(cc,.85,normal=t.bump(h,.7,.006)))
@memo
def quartz(c='#f1eee8',vein='#c9bfb0',rough=.18,s=1.0):
    t=NT('quartz'); v=t.obj(); w=t.noise(t.map(v,(1.2*s,1.2*s,1.2*s)),1.3,8,.6,1.8); r=t.math('ABSOLUTE',t.math('SUBTRACT',w,.5)); k=t.math('SUBTRACT',1,t.math('DIVIDE',r,.022,clamp=True))
    k=t.math('MULTIPLY',k,t.math('MULTIPLY',t.noise(v,2.0,3),.75)); cl=t.mix(t.noise(v,3,5),c,'#e6e0d6'); return t.done(t.bsdf(t.mix(k,cl,vein),rough,Coat_Weight=.15))
@memo
def travertine():
    t=NT('trav'); v=t.obj(); a=t.noise(t.map(v,(1.2,1.2,9)),2.2,8,.62,1.1); b=t.noise(t.map(v,(6,6,60)),2,4,.6); c=t.ramp(a,[(.3,'#c2a98a'),(.5,'#d8c4a8'),(.7,'#e9dcc7')])
    h=t.ramp(b,[(.28,0),(.36,1)]); return t.done(t.bsdf(t.mix(h,'#a98f6f',c),.38,normal=t.bump(h,.3,.002)))
@memo
def concrete(c1='#a7a29a',c2='#8d8880',rough=.55):
    t=NT('conc'); v=t.pos(); a=t.noise(v,2.6,9,.65,.5); b=t.noise(v,40,4,.6); return t.done(t.bsdf(t.ramp(a,[(.33,c2),(.67,c1)]),t.fmix(b,rough-.08,rough+.1),normal=t.bump(b,.08,.002)))
@memo
def fabric(c='#d8cfc0',c2=None,weave=520,b=.35,sheen=.25,rough=.92,mott=.10):
    t=NT('fab'); v=t.obj(); s=t.sep(v); f1=t.wave(v,weave/6.28,.6,'X'); f2=t.wave(v,weave/6.28,.6,'Y'); f3=t.wave(v,weave/6.28,.6,'Z')
    w=t.math('MULTIPLY',t.math('ADD',t.math('ADD',f1,f2),f3),.33); n=t.noise(v,9,5,.6); n2=t.noise(v,260,2,.6)
    base=t.mix(n2,c,c2 or c); hsv=t.n('ShaderNodeHueSaturation'); t.l(base,hsv.inputs['Color']); t.put(hsv.inputs['Value'],t.fmix(n,1-mott,1+mott*.6))
    h=t.math('ADD',t.math('MULTIPLY',w,.5),t.math('MULTIPLY',n2,.8)); return t.done(t.bsdf(hsv.outputs[0],rough,normal=t.bump(h,b,.0018),Sheen_Weight=sheen,Sheen_Roughness=.5,Specular_IOR_Level=.2))
@memo
def boucle(c='#e6ddcf',c2='#cfc3b1',s=170):
    t=NT('boucle'); v=t.obj(); d=t.voro(v,s)[0]; n=t.noise(v,s*1.6,3,.6); h=t.math('ADD',t.math('SUBTRACT',1,d),t.math('MULTIPLY',n,.6)); return t.done(t.bsdf(t.mix(d,c,c2),.95,normal=t.bump(h,.8,.004),Sheen_Weight=.3,Specular_IOR_Level=.15))
@memo
def rug(c='#e3d9c8',c2='#cbbda6',pat=0,pc='#a89a83'):
    t=NT('rug'); v=t.pos(); n=t.noise(v,420,2,.7); m=t.noise(v,6,4,.6); r=t.wave(v,46,1.2,'Y'); c0=t.mix(t.math('ADD',t.math('MULTIPLY',n,.6),t.math('MULTIPLY',m,.4)),c2,c)
    if pat:
        s=t.sep(t.map(v,rot=(0,0,rad(45)))); g=t.math('MINIMUM',t.math('ABSOLUTE',t.math('SUBTRACT',t.math('FRACT',t.math('DIVIDE',s[0],pat)),.5)),t.math('ABSOLUTE',t.math('SUBTRACT',t.math('FRACT',t.math('DIVIDE',s[1],pat)),.5)))
        k=t.math('SUBTRACT',1,t.math('DIVIDE',t.math('ADD',g,t.math('MULTIPLY',t.math('SUBTRACT',n,.5),.02)),.022,clamp=True)); c0=t.mix(t.math('MULTIPLY',k,.8),c0,pc)
    return t.done(t.bsdf(c0,1,normal=t.bump(t.math('ADD',n,t.math('MULTIPLY',r,.5)),.9,.006),Sheen_Weight=.2,Specular_IOR_Level=.1))
@memo
def metal(c='#1b1a19',rough=.38,m=.85): t=NT('metal'); return t.done(t.bsdf(c,rough,m))
@memo
def inox(rough=.26,axis='z',c='#c8c7c4'):
    t=NT('inox'); v=t.obj(); sc={'z':(300,300,2),'x':(2,300,300),'y':(300,2,300)}[axis]; n=t.noise(t.map(v,sc),1,3,.6); return t.done(t.bsdf(c,t.fmix(n,rough-.05,rough+.10),1,normal=t.bump(n,.03,.0006)))
@memo
def glass(tint='#ffffff',rough=0.0,alpha=.0):
    t=NT('glass'); g=t.n('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value=col(tint); g.inputs['Roughness'].default_value=rough; g.inputs['IOR'].default_value=1.47
    tr=t.n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=col(tint); lp=t.n('ShaderNodeLightPath'); mx=t.n('ShaderNodeMixShader')
    f=t.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']); t.l(f,mx.inputs[0]); t.l(g.outputs[0],mx.inputs[1]); t.l(tr.outputs[0],mx.inputs[2]); return t.done(mx.outputs[0])
@memo
def pane(tint='#f4f8f7',refl=1.0):
    """vidro fino: quase todo transparente. refl de 0 a 1 regula o reflexo (use 0.15 em box, para não duplicar as louças)"""
    t=NT('pane'); tr=t.n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=col(tint); gl=t.n('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.0
    fr=t.n('ShaderNodeFresnel'); fr.inputs[0].default_value=1.45; lp=t.n('ShaderNodeLightPath'); f=t.math('MULTIPLY',t.math('MULTIPLY',fr.outputs[0],refl),lp.outputs['Is Camera Ray']); mx=t.n('ShaderNodeMixShader'); t.l(f,mx.inputs[0]); t.l(tr.outputs[0],mx.inputs[1]); t.l(gl.outputs[0],mx.inputs[2]); return t.done(mx.outputs[0])
@memo
def fluted():
    t=NT('fluted'); v=t.pos(); s=t.sep(v); w=t.math('SINE',t.math('MULTIPLY',t.math('ADD',s[0],s[1]),420)); g=t.n('ShaderNodeBsdfRefraction'); g.inputs['Roughness'].default_value=.12; g.inputs['IOR'].default_value=1.3; t.l(t.bump(w,.6,.003),g.inputs['Normal'])
    d=t.n('ShaderNodeBsdfTranslucent'); d.inputs[0].default_value=(.9,.93,.92,1); mx=t.n('ShaderNodeMixShader'); mx.inputs[0].default_value=.35; t.l(g.outputs[0],mx.inputs[1]); t.l(d.outputs[0],mx.inputs[2])
    tr=t.n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.85,.88,.87,1); lp=t.n('ShaderNodeLightPath'); m2=t.n('ShaderNodeMixShader'); t.l(t.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),m2.inputs[0]); t.l(mx.outputs[0],m2.inputs[1]); t.l(tr.outputs[0],m2.inputs[2]); return t.done(m2.outputs[0])
@memo
def mirror(): return flat('#e9eceb',.02,1)
@memo
def sheer(c='#f7f2ea',op=.55):
    t=NT('sheer'); v=t.uv(); d=t.n('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=col(c); tl=t.n('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=col(c); tr=t.n('ShaderNodeBsdfTransparent')
    a=t.n('ShaderNodeMixShader'); a.inputs[0].default_value=.6; t.l(d.outputs[0],a.inputs[1]); t.l(tl.outputs[0],a.inputs[2]); p=t.obj(); w=t.noise(t.map(p,(500,500,60)),1,2); fr=t.n('ShaderNodeLayerWeight'); fr.inputs[0].default_value=.35
    o=t.math('ADD',t.math('MULTIPLY',w,.25),t.math('ADD',op-.12,t.math('MULTIPLY',fr.outputs[1],.45)),clamp=True); b=t.n('ShaderNodeMixShader'); t.l(o,b.inputs[0]); t.l(tr.outputs[0],b.inputs[1]); t.l(a.outputs[0],b.inputs[2]); return t.done(b.outputs[0])
@memo
def leafm(c1='#3f5a2c',c2='#6f8a45',rough=.38,trans=.35):
    t=NT('leaf'); i=t.isl(); v=t.uv(); s=t.sep(v); c=t.ramp(i,[(0,c1),(1,c2)]); mid=t.math('SUBTRACT',1,t.math('DIVIDE',t.math('ABSOLUTE',t.math('SUBTRACT',s[0],.5)),.028,clamp=True))
    c=t.mix(t.math('MULTIPLY',mid,.5),c,'#b7c48b'); n=t.noise(t.map(v,(6,14,1)),2,3); p=t.bsdf(c,rough,normal=t.bump(t.math('ADD',n,mid),.25,.004)); tl=t.n('ShaderNodeBsdfTranslucent'); t.l(t.mix(.5,c,'#a7bf52'),tl.inputs[0]); mx=t.n('ShaderNodeMixShader'); mx.inputs[0].default_value=trans; t.l(p,mx.inputs[1]); t.l(tl.outputs[0],mx.inputs[2]); return t.done(mx.outputs[0])
@memo
def picture(path,rough=.55,emit=0):
    t=NT('pic'); i=t.img(path,t.uv()); 
    if emit: e=t.n('ShaderNodeEmission'); t.l(i.outputs[0],e.inputs[0]); e.inputs[1].default_value=emit; return t.done(e.outputs[0])
    return t.done(t.bsdf(i.outputs[0],rough))
@memo
def cane():
    t=NT('cane'); v=t.obj(); s=t.sep(v); k=.0125
    # trama octogonal: faixas verticais, horizontais e diagonais
    y=t.math('DIVIDE',t.math('ADD',s[0],0),k); z=t.math('DIVIDE',s[2],k)
    def strip(a,w): return t.math('LESS_THAN',t.math('ABSOLUTE',t.math('SUBTRACT',t.math('FRACT',a),.5)),w)
    h=t.math('MAXIMUM',strip(y,.17),strip(z,.17)); g=t.math('MAXIMUM',strip(t.math('ADD',y,z),.09),strip(t.math('SUBTRACT',y,z),.09)); f=t.math('MAXIMUM',h,g)
    b=t.bsdf('#cfa873',.5); tr=t.n('ShaderNodeBsdfTransparent'); mx=t.n('ShaderNodeMixShader'); t.l(f,mx.inputs[0]); t.l(tr.outputs[0],mx.inputs[1]); t.l(b,mx.inputs[2]); return t.done(mx.outputs[0])
# ------------------------------------------------------------------ primitivas
def bx(x0,y0,z0,x1,y1,z1,mat,bev=.002,seg=2,name='bx'):
    x0,x1=min(x0,x1),max(x0,x1); y0,y1=min(y0,y1),max(y0,y1); z0,z1=min(z0,z1),max(z0,z1)
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((x0+(v.co.x+.5)*(x1-x0),y0+(v.co.y+.5)*(y1-y0),z0+(v.co.z+.5)*(z1-z0)))
    b=min(bev,.45*min(x1-x0,y1-y0,z1-z0))
    if b>0: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    if b>.006: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); 
    ob=bpy.data.objects.new(name,me); ob.matrix_world=TM[-1].copy(); link(ob)
    if b>.006:
        try: me.set_sharp_from_angle(angle=rad(38))
        except Exception: pass
        m=ob.modifiers.new('w','WEIGHTED_NORMAL'); m.keep_sharp=True
    return ob
def cb(cx,cy,cz,w,d,h,mat,bev=.002,seg=2): return bx(cx-w/2,cy-d/2,cz-h/2,cx+w/2,cy+d/2,cz+h/2,mat,bev,seg)
def prism(pts,z0,z1,mat,cap=True,name='prism'):
    n=len(pts); v=[(x,y,z0) for x,y in pts]+[(x,y,z1) for x,y in pts]; f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    if cap: f+=[tuple(range(n))[::-1],tuple(range(n,2*n))]
    return mobj(v,f,mat,name=name)
def rrect(w,d,r,n=8,cx=0,cy=0):
    p=[]
    for (sx,sy,a0) in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for k in range(n+1): a=rad(a0+90*k/n); p.append((cx+sx*(w/2-r)+r*math.cos(a),cy+sy*(d/2-r)+r*math.sin(a)))
    return p
def rprism(cx,cy,w,d,z0,z1,r,mat,bev=.004):
    pts=rrect(w,d,r,8,cx,cy); ob=prism(pts,z0,z1,mat); return bevel(ob,bev)
def bevel(ob,b=.004,seg=2,ang=40,smooth=True):
    m=ob.modifiers.new('b','BEVEL'); m.width=b; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=rad(ang)
    if smooth:
        ob.data.polygons.foreach_set('use_smooth',[True]*len(ob.data.polygons)); w=ob.modifiers.new('w','WEIGHTED_NORMAL')
    return ob
def lathe(prof,mat,seg=48,x=0,y=0,z=0,smooth=True,cap=False):
    v=[];f=[];n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,h in prof: v.append((x+r*math.cos(a),y+r*math.sin(a),z+h))
    for i in range(seg):
        j=(i+1)%seg
        for k in range(n-1): f.append((i*n+k,j*n+k,j*n+k+1,i*n+k+1))
    if cap: f.append(tuple(i*n for i in range(seg))[::-1]); f.append(tuple(i*n+n-1 for i in range(seg)))
    ob=mobj(v,f,mat,smooth,'lathe')
    if smooth:
        try: ob.data.set_sharp_from_angle(angle=rad(42))
        except Exception: pass
    return ob
def cyl(x,y,z0,z1,r,mat,r2=None,seg=32,bev=.0015):
    r2=r if r2 is None else r2; b=min(bev,abs(z1-z0)*.4,r*.4,r2*.4) if min(r,r2)>0 else 0
    return lathe([(0,0),(r-b,0),(r,b),(r2,z1-z0-b),(r2-b,z1-z0),(0,z1-z0)],mat,seg,x,y,z0)
def tube(pts,r,mat,smooth=True,res=3,closed=False,bez=False):
    cu=bpy.data.curves.new('tube','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=True; cu.resolution_u=10
    if bez:
        sp=cu.splines.new('NURBS'); sp.points.add(len(pts)-1)
        for p,q in zip(sp.points,pts): p.co=(*q,1)
        sp.use_endpoint_u=True; sp.order_u=min(4,len(pts)); sp.use_cyclic_u=closed
    else:
        sp=cu.splines.new('POLY'); sp.points.add(len(pts)-1)
        for p,q in zip(sp.points,pts): p.co=(*q,1)
        sp.use_cyclic_u=closed
    sp.use_smooth=smooth; ob=bpy.data.objects.new('tube',cu); ob.matrix_world=TM[-1].copy(); cu.materials.append(mat); return link(ob)
def leg(p,q,r1,r2,mat,seg=20):
    p,q=Vector(p),Vector(q); d=q-p; m=d.to_track_quat('Z','Y').to_matrix().to_4x4(); TM.append(TM[-1]@Matrix.Translation(p)@m); o=cyl(0,0,0,d.length,r1,mat,r2,seg); TM.pop(); return o
def _axis(h,r,n,m):
    inner=np.linspace(-(h-r),h-r,n); rr=[h-r+r*math.tan(rad(45*k/m)) for k in range(1,m+1)]; return np.array([-x for x in rr[::-1]]+list(inner)+rr)
def cushion(w,d,h,mat,r=.05,puff=.02,wr=.003,n=14,m=5,seed=0,pb=.3,sag=0,ws=6.0,x=0,y=0,z=0):
    """almofadado: caixa arredondada estufada, centrada em x,y e com base em z"""
    hw,hd,hh=w/2,d/2,h/2; r=min(r,hw*.95,hd*.95,hh*.98); ax=_axis(hw,r,n,m); ay=_axis(hd,r,n,m); az=_axis(hh,r,3,m); idx={}; V=[]; F=[]
    def vid(p):
        k=tuple(round(c,5) for c in p)
        if k not in idx: idx[k]=len(V); V.append(p)
        return idx[k]
    def face(U,W,fn,flip):
        g=[[vid(fn(u,t)) for t in W] for u in U]
        for i in range(len(U)-1):
            for j in range(len(W)-1):
                q=(g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]); F.append(q[::-1] if flip else q)
    face(ax,ay,lambda a,b:(a,b,hh),False); face(ax,ay,lambda a,b:(a,b,-hh),True); face(ax,az,lambda a,b:(a,-hd,b),False); face(ax,az,lambda a,b:(a,hd,b),True); face(ay,az,lambda a,b:(hw,a,b),False); face(ay,az,lambda a,b:(-hw,a,b),True)
    P=np.array(V,float); inn=np.array([hw-r,hd-r,hh-r]); q=np.clip(P,-inn,inn); e=P-q; L=np.linalg.norm(e,axis=1,keepdims=True); P=q+e/np.maximum(L,1e-9)*r
    u=np.clip(P[:,0]/hw,-1,1); t=np.clip(P[:,1]/hd,-1,1); bulge=(1-u**4)*(1-t**4); top=np.clip(P[:,2]/hh,-1,1)
    P[:,2]+=bulge*np.where(top>0,puff*top,puff*pb*top)-sag*bulge*np.clip(top,0,1)
    ps=1+.35*puff/ max(hw,.01)*(1-np.abs(top)**2); P[:,0]*=ps; P[:,1]*=ps
    if wr:
        for i,p in enumerate(P):
            a=noise.noise(Vector((p[0]*ws+seed*7.1,p[1]*ws,p[2]*ws*1.3+seed))); b=noise.noise(Vector((p[0]*ws*2.6+seed,p[1]*ws*2.6+3,p[2]*ws*2.6))); k=(a+.45*b)*wr; P[i]+= (P[i]/np.linalg.norm(P[i]+1e-9))*k
    P+=np.array([x,y,z+hh]); return mobj(P,F,mat,True,'cushion')
def pillow(w,h,t,mat,seed=0,n=26,wr=.006,pinch=.07):
    """almofada solta no plano XY, espessura em Z, centrada"""
    V=[];F=[]
    us=np.sin(np.linspace(-math.pi/2,math.pi/2,n)); 
    for s in (1,-1):
        for u in us:
            for v in us:
                k=(max(0,1-abs(u)**2.6)**.62)*(max(0,1-abs(v)**2.6)**.62); X=w/2*u*(1-pinch*(1-v*v)); Y=h/2*v*(1-pinch*(1-u*u)); Z=s*t/2*k
                a=noise.noise(Vector((u*2.4+seed*3.3,v*2.4+seed,s*2))); ang=math.atan2(v,u); rad_=math.hypot(u,v); wv=math.sin(ang*13+seed+a*3)*max(0,rad_-.55)*(1-min(1,max(abs(u),abs(v)))**6); Z+=s*(a*wr*1.6*k**.5+wv*wr*1.5)
                V.append((X,Y,Z))
    N=n*n
    for s in (0,1):
        for i in range(n-1):
            for j in range(n-1):
                q=(s*N+i*n+j,s*N+(i+1)*n+j,s*N+(i+1)*n+j+1,s*N+i*n+j+1); F.append(q if s==0 else q[::-1])
    ob=mobj(V,F,mat,True,'pillow'); bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0008); bm.to_mesh(ob.data); bm.free(); ob.data.polygons.foreach_set('use_smooth',[True]*len(ob.data.polygons)); return ob
def curtain(p0,p1,z0,z1,mat,folds=9,depth=.045,seed=0,nz=14,open_=1.0):
    """cortina do ponto p0 a p1 (xy)"""
    p0,p1=Vector((*p0,0)),Vector((*p1,0)); d=p1-p0; L=d.length; ux=d.normalized(); uy=Vector((-ux.y,ux.x,0)); n=int(folds*14); V=[];F=[];rr=random.Random(seed); ph=[rr.uniform(-.5,.5) for _ in range(folds+2)]
    for j in range(nz+1):
        t=j/nz; z=z1+(z0-z1)*t
        for i in range(n+1):
            s=i/n; f=s*folds; k=ph[int(f)]*(1-f%1)+ph[int(f)+1]*(f%1); am=depth*(.75+.35*math.sin(3.1*f+seed)+.25*t); q=p0+ux*(L*s+.012*math.sin(f*2*math.pi*2+k)*t)+uy*(am*math.sin(2*math.pi*f+k*1.6*(1+.5*t))); V.append((q.x,q.y,z))
    for j in range(nz):
        for i in range(n): a=j*(n+1)+i; F.append((a,a+1,a+n+2,a+n+1))
    return mobj(V,F,mat,True,'curtain')
def uvplane(p,ux,uz,w,h,mat,thick=0):
    """retângulo com UV; p = canto inferior esquerdo"""
    p,ux,uz=Vector(p),Vector(ux),Vector(uz); v=[p,p+ux*w,p+ux*w+uz*h,p+uz*h]; ob=mobj(v,[(0,1,2,3)],mat,name='uvp'); uvl=ob.data.uv_layers.new(name='UVMap')
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uvl.data[i].uv=c
    return ob
def frame(cx,cz,w,h,path,y=0,fm=None,mat_w=.05,ft=.018,fd=.03):
    """quadro na parede (plano XZ local, face para -y)"""
    fm=fm or wood('oak','z')
    for a in ((cx-w/2,cz-h/2,cx-w/2+ft,cz+h/2),(cx+w/2-ft,cz-h/2,cx+w/2,cz+h/2),(cx-w/2+ft,cz-h/2,cx+w/2-ft,cz-h/2+ft),(cx-w/2+ft,cz+h/2-ft,cx+w/2-ft,cz+h/2)): bx(a[0],y-fd,a[1],a[2],y,a[3],fm,.001)
    bx(cx-w/2+ft,y-.012,cz-h/2+ft,cx+w/2-ft,y-.004,cz+h/2-ft,flat('#f3efe8',.8),0); uvplane((cx-w/2+ft+mat_w,y-.0135,cz-h/2+ft+mat_w),(1,0,0),(0,0,1),w-2*(ft+mat_w),h-2*(ft+mat_w),picture(path))
# ------------------------------------------------------------------ plantas
def _leaves(items,shape,mat,nu=5,nv=9):
    """items: lista (pos,dir,up,L,W,bend,fold). shape(t)->meia largura relativa"""
    V=[];F=[];UV=[]
    for (p,d,up,L,W,bend,fold) in items:
        d=Vector(d).normalized(); up=Vector(up); s=d.cross(up).normalized() if d.cross(up).length>1e-4 else Vector((1,0,0)); n=s.cross(d).normalized(); b=len(V)
        for j in range(nv):
            t=j/(nv-1); a=bend*t; c=Vector(p)+d*(L*(math.sin(a)/a if abs(a)>1e-4 else 1)*t)-n*(L*t*((1-math.cos(a))/a if abs(a)>1e-4 else 0)); dn=(n*math.cos(a)+d*math.sin(a)); hw=W/2*shape(t)
            for i in range(nu): u=-1+2*i/(nu-1); V.append(c+s*(hw*u)+dn*(fold*hw*abs(u)**1.4+.012*L*math.sin(9*t+u*2+b))); UV.append(((u+1)/2,t))
        for j in range(nv-1):
            for i in range(nu-1): q=b+j*nu+i; F.append((q,q+1,q+nu+1,q+nu))
    ob=mobj(V,F,mat,True,'leaves'); uvl=ob.data.uv_layers.new(name='UVMap'); idx=np.empty(len(ob.data.loops),int); ob.data.loops.foreach_get('vertex_index',idx); uvl.data.foreach_set('uv',np.array(UV,float)[idx].ravel()); return ob
sh_ov=lambda t: (max(0,math.sin(math.pi*min(1,t*.97+.02)))**.62)*(1-.12*t)
sh_fid=lambda t:(max(0,math.sin(math.pi*min(1,t*.96+.03)))**.5)*(.62+.55*t if t<.75 else 1.03)
sh_heart=lambda t:(1.05*(1-t)**.62*min(1,(t+.02)*9)**.55)
sh_sword=lambda t:(1-t**5)*(.72+.35*math.sin(math.pi*t))
def pot(r,h,mat,x=0,y=0,z=0,taper=.78,soil=True,rim=.012):
    lathe([(0,0),(r*taper,0),(r*taper+.004,.006),(r,h-.006),(r,h),(r-rim,h),(r-rim-.004,h-.04),(0,h-.04)],mat,56,x,y,z)
    if soil: cyl(x,y,z+h-.05,z+h-.03,r-rim-.004,flat('#33261c',.95),seg=40)
def ficus(x,y,z,H=1.6,seed=1,potr=.17,poth=.32,potm=None,nl=70,leafs=.24):
    rr=random.Random(seed); pot(potr,poth,potm or flat('#e9e3d8',.6),x,y,z); tr=flat('#6e5842',.8); items=[]
    for b in range(3):
        az=rr.uniform(0,6.28)+b*2.1; ln=(H-poth)*(1-.13*b); pts=[]; lean=.10+.10*b
        for k in range(7): t=k/6; pts.append((x+math.cos(az)*lean*t**1.3*H*.6+.012*math.sin(k*1.7+b),y+math.sin(az)*lean*t**1.3*H*.6+.012*math.cos(k*1.3),z+poth-.05+ln*t*.86))
        tube(pts,.0085-.0012*b,tr,bez=True); m=nl//3
        for k in range(m):
            t=.30+.70*(k/m); i=min(5,int(t*6)); f=t*6-i; p=Vector(pts[i]).lerp(Vector(pts[i+1]),f); a=k*2.4+b; el=.15+.75*t+rr.uniform(-.2,.2); d=(math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)); L=leafs*rr.uniform(.75,1.15)*(1.05-.25*t); items.append((p,d,(0,0,1),L,L*.62,rr.uniform(.5,1.1),.22))
    _leaves(items,sh_fid,leafm('#33502a','#5c7d3c',.3,.28))
def monstera(x,y,z,S=1.0,seed=2,potr=.17,poth=.28,potm=None,n=13):
    rr=random.Random(seed); pot(potr,poth,potm or flat('#c06a48',.75),x,y,z); st=flat('#5f7a3a',.5); V=[];F=[];UV=[]
    for k in range(n):
        a=k*2.399+rr.uniform(-.25,.25); q=k/n; reach=S*(.16+.34*q)*rr.uniform(.85,1.15); hh=S*(.95-.55*q)*rr.uniform(.9,1.1); b=Vector((x+.03*math.cos(a),y+.03*math.sin(a),z+poth-.04)); tip=Vector((x+reach*math.cos(a),y+reach*math.sin(a),z+poth+hh)); mid=b.lerp(tip,.5)+Vector((-.05*math.cos(a),-.05*math.sin(a),.10*S)); tube([b,mid,tip],.0055*S+.001,st,bez=True)
        L=S*rr.uniform(.26,.40); tilt=rr.uniform(.35,.8); d=Vector((math.cos(a)*math.cos(tilt),math.sin(a)*math.cos(tilt),-math.sin(tilt))); s=Vector((-math.sin(a),math.cos(a),0)); nrm=s.cross(d)*-1; o=len(V); V.append(tip+d*L*.12); UV.append((.5,.15)); M=84
        for i in range(M):
            th=2*math.pi*i/M; ct,sn=math.cos(th),math.sin(th); base=(.52+.40*ct if ct>0 else .52-.02*ct); w=.50; r=base*(1-.10*sn*sn)
            if abs(th-math.pi)<.35: r*=.35+.65*abs(th-math.pi)/.35
            sidek=abs(sn); cut=max(0,math.cos(th*9+1.2))**6*(.62 if .25<sidek else .0); r*=1-cut
            X=L*(.30+r*ct*1.0); Yy=L*w*1.9*r*sn*.98; bend=.22*L*((X/L-.2)**2)+.20*(abs(Yy)**1.5)/ (L**.5); V.append(tip+d*X+s*Yy-nrm*bend); UV.append((.5+Yy/L/2,X/L))
        for i in range(M): F.append((o,o+1+i,o+1+(i+1)%M))
    ob=mobj(V,F,leafm('#2f5227','#4f7836',.28,.25),True,'monstera'); uvl=ob.data.uv_layers.new(name='UVMap'); idx=np.empty(len(ob.data.loops),int); ob.data.loops.foreach_get('vertex_index',idx); uvl.data.foreach_set('uv',np.array(UV,float)[idx].ravel())
def palm(x,y,z,H=1.7,seed=3,potr=.18,poth=.34,potm=None,n=13,spread=.75):
    rr=random.Random(seed); pot(potr,poth,potm or flat('#d9d2c5',.7),x,y,z); st=flat('#7a8c45',.5); items=[]
    for k in range(n):
        a=k*2.399+rr.uniform(-.3,.3); q=k/n; h=(H-poth)*(1.0-.45*q)*rr.uniform(.92,1.08); out=spread*(.25+.75*q)*rr.uniform(.85,1.1); pts=[]
        for i in range(12): t=i/11; pts.append(Vector((x+math.cos(a)*out*t**1.7,y+math.sin(a)*out*t**1.7,z+poth-.03+h*(t*1.45-.45*t**2.6*(1+.5*q)))))
        tube(pts,.0045,st,bez=True); side=Vector((-math.sin(a),math.cos(a),0))
        for i in range(3,12):
            for hlf in (0,.5):
                j=i-hlf; i0=int(j); f=j-i0
                if i0+1>11: p=pts[11]; tg=(pts[11]-pts[10]).normalized()
                else: p=pts[i0].lerp(pts[i0+1],f); tg=(pts[i0+1]-pts[i0]).normalized()
                L=.30*math.sin(math.pi*min(1,(j-1.5)/10.5))**.6*rr.uniform(.85,1.1)*(H/1.7)**.5
                for s in (1,-1): d=(side*s*.85+tg*.62+Vector((0,0,-.05))).normalized(); items.append((p,d,(0,0,1),L,.034,rr.uniform(.5,1.0),.45))
    _leaves(items,sh_sword,leafm('#4d6b2c','#84a049',.4,.35),nu=3,nv=7)
def trailing(x,y,z,n=6,L=.5,seed=4,ax=.10,ay=.05,leaf=.055,mat=None):
    rr=random.Random(seed); st=flat('#6b8240',.5); items=[]
    for k in range(n):
        p=Vector((x+rr.uniform(-ax,ax),y+rr.uniform(-ay,ay),z)); a=rr.uniform(0,6.28); pts=[p]; l=L*rr.uniform(.5,1.1); m=max(4,int(l/.05))
        for i in range(1,m+1): t=i/m; pts.append(p+Vector((math.cos(a)*.10*min(1,t*3)+.02*math.sin(i*.9+k),math.sin(a)*.08*min(1,t*3)+.02*math.cos(i*.8),.05*math.sin(math.pi*min(1,t*2.2))-l*t)))
        tube(pts,.0018,st)
        for i in range(1,m+1): b=rr.uniform(0,6.28); s=leaf*rr.uniform(.7,1.2); items.append((pts[i],(math.cos(b)*.8,math.sin(b)*.8,-.45),(0,0,1),s,s*.85,.6,.2))
    _leaves(items,sh_heart,mat or leafm('#4c7233','#8fae4f',.35,.3),nu=5,nv=6)
def bushy(x,y,z,n=60,L=.28,W=.03,seed=5,mat=None,spread=.9,ax=.05,ay=.05):
    rr=random.Random(seed); items=[]
    for k in range(n):
        a=rr.uniform(0,6.28); el=rr.uniform(.55,1.45); l=L*rr.uniform(.6,1.15); items.append(((x+rr.uniform(-ax,ax),y+rr.uniform(-ay,ay),z),(math.cos(a)*math.cos(el)*spread,math.sin(a)*math.cos(el)*spread,math.sin(el)),(0,0,1),l,W,rr.uniform(.6,1.7),.35))
    _leaves(items,sh_sword,mat or leafm('#4f7034','#86a452',.4,.32),nu=3,nv=8)
def broad(x,y,z,n=36,L=.16,seed=6,mat=None,H=.3,ax=.06,ay=.06):
    rr=random.Random(seed); items=[]; st=flat('#6b8240',.5)
    for k in range(n):
        a=k*2.399; q=k/n; el=1.35-1.1*q+rr.uniform(-.15,.15); h=H*(1-.6*q)*rr.uniform(.8,1.1); b=(x+rr.uniform(-ax,ax)*.4,y+rr.uniform(-ay,ay)*.4,z); tip=(x+math.cos(a)*(ax+.12*q),y+math.sin(a)*(ay+.12*q),z+h); tube([b,tip],.0018,st); l=L*rr.uniform(.7,1.15); items.append((tip,(math.cos(a)*math.cos(el*.5),math.sin(a)*math.cos(el*.5),.25-.5*q),(0,0,1),l,l*.6,.8,.25))
    _leaves(items,sh_ov,mat or leafm('#3f6530','#7c9c4a',.35,.3))
def snake(x,y,z,H=.7,n=11,seed=8,potr=.12,poth=.22,potm=None):
    rr=random.Random(seed); pot(potr,poth,potm or flat('#efe9df',.6),x,y,z); items=[]
    for k in range(n): a=k*2.4; r=.05*rr.random()**.5; items.append(((x+r*math.cos(a),y+r*math.sin(a),z+poth-.05),(math.cos(a)*.13,math.sin(a)*.13,1),(math.cos(a+1.3),math.sin(a+1.3),.05),H*rr.uniform(.6,1.05),.065,.15,.35))
    _leaves(items,sh_sword,leafm('#4a5f3a','#8a9a58',.4,.12),nu=5,nv=9)
# ------------------------------------------------------------------ luz e câmera
def area(x,y,z,sx,sy,power,c='#ffffff',rot=(0,0,0),cam=False,glossy=True,spread=180,name='area'):
    l=bpy.data.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=power; l.color=srgb(c); l.spread=rad(spread); o=bpy.data.objects.new(name,l); o.matrix_world=TM[-1]@Matrix.Translation((x,y,z))@Euler([rad(a) for a in rot]).to_matrix().to_4x4(); link(o); o.visible_camera=cam; o.visible_glossy=glossy; return o
def point(x,y,z,power,c='#ffcf9a',r=.03): l=bpy.data.lights.new('pt','POINT'); l.energy=power; l.color=srgb(c); l.shadow_soft_size=r; o=bpy.data.objects.new('pt',l); o.matrix_world=TM[-1]@Matrix.Translation((x,y,z)); link(o); o.visible_camera=False; return o
def spot(x,y,z,power,c='#ffdcb4',ang=70,blend=.8,rot=(0,0,0),r=.03): l=bpy.data.lights.new('sp','SPOT'); l.energy=power; l.color=srgb(c); l.spot_size=rad(ang); l.spot_blend=blend; l.shadow_soft_size=r; o=bpy.data.objects.new('sp',l); o.matrix_world=TM[-1]@Matrix.Translation((x,y,z))@Euler([rad(a) for a in rot]).to_matrix().to_4x4(); link(o); return o
def downlight(x,y,z,power=14,c='#ffe2c2',ang=75):
    if not CFG['luminarias']: return
    cyl(x,y,z-.002,z+.001,.045,flat('#f7f4ee',.5),seg=28); cyl(x,y,z-.004,z-.0015,.030,glow('#ffe9cf',14),seg=24); return spot(x,y,z-.012,power,c,ang)
def world(hdr=None,strength=1.0,rot=0,cam_bg=None,tint=None):
    w=bpy.data.worlds.new('w'); SC.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); out=t.nodes.new('ShaderNodeOutputWorld'); bg=t.nodes.new('ShaderNodeBackground'); bg.inputs[1].default_value=strength
    if hdr:
        e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(hdr); m=t.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,rad(rot)); c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Generated'],m.inputs[0]); t.links.new(m.outputs[0],e.inputs[0]); src=e.outputs[0]
        if tint: mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; t.links.new(src,mx.inputs[6]); mx.inputs[7].default_value=col(tint); src=mx.outputs[2]
        t.links.new(src,bg.inputs[0])
    else: bg.inputs[0].default_value=col(tint or '#cfe0f0')
    if cam_bg:
        b2=t.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=col(cam_bg[0]); b2.inputs[1].default_value=cam_bg[1]; lp=t.nodes.new('ShaderNodeLightPath'); mx=t.nodes.new('ShaderNodeMixShader'); t.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); t.links.new(bg.outputs[0],mx.inputs[1]); t.links.new(b2.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],out.inputs[0])
    else: t.links.new(bg.outputs[0],out.inputs[0])
def sun(elev,az,power,c='#fff1dc',size=1.2): l=bpy.data.lights.new('sun','SUN'); l.energy=power; l.color=srgb(c); l.angle=rad(size); o=bpy.data.objects.new('sun',l); d=Vector((math.cos(rad(az))*math.cos(rad(elev)),math.sin(rad(az))*math.cos(rad(elev)),math.sin(rad(elev)))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return link(o)
def camera(p,look,mm=18,shift=(0,0),dof=None,fstop=5.6,clip=.05,pitch=False):
    """câmera nivelada (verticais retas). look = ponto xy; mm equivalente 36mm"""
    c=bpy.data.cameras.new('cam'); c.lens=mm; c.sensor_width=36; c.shift_x,c.shift_y=shift; c.clip_start=clip; o=bpy.data.objects.new('cam',c); o.location=p; d=Vector((look[0]-p[0],look[1]-p[1],(look[2]-p[2]) if (pitch and len(look)>2) else 0)); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); link(o); SC.camera=o
    if dof: c.dof.use_dof=True; c.dof.focus_distance=dof; c.dof.aperture_fstop=fstop
    return o
def render(path,w=1600,h=1067,spp=96,exp=0,look='AgX - Medium High Contrast',wb=None,thr=.02,bounces=7,view='AgX',alpha=False):
    r=SC.render; r.engine='CYCLES'; r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; c=SC.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=thr; c.adaptive_min_samples=max(16,spp//4); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'; c.denoising_quality='HIGH'
    c.max_bounces=bounces; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=6; c.transparent_max_bounces=10; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6; c.use_light_tree=True; c.blur_glossy=.6
    r.threads_mode='AUTO'; r.film_transparent=alpha; v=SC.view_settings; v.view_transform=view; 
    try: v.look=look
    except Exception: pass
    v.exposure=exp
    if wb:
        try: v.use_white_balance=True; v.white_balance_temperature=wb[0]; v.white_balance_tint=wb[1]
        except Exception as e: print(e)
    r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if alpha else 'RGB'; r.image_settings.color_depth='16'; r.filepath=path; r.use_persistent_data=False
    import time; t0=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',path,round(time.time()-t0,1),'s',flush=True)
def gltf(path,x=0,y=0,z=0,rz=0,sc=1,mats=None,skip=()):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path); new=[o for o in bpy.data.objects if o not in before]; root=bpy.data.objects.new('gl',None); link(root)
    for o in new:
        if o.type in ('CAMERA','LIGHT') or any(k in o.name for k in skip): bpy.data.objects.remove(o); continue
        if o.parent is None: o.parent=root
    root.matrix_world=TM[-1]@Matrix.Translation((x,y,z))@Matrix.Rotation(rad(rz),4,'Z')@Matrix.Scale(sc,4); return root,[o for o in bpy.data.objects if o not in before]

__all__=[k for k in list(globals()) if not k.startswith('__')]
