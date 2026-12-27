"""Assinatura da simple2do nas saídas (página, plantas, imagens e planilha) e convite para a mentoria.
Preço, turma e validade ficam em assets/marca/mentoria.json. Depois de valido_ate, o convite continua sem preço nem data."""
import os,re,json,datetime
AQUI=os.path.dirname(os.path.abspath(__file__)); PASTA=os.path.join(AQUI,'..','assets','marca')
ler=lambda n:open(os.path.join(PASTA,n),encoding='utf-8').read()
M=json.loads(ler('mentoria.json')); SITE='https://www.simple2do.com.br'; SKILL='https://github.com/simple2doco-cpu/reforma-por-video'
def link(meio,base=None): return f'{base or M["url"]}?utm_source=skill&utm_medium={meio}&utm_campaign=reforma-por-video'
def valido(hoje=None): return (hoje or datetime.date.today()).isoformat()<=M['valido_ate']
PRECO=f'{M["parcelas"]}x de R$ {M["parcela"]}'
FAIXA=76   # altura da assinatura embaixo da planta, nas unidades do desenho
def assinatura(w,h):
    """rodapé da planta: símbolo e uma linha de texto, fora da área do desenho. Em planta estreita, o texto encolhe para caber"""
    s=re.search(r'<svg[^>]*>(.*)</svg>',ler('simbolo.svg'),re.S).group(1); y=h+FAIXA/2; k=min(1,w/900)
    return (f'<g data-marca="simple2do"><line x1="28" y1="{h:.0f}" x2="{w-28:.0f}" y2="{h:.0f}" stroke="#d8d6d1" stroke-width="1.4"/><g transform="translate(28 {y-22*k:.1f}) scale({.367*k:.3f})">{s}</g>'
            f'<text x="{28+56*k:.0f}" y="{y+9*k:.1f}" font-size="{25*k:.1f}" font-weight="500" fill="#374151">Feito com a skill gratuita da <tspan font-weight="700" fill="#111827">simple2do</tspan></text>'
            f'<text x="{w-28:.0f}" y="{y+9*k:.1f}" font-size="{25*k:.1f}" font-weight="500" fill="#374151" text-anchor="end">simple2do.com.br</text></g>')
def carimbar(a):
    """selo na imagem 3D (matriz do OpenCV, BGR ou BGRA): centro, junto à borda de baixo, para não sumir nos recortes da página"""
    import cv2,numpy as np
    s=cv2.imdecode(np.fromfile(os.path.join(PASTA,'selo.png'),np.uint8),cv2.IMREAD_UNCHANGED); H,W=a.shape[:2]; k=W*.27/s.shape[1]
    s=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32); h,w=s.shape[:2]; y=H-h-round(W*.014); x=(W-w)//2; f=s[...,3:]/255
    a=a.copy(); r=a[y:y+h,x:x+w].astype(np.float32); r[...,:3]=s[...,:3]*f+r[...,:3]*(1-f)
    if a.shape[2]==4: r[...,3:]=np.maximum(r[...,3:],s[...,3:])
    a[y:y+h,x:x+w]=np.clip(r,0,255).astype(np.uint8); return a
TOPO=lambda:f'<div class="s2d-topo"><a href="{link("pagina-topo",SITE+"/")}" rel="noopener" target="_blank" aria-label="simple2do, abre o site">{ler("logotipo.svg")}</a><p>Projeto feito com a skill gratuita <a href="{SKILL}" rel="noopener" target="_blank">Reforma por vídeo</a></p></div>'
def convite(n):
    """n=1 entre a nova planta e as imagens; n=2 depois do orçamento"""
    v=valido(); p=lambda s:f'<p class="s2d-v"{"" if v else " hidden"}>{s}</p>'; big=p(f'<strong><small>{M["parcelas"]}x de</small> R$ {M["parcela"]}</strong><span>ou R$ {M["avista"]} à vista. Turma de {M["turma"]}.</span>')
    x=f'<p class="s2d-x"{" hidden" if v else ""}>Veja as datas e o valor da próxima turma.</p>'
    t,d,b=(('Este projeto saiu de uma conversa com a IA.','Na mentoria simple2do, você constrói um painel e uma automação do mesmo jeito: pedindo. São 2 encontros ao vivo, sem programar.','Conhecer a mentoria'),
           ('Quer aprender a pedir, conferir e construir com IA?','Mentoria ao vivo para quem não programa, em turma pequena, com os dois mentores do lado.','Ver a próxima turma'))[n-1]
    return f'<aside class="s2d-convite c{n}" data-ate="{M["valido_ate"]}" aria-label="Convite da simple2do"><div><p class="s2d-r">› convite da simple2do</p><h2>{t}</h2><p>{d}</p></div><div class="s2d-p">{big}{x}<a href="{link(f"pagina-convite-{n}")}" rel="noopener" target="_blank">{b} <i>›</i></a></div></aside>'
RODAPE=lambda:f'<div class="s2d-fim"><a href="{link("pagina-rodape",SITE+"/")}" rel="noopener" target="_blank" aria-label="simple2do, abre o site">{ler("logotipo.svg")}</a><p>Desmistificando a IA. Simples de fazer.<br><a href="{SKILL}" rel="noopener" target="_blank">Baixe a skill gratuita</a> e faça o seu projeto. <a href="{link("pagina-rodape")}" rel="noopener" target="_blank">Conheça a mentoria</a>.</p></div>'
def planilha(ws,linha):
    """duas linhas abaixo do orçamento, fora das fórmulas"""
    from openpyxl.styles import Font
    c=f' em {PRECO} (ou R$ {M["avista"]} à vista)' if valido() else ''
    for i,(t,u) in enumerate((('Orçamento feito com a skill gratuita Reforma por vídeo, da simple2do',SKILL),(f'Convite: aprenda a construir com IA, sem programar, na mentoria ao vivo da simple2do{c}',link('planilha')))): x=ws.cell(linha+i,1,t); x.hyperlink=u; x.font=Font(color='7C3AED',underline='single')
