"""Medir o ambiente pela grade do piso (homografia). Uso: python3 medir.py medidas.json
{"modulo":[0.335,0.335],                      lado da peça em metros, em x e em y da grade (com o rejunte)
 "colunas":{"0":[[x,y],[x,y]], "1":[...]},    cada junta: dois pontos em pixels e o número dela na grade
 "linhas": {"0":[[x,y],[x,y]], ...},
 "pontos":{"canto_a":[x,y], ...},             pontos NO CHÃO que você quer localizar
 "distancias":[["canto_a","canto_b"]],
 "quadro":[464,832],                          largura e altura do vídeo, para a câmera
 "alturas":{"topo_porta":["pe_porta",[x,y]]}} altura do pixel [x,y] na vertical do ponto de chão citado
Leia as juntas com `quadros.py corte`. Use pelo menos 4 colunas e 4 linhas bem espalhadas.
Resíduo até 0,03 peça é bom; acima de 0,06, alguma junta foi numerada ou lida errado."""
import sys,json,cv2,numpy as np
def ajustar(cols,rows):
    ln=lambda p,q:np.cross([*p,1.],[*q,1.]); s=[];d=[]
    for i,(p,q) in cols.items():
        for j,(a,b) in rows.items(): x=np.cross(ln(p,q),ln(a,b)); s.append(x[:2]/x[2]); d.append((float(i),float(j)))
    s,d=np.array(s),np.array(d); H,_=cv2.findHomography(s,d,0); e=np.linalg.norm(aplicar(H,s)-d,axis=1); return H,float(np.sqrt((e**2).mean())),float(e.max())
def aplicar(H,p): p=np.atleast_2d(np.array(p,float)); q=np.c_[p,np.ones(len(p))]@H.T; return q[:,:2]/q[:,2:]
def camera(Hm,W,Ht,f=None):
    """Hm: pixel -> metros no chão. Devolve K,R,t,centro (centro óptico no meio do quadro)"""
    G=np.array([[1,0,-W/2],[0,1,-Ht/2],[0,0,1.]])@np.linalg.inv(Hm); G/=G[2,2]; a,b,h=G.T; m=a[:2]@b[:2]; n=a[2]*b[2]; f1=np.sqrt(-m/n) if n and -m/n>0 else np.nan; c=a[:2]@a[:2]-b[:2]@b[:2]; e=b[2]**2-a[2]**2; f2=np.sqrt(c/e) if e and c/e>0 else np.nan
    f=f or np.nanmean([f1,f2]); Ki=np.diag([1/f,1/f,1.]); r1,r2,t=Ki@a,Ki@b,Ki@h; k=2/(np.linalg.norm(r1)+np.linalg.norm(r2)); r1,r2,t=r1*k,r2*k,t*k
    if t[2]<0: r1,r2,t=-r1,-r2,-t
    U,_,V=np.linalg.svd(np.c_[r1,r2,np.cross(r1,r2)]); R=U@V; K=np.array([[f,0,W/2],[0,f,Ht/2],[0,0,1.]]); return K,R,t,-R.T@t,(f1,f2)
def altura(K,R,c0,base,px): d=R.T@np.linalg.inv(K)@np.array([*px,1.]); s=((np.array(base)-c0[:2])@d[:2])/(d[:2]@d[:2]); return float((c0+s*d)[2]*np.sign(c0[2]))
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    j=json.load(open(sys.argv[1])); mx,my=j['modulo'] if isinstance(j['modulo'],list) else (j['modulo'],)*2; H,rms,mx_e=ajustar(j['colunas'],j['linhas']); print(f'resíduo {rms:.3f} peça (máx {mx_e:.3f})',' OK' if rms<.035 else ' REVER as juntas' if rms>.06 else ' aceitável')
    M=np.diag([mx,my,1.])@H; P={k:aplicar(M,v)[0] for k,v in j.get('pontos',{}).items()}
    for k,v in P.items(): print(f'{k:22s} x={v[0]:6.2f}  y={v[1]:6.2f} m')
    for a,b in j.get('distancias',[]): print(f'{a} -> {b}: {np.linalg.norm(P[a]-P[b]):.2f} m')
    if j.get('alturas'):
        K,R,t,c0,ff=camera(M,*j['quadro']); print(f'focal {K[0,0]:.0f} px (as duas estimativas {ff[0]:.0f} e {ff[1]:.0f} devem ficar próximas), câmera a {abs(c0[2]):.2f} m do chão')
        for k,(b,px) in j['alturas'].items(): print(f'altura {k}: {altura(K,R,c0,P[b],px):.2f} m')
