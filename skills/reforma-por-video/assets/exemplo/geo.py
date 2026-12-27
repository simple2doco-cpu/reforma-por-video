"""Geometria do exemplo, em metros. Ângulos das paredes tortas viram funções x(y)."""
"""Geometria do apartamento em metros. x cresce para a direita, y para cima (lado da área externa)."""
from shapely.geometry import Polygon, box, LineString, Point
from shapely.ops import unary_union
from shapely import affinity

def P(*p): return Polygon(p)
def B(x0,y0,x1,y1): return box(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))

# paredes inclinadas (o terreno abre em leque)
xL=lambda y: 2.928+0.0842*y            # face interna da parede direita da sala
xQ=lambda y: 5.958+0.183*y             # face interna da parede externa direita (quarto 2 / banho)
xT=lambda y: 6.72+0.1534*(y-4.17)      # face interna da parede direita da área externa
yN=lambda x: 7.12+0.037*(x-2.34)       # face interna do muro de fundo da área externa

NY=4.0       # face interna da parede do fundo (sala, janelão, quarto 2)
SY=-3.22     # face interna da parede da frente
WX=-3.07     # face interna da parede esquerda
eN=.17; eS=.15; eW=.18; eE=.183

outer=P((WX-eW,SY-eS),(3.07,SY-eS),(3.07,-.80),(4.05,-.82),(xQ(-.82)+eE,-.82),(xQ(NY+eN)+eE,NY+eN),(xT(4.17)+eE,4.17),(xT(7.30)+eE+.03,yN(xT(7.3))+.18),(2.19,yN(2.19)+.18),(2.19,NY+eN),(WX-eW,NY+eN))

sala=P((0,0),(xL(0),0),(xL(.78),.78),(xL(NY),NY),(0,NY))
hall=P((xL(0)-.01,0),(4.05,0),(4.05,.78),(xL(.78)-.01,.78))
q2=P((xL(.94)+.15,.94),(xQ(.94),.94),(xQ(NY),NY),(xL(NY)+.15,NY))
banho=P((4.18,-.67),(xQ(-.67),-.67),(xQ(.78),.78),(4.18,.78))
pil_nw=B(WX,3.82,WX+.18,NY)
janelao=B(WX,.10,-.27,NY).difference(pil_nw)
stub=B(0,-1.785,.62,-1.636); prumada=B(0,-1.636,.13,-1.49); pil_se=B(1.72,SY,1.87,-2.97)
coz_full=B(0,SY,1.87,-.17)
cozinha=coz_full.difference(unary_union([stub,prumada,pil_se]))
pil_sw=B(WX,SY,WX+.35,-2.98); pil_c=B(-.47,-.62,-.27,-.05)
q3=B(WX,SY,-.27,-.05).difference(unary_union([pil_sw,pil_c]))
corredor=unary_union([B(2.02,SY,2.94,-.17),B(2.93,-.65,4.05,-.17)])
caixa=P((xT(4.44)-.44,4.44),(xT(4.44)+.02,4.44),(xT(5.27)+.02,5.27),(xT(5.27)-.44,5.27))
terraco_full=P((2.34,4.17),(xT(4.17),4.17),(xT(7.30),yN(xT(7.30))),(2.34,yN(2.34)))
terraco=terraco_full.difference(caixa)

# muros baixos (guarda-corpo)
baixos=[B(2.94,SY-eS,3.07,-.65),P((2.94,-.80),(4.05,-.82),(4.05,-.65),(2.94,-.65)),B(2.19,4.17,2.34,yN(2.34)+.18)]

# vãos: nome -> retângulo
portas=dict(portao=B(2.08,SY-eS,2.88,SY),entrada=B(2.13,-.17,2.93,0),coz=B(.96,-.17,1.66,0),dupla=B(-.27,1.95,0,3.15),
  terraco=B(2.42,NY,3.12,NY+eN),q2=B(3.26,.78,3.96,.94),banho=B(4.05,.06,4.18,.66),q3=B(-.27,-2.55,0,-1.85),servico=B(.06,SY-eS,.86,SY))
janelas=dict(sala=B(.435,NY,1.885,NY+eN),janelao=B(-2.84,NY,-.40,NY+eN),q2=B(4.40,NY,5.65,NY+eN),banho=B(4.45,-.82,5.05,-.67),
  coz=B(1.87,-1.47,2.02,-.77),blocos=B(1.02,SY-eS,1.62,SY),cobogo=B(-2.50,SY-eS,-.55,SY),interna=B(-2.32,-.05,-.95,.10))

rooms=dict(sala=sala,hall=hall,q2=q2,banho=banho,janelao=janelao,cozinha=cozinha,q3=q3,corredor=corredor,terraco=terraco)
if __name__=='__main__':
    tot=0
    for k,v in rooms.items():
        print(f'{k:10s} {v.area:6.2f} m2'); tot+=v.area
    print('interno',round(sum(rooms[k].area for k in ('sala','hall','q2','banho','janelao','cozinha','q3')),2),'externo',round(corredor.area+terraco.area,2),'total',round(tot,2),'c/ paredes',round(outer.area,2))
