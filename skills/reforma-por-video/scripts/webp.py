"""Converte renders e quadros do vídeo para a página. Uso: python3 webp.py pasta_ou_arquivos... site/img
Mantém o nome do arquivo (sala.png -> sala.webp), aceita PNG de 16 bits e fundo transparente. Largura máxima 1320 px (planta3d: 1100).
As imagens 3D recebem o selo "Simulação 3D · simple2do". Quadros do vídeo (hoje_*) ficam sem selo."""
import sys,os,glob,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from marca import carimbar
if len(sys.argv)<3: sys.exit(__doc__)
out=sys.argv[-1]; os.makedirs(out,exist_ok=True); F=[]
for a in sys.argv[1:-1]: F+=sorted(glob.glob(a+'/*.png')+glob.glob(a+'/*.jpg')) if os.path.isdir(a) else [a]
for f in F:
    a=cv2.imread(f,cv2.IMREAD_UNCHANGED); n=os.path.splitext(os.path.basename(f))[0]
    if a is None: print('não abriu',f); continue
    if a.dtype==np.uint16: a=cv2.convertScaleAbs(a,alpha=1/257)
    m=1100 if n=='planta3d' else 1320
    if a.shape[1]>m: a=cv2.resize(a,(m,round(a.shape[0]*m/a.shape[1])),interpolation=cv2.INTER_AREA)
    if a.ndim==3 and a.shape[2]==4 and a[...,3].min()==255: a=a[...,:3]
    if a.ndim==3 and not n.startswith('hoje_'): a=carimbar(a)
    p=f'{out}/{n}.webp'; cv2.imwrite(p,a,[cv2.IMWRITE_WEBP_QUALITY,90]); print(f'{n:20s} {a.shape[1]}x{a.shape[0]} {os.path.getsize(p)//1024} KB')
