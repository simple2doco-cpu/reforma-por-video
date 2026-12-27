"""Monta a página da proposta. Uso: python3 pagina.py conteudo.py orc.json pasta_site
pasta_site/img/ precisa ter as imagens .webp citadas no conteudo.py (nomes sem extensão).
conteudo.py define os textos; veja assets/exemplo/conteudo.py. Campo que faltar interrompe a montagem."""
import sys,os,re,json,runpy
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import marca
AQUI=os.path.dirname(os.path.abspath(__file__)); br=lambda v:f'{v:,.0f}'.replace(',','.')
def montar(cfg,orc,site,modelo=None):
    J=json.load(open(orc,encoding='utf-8')); c=runpy.run_path(cfg,init_globals=dict(ORC=json.load(open(orc,encoding='utf-8')),br=br)); CAP=c['CAP']; base=os.path.dirname(os.path.abspath(cfg)); M=J['niveis'][1]
    falta=[n for n in set(list(CAP)+[a['hoje'] for a in c['AMB'] if a.get('hoje')]+[o[0] for o in c['OBS']]+['planta3d']) if not os.path.exists(f'{site}/img/{n}.webp')]
    if falta: print('ATENÇÃO, imagens que faltam em img/ (ficaram fora da página):',', '.join(sorted(falta)))
    tem=lambda n:n not in falta; CAP={k:v for k,v in CAP.items() if tem(k)}
    for a in c['AMB']: a['fotos']=[f if isinstance(f,str) else (f if all(map(tem,f)) else next(filter(tem,f))) for f in a['fotos'] if (tem(f) if isinstance(f,str) else any(map(tem,f)))]
    AMBS=[a for a in c['AMB'] if a['fotos']]
    svg=lambda n:open(os.path.join(base,n),encoding='utf-8').read().replace('<svg ','<svg class="planta" ',1)
    foto=lambda k,cls='',cedo=False:f'<button type="button" class="foto {cls}" data-zoom="{k}" aria-label="Ampliar: {CAP[k]}"><img src="img/{k}.webp" width="1320" height="880" alt="{CAP[k]}" {"fetchpriority=high" if cedo else "loading=lazy"} decoding="async"></button>'
    hoje=lambda n,t='Hoje':f'<button type="button" class="hoje" data-zoom="{n}" aria-label="Ampliar a imagem de como está hoje"><img src="img/{n}.webp" alt="Quadro do vídeo da visita" loading="lazy" width="464" height="832"><span>{t}</span></button>'
    def grupo(f): return foto(f) if isinstance(f,str) else '<div class="dianoite"><div class="sel" role="group" aria-label="Horário da imagem"><button type="button" aria-pressed="true" data-dn="0">Dia</button><button type="button" aria-pressed="false" data-dn="1">Noite</button></div>'+foto(f[0],'dn dia')+foto(f[1],'dn noite')+'</div>'
    AMB=''.join(f'<article class="amb" id="amb-{a["id"]}"><div class="fotos">{"".join(grupo(f) for f in a["fotos"])}</div><div class="ambtxt"><h3>{a["nome"]}</h3><p>{a["txt"]}</p>{hoje(a["hoje"]) if a.get("hoje") else ""}</div></article>' for a in AMBS)
    td=lambda v,l,k:f'<td class="n{"" if v else " z"}" data-l="{l}" data-k="{k}">{br(v) if v else "–"}</td>'; RT=('obra','material','móveis'); TB=''
    for gi,G in enumerate(J['grupos']):
        s=[sum(i['v'][1][k] for i in G['itens']) for k in range(3)]; TB+=f'<tbody data-g="{gi}"><tr class="g"><th scope="rowgroup"><button type="button" aria-expanded="true">{G["nome"]}</button></th>'+''.join(td(s[k],RT[k],f'{gi}.g.{k}') for k in range(3))+f'<td class="n t" data-k="{gi}.g.t">{br(sum(s))}</td></tr>'
        for ii,i in enumerate(G['itens']): v=i['v'][1]; TB+=f'<tr><th scope="row">{i["n"]}{"<small>"+i["d"]+"</small>" if i["d"] else ""}</th>'+''.join(td(v[k],RT[k],f'{gi}.{ii}.{k}') for k in range(3))+f'<td class="n t"><span data-k="{gi}.{ii}.t">{br(sum(v))}</span>{"<i>estimativa</i>" if i["b"]=="E" else ""}</td></tr>'
        TB+='</tbody>'
    Z='<td class="n z">–</td>'; TB+=f'<tbody class="fim"><tr><th scope="row">Administração da obra<small><span data-k="padm">{M["padm"]:.0%}</span> sobre obra e material, sem o projeto</small></th>{td(M["adm"],"obra","adm")}{Z}{Z}<td class="n t" data-k="adm">{br(M["adm"])}</td></tr><tr><th scope="row">Reserva para imprevistos<small>{M["pres"]:.0%} sobre obra e material</small></th>{Z}{Z}{Z}<td class="n t" data-k="res">{br(M["res"])}</td></tr></tbody><tfoot><tr><th scope="row">Total</th>{td(M["obra"],"obra","obra")}{td(M["material"],"material","material")}{td(M["moveis"],"móveis","moveis")}<td class="n t" data-k="total">{br(M["total"])}</td></tr></tfoot>'
    li=lambda L:''.join(L); R=dict(TITULO=c['TITULO'],BUSCA=c['BUSCA'],LEGENDA_CAPA=c['LEGENDA_CAPA'],H1=c['H1'],LEAD=c['LEAD'],CAPA=foto(c['CAPA'],'',True),FATOS=li(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in c['FATOS']),
     OBS=li(f'<li>{hoje(n)}<div><h3>{t}</h3><p>{p}</p></div></li>' for n,t,p in c['OBS']),MUDA=li(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in c['MUDA']),PASS=li(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in c['PASSAGENS']),NOTA_NOVA=f'<p class="nota" style="margin-top:14px">{c["NOTA_NOVA"]}</p>' if c.get('NOTA_NOVA') else '',NOTA_ORC=f'<p class="nota" style="max-width:62ch">{c["NOTA_ORC"]}</p>' if c.get('NOTA_ORC') else '',
     ECO=li(f'<li><span>{a}</span><b>{b}</b></li>' for a,b in c['ECO']),CUID=li(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in c['CUID']),RODAPE=c['RODAPE'],AMB=AMB,TB=TB,TOTAL=br(M['total']),FON=li(f'<li>{a}: <a href="{u}" rel="noopener" target="_blank">{b}</a></li>' for a,b,u in J['fontes']),
     DADOS=json.dumps(dict(g=[[i['v'] for i in G['itens']] for G in J['grupos']],n=J['niveis']),ensure_ascii=False,separators=(',',':')),CAPS=json.dumps(CAP,ensure_ascii=False),S2D_TOPO=marca.TOPO(),S2D_CONVITE_1=marca.convite(1),S2D_CONVITE_2=marca.convite(2),S2D_RODAPE=marca.RODAPE(),**{'INTRO_'+k.upper():v for k,v in c['INTRO'].items()},**{k:svg(v) for k,v in c['PLANTAS'].items()})
    h=open(modelo or os.path.join(AQUI,'..','assets','pagina','modelo.html'),encoding='utf-8').read()
    for k,v in R.items(): h=h.replace('{{'+k+'}}',v)
    if not tem('planta3d'): h=re.sub(r'<div class="sel" role="group" aria-label="Tipo de planta">.*?</div>\s*','',h,flags=re.S); h=re.sub(r'<button type="button" class="folha" data-zoom="planta3d".*?</button>','',h,flags=re.S)
    s=re.findall(r'\{\{(\w+)\}\}',h); assert not s,f'campos sem conteúdo: {sorted(set(s))}'
    os.makedirs(site,exist_ok=True); open(f'{site}/index.html','w',encoding='utf-8').write(h); print(f'{site}/index.html',len(h)//1024,'KB')
if __name__=='__main__':
    if len(sys.argv)<4: sys.exit(__doc__)
    montar(*sys.argv[1:4])
