from geo import *
def proposta():
    quadro(-.7,5.8,7.4,6.6); d=D(); d.poly(externo,'#fff')
    for n,g in ambientes.items(): d.poly(g,'#e9ecea' if n=='banho' else '#f1e4cf'); d.tiles(g,.6 if n=='banho' else .2,'#e2d0b4',step2=.6 if n=='banho' else 1.2)
    for v,a,b in vaos.values(): d.poly(v,'#f1e4cf')
    d.poly(paredes(externo,ambientes.values(),[v[0] for v in vaos.values()]),INK)
    for k,(v,a,b) in vaos.items():
        if a>0: d.win(v,k!='jbanho')
    d.door(.40,.15,(1,0),(0,1),.80); d.door(3.32,3.05,(0,-1),(1,0),.80,86); d.door(3.32,1.80,(0,-1),(1,0),.65,86)
    d.rect(.18,2.6,1.06,4.6,FAB,r=.08); d.circ(1.65,3.6,.35,PEDRA); d.rect(1.30,.15,3.20,.76,PEDRA); d.rect(2.05,.27,2.50,.65,AZ,r=.04); cama(d,4.75,5.02,1.58,1.98,180); vaso_lavatorio(d,4.10,.17)
    planta_verde(d,.45,4.80,.2); d.label(1.7,2.15,'Sala e cozinha','14,9 m²',halo='#f1e4cf'); d.label(4.0,2.45,'Quarto','7,6 m²',halo='#f1e4cf',sz=30); d.label(5.1,1.05,'Banho','4,5 m²',halo='#e9ecea',sz=30)
    d.dim((.15,-.35),(3.20,-.35),'3,05'); d.dim((-.35,.15),(-.35,5.05),'4,90',vert=True); d.escala(3.4,-.45); return d
if __name__=='__main__': open('proposta.svg','w',encoding='utf-8').write(proposta().svg('Planta proposta',bg='#ffffff'))
