"""Orçamento em três níveis (econômico, médio, alto), com obra, material e móveis separados em cada linha.
Uso: python3 orcamento.py linhas.py [pasta_saida]   ->  orc.json (para a página) e um .xlsx com fórmulas
linhas.py define:
  NOME        nome do arquivo .xlsx, sem extensão
  F           fator de mão de obra da tabela usada para a cidade (ex.: 1.05)
  ADM, RES    (econ, médio, alto) da administração da obra e da reserva
  SEM_ADM     grupos sobre os quais não incide administração (ex.: projeto)
  G           [(grupo, [(item, detalhe, qtd, unidade, OBRA, MATERIAL, MOVEIS, base), ...]), ...]
              OBRA/MATERIAL/MOVEIS = (min, med, max) em R$ por unidade; z=(0,0,0); base 'P' pesquisado ou 'E' estimado
  FONTES      [(o que foi consultado, nome da fonte, link), ...]
  NOTAS       [frases para a aba Fontes]"""
import sys,os,json,math,runpy
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import marca
NIV=('Econômico','Médio','Alto')
def r10(x): return int(math.floor(x/10+.5)*10)
def total(m,i):
    R=[]
    for g,LL in m['G']:
        a=[0,0,0]
        for it in LL: a=[x+r10(it[2]*it[4+k][i]) for k,x in enumerate(a)]
        R.append((g,a))
    b=[sum(r[1][k] for r in R) for k in range(3)]; ob=sum(sum(r[1][:2]) for r in R if r[0] not in m['SEM_ADM']); adm=r10(ob*m['ADM'][i]); res=r10((b[0]+b[1]+adm)*m['RES'][i])
    return dict(nome=NIV[i],grupos=R,adm=adm,padm=m['ADM'][i],pres=m['RES'][i],res=res,obra=b[0]+adm,material=b[1],moveis=b[2],total=sum(b)+adm+res)
def xlsx(m,arq):
    from openpyxl import Workbook
    from openpyxl.styles import Font,PatternFill,Alignment
    from openpyxl.worksheet.datavalidation import DataValidation
    G=m['G']; linhas=[(g,)+tuple(it) for g,LL in G for it in LL]; wb=Workbook(); ws=wb.active; ws.title='Orçamento'; wp=wb.create_sheet('Preços'); wf=wb.create_sheet('Fontes'); bold=Font(bold=True); head=PatternFill('solid',fgColor='F3F3F3'); inp=PatternFill('solid',fgColor='FFF4D6'); R='#,##0'; n=len(linhas); H=12; P=H+1; U=H+n; AD=U+1; RS=U+2
    top=[('Padrão de acabamento','Médio'),('Administração da obra','=INDEX(Preços!$B$2:$D$2,1,Preços!$B$1)'),('Reserva para imprevistos',m['RES'][1]),('Obra (mão de obra)',f'=SUM(B{P}:B{AD})'),('Material',f'=SUM(C{P}:C{AD})'),('Móveis e equipamentos',f'=SUM(D{P}:D{AD})'),('Reserva',f'=E{RS}'),('Total previsto',f'=SUM(E{P}:E{RS})'),('Total com os valores fechados',f'=SUMIFS(E{P}:E{RS},L{P}:L{RS},"")+SUM(L{P}:L{RS})')]
    for r,(a,b) in enumerate(top,1): ws.cell(r,1,a).font=bold; c=ws.cell(r,2,b); c.number_format='0%' if r in (2,3) else R; c.alignment=Alignment(horizontal='right')
    for r in (1,3): ws.cell(r,2).fill=inp
    dv=DataValidation(type='list',formula1='"Econômico,Médio,Alto"',allow_blank=False); ws.add_data_validation(dv); dv.add('B1')
    for c,h in enumerate(['Item','Obra (R$)','Material (R$)','Móveis e equip. (R$)','Total (R$)','Tipo','Quantidade','Unidade','Obra por unidade','Material por unidade','Móveis por unidade','Valor fechado (R$)','Base do preço','Detalhe'],1): x=ws.cell(H,c,h); x.fill=head; x.font=bold; x.alignment=Alignment(wrap_text=True,vertical='center')
    for k,(g,nome,det,qt,un,mo,mat,mov,b) in enumerate(linhas):
        r=P+k; q=5+k; ws.cell(r,1,nome); ws.cell(r,5,f'=SUM(B{r}:D{r})'); ws.cell(r,6,g); ws.cell(r,7,qt); ws.cell(r,8,un); ws.cell(r,12).fill=inp; ws.cell(r,13,'Pesquisa' if b=='P' else 'Estimativa'); ws.cell(r,14,det or None)
        for j,(c0,c1) in enumerate((('B','D'),('E','G'),('H','J'))): ws.cell(r,2+j,f'=ROUND(G{r}*{"IJK"[j]}{r},-1)'); ws.cell(r,9+j,f'=INDEX(Preços!{c0}{q}:{c1}{q},1,Preços!$B$1)').number_format='#,##0.00'
        for c in (2,3,4,5,12): ws.cell(r,c).number_format=R
        for j,v in enumerate((mo,mat,mov)):
            for i in range(3): wp.cell(q,2+3*j+i,v[i]).number_format='#,##0.00'
        wp.cell(q,1,nome); wp.cell(q,11,un); wp.cell(q,12,'Pesquisa' if b=='P' else 'Estimativa')
    menos=''.join(f'-SUMIFS({c}{P}:{c}{U},F{P}:F{U},"{s}")' for s in m['SEM_ADM'] for c in 'BC')
    for r,nome,f2,det in ((AD,'Administração da obra',f'=ROUND(B2*(SUM(B{P}:C{U}){menos}),-1)','percentual sobre obra e material'),(RS,'Reserva para imprevistos',None,'percentual sobre obra e material')):
        ws.cell(r,1,nome); ws.cell(r,6,'Gestão'); ws.cell(r,13,'Estimativa'); ws.cell(r,14,det)
        if f2: ws.cell(r,2,f2); ws.cell(r,3,0); ws.cell(r,4,0); ws.cell(r,5,f'=SUM(B{r}:D{r})')
        else: ws.cell(r,5,f'=ROUND(B3*(SUM(B{P}:C{AD})),-1)')
        for c in (2,3,4,5,12): ws.cell(r,c).number_format=R
    marca.planilha(ws,RS+2)
    for c,w in zip('ABCDEFGHIJKLMN',(44,13,13,15,13,30,11,9,13,13,13,14,13,46)): ws.column_dimensions[c].width=w
    ws.freeze_panes=ws.cell(P,2); wp['A1']='Nível em uso'; wp['B1']='=MATCH(Orçamento!B1,B3:D3,0)'; wp['A2']='Administração da obra'; wp['A3']='Padrão'
    for i in range(3): wp.cell(2,2+i,m['ADM'][i]).number_format='0%'
    for j,t in enumerate(('Obra','Material','Móveis')):
        for i in range(3): wp.cell(3,2+3*j+i,NIV[i]); wp.cell(4,2+3*j+i,f'{t}: {NIV[i].lower()}')
    wp.cell(4,1,'Item (R$ por unidade)'); wp.cell(4,11,'Unidade'); wp.cell(4,12,'Base do preço'); wp.column_dimensions['A'].width=44; wp.freeze_panes='B5'
    for c in range(1,13): wp.cell(4,c).fill=head; wp.cell(4,c).font=bold
    for c,h in enumerate(('O que foi consultado','Fonte','Link'),1): x=wf.cell(1,c,h); x.fill=head; x.font=bold
    for r,l in enumerate(m['FONTES'],2):
        for c,v in enumerate(l,1): wf.cell(r,c,v)
    for i,t in enumerate(m.get('NOTAS',[])): wf.cell(len(m['FONTES'])+3+i,1,t)
    for c,w in zip('ABC',(52,26,70)): wf.column_dimensions[c].width=w
    wb.save(arq)
def gerar(arq,saida='.'):
    m=runpy.run_path(arq); os.makedirs(saida,exist_ok=True); T=[total(m,i) for i in range(3)]
    J=dict(grupos=[dict(nome=g,itens=[dict(n=it[0],d=it[1],q=it[2],u=it[3],b=it[7],v=[[r10(it[2]*it[4+k][i]) for k in range(3)] for i in range(3)]) for it in LL]) for g,LL in m['G']],fontes=m['FONTES'],niveis=[{k:v for k,v in t.items() if k!='grupos'} for t in T])
    json.dump(J,open(f'{saida}/orc.json','w',encoding='utf-8'),ensure_ascii=False); xlsx(m,f"{saida}/{m['NOME']}.xlsx"); return J,T
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    J,T=gerar(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else '.')
    for t in T: print(f"{t['nome']:10s} obra {t['obra']:>8,} material {t['material']:>8,} móveis {t['moveis']:>8,} reserva {t['res']:>7,} TOTAL {t['total']:>9,}".replace(',','.'))
    print('\nPadrão médio por grupo:'); [print(f"  {g:42s}"+''.join(f'{x:>10,}'.replace(',','.') for x in a+[sum(a)])) for g,a in T[1]['grupos']]
