"""Ver o vídeo por quadros.
  folha  VIDEO saida_dir [passo_s=2] [colunas=6]      folhas de contato com o tempo em cada quadro
  tira   VIDEO t1,t2,t3 saida.jpg                      quadros lado a lado, em tamanho cheio
  corte  VIDEO t x0 y0 x1 y1 escala saida.jpg          recorte ampliado com régua em pixels do quadro original
  nitido VIDEO t saida.png [janela_s=0.7]              quadro mais nítido perto de t"""
import sys,os,cv2,numpy as np
def ler(c,t): c.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,f=c.read(); return f if ok else None
def rot(f,t): f=f.copy(); cv2.putText(f,f'{t:.1f}s',(8,30),0,.9,(0,0,0),5); cv2.putText(f,f'{t:.1f}s',(8,30),0,.9,(0,255,255),2); return f
a=sys.argv
if len(a)<3: sys.exit(__doc__)
c=cv2.VideoCapture(a[2]); fps=c.get(5) or 30; dur=c.get(7)/fps
if a[1]=='folha':
    os.makedirs(a[3],exist_ok=True); passo=float(a[4]) if len(a)>4 else 2; col=int(a[5]) if len(a)>5 else 6; Q=[]
    for t in np.arange(0,dur,passo):
        f=ler(c,t)
        if f is not None: k=300/f.shape[1] if f.shape[0]>f.shape[1] else 420/f.shape[1]; Q.append(rot(cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA),t))
    n=col*3
    for i in range(0,len(Q),n):
        q=Q[i:i+n]; q+=[np.zeros_like(Q[0])]*(-len(q)%col); cv2.imwrite(f'{a[3]}/folha_{i//n+1:02d}.jpg',np.vstack([np.hstack(q[j:j+col]) for j in range(0,len(q),col)]),[1,85])
    print(f'duração {dur:.0f}s, {int(c.get(3))}x{int(c.get(4))}, {len(Q)} quadros em {a[3]}')
elif a[1]=='tira': cv2.imwrite(a[4],np.hstack([rot(ler(c,float(t)),float(t)) for t in a[3].split(',')]),[1,92])
elif a[1]=='corte':
    t,x0,y0,x1,y1,s,out=float(a[3]),*map(int,a[4:8]),float(a[8]),a[9]; im=cv2.resize(ler(c,t)[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); st=20 if s>=2 else 50
    for x in range((x0//st+1)*st,x1,st):
        X=int((x-x0)*s); cv2.line(im,(X,0),(X,14 if x%100==0 else 7),(0,0,255),1)
        if x%(2*st)==0: cv2.putText(im,str(x),(X-14,28),0,.45,(0,0,255),1,cv2.LINE_AA)
    for y in range((y0//st+1)*st,y1,st):
        Y=int((y-y0)*s); cv2.line(im,(0,Y),(8,Y),(0,0,255),1)
        if y%(2*st)==0: cv2.putText(im,str(y),(10,Y+5),0,.45,(0,0,255),1,cv2.LINE_AA)
    cv2.imwrite(out,im,[1,92])
elif a[1]=='nitido':
    t=float(a[3]); w=float(a[5]) if len(a)>5 else .7; b=(-1,0,None)
    for k in np.arange(max(0,t-w),t+w,1/15):
        f=ler(c,k)
        if f is not None: v=cv2.Laplacian(cv2.cvtColor(f,6),cv2.CV_64F).var(); b=max(b,(v,k,f),key=lambda z:z[0])
    cv2.imwrite(a[4],b[2]); print(f'quadro em {b[1]:.2f}s')
