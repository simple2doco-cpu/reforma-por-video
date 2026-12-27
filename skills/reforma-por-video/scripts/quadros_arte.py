"""Gera quadros abstratos próprios (a1 a a6) e uma tela de computador genérica em ./tex. Uso: python3 quadros_arte.py"""
import cairocffi as C, math, random, os
T=os.environ.get('CENA_TEX',os.path.join(os.getcwd(),'tex'))+'/'; os.makedirs(T,exist_ok=True)
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def cv(w,h,bg):
    s=C.ImageSurface(C.FORMAT_RGB24,w,h); c=C.Context(s); c.set_source_rgb(*rgb(bg)); c.paint(); return s,c
def blob(c,cx,cy,rx,ry,n,seed,col,a=1):
    r=random.Random(seed); P=[]
    for i in range(n): t=2*math.pi*i/n; k=r.uniform(.72,1.18); P.append((cx+rx*k*math.cos(t),cy+ry*k*math.sin(t)))
    c.new_path(); m=len(P); c.move_to((P[0][0]+P[-1][0])/2,(P[0][1]+P[-1][1])/2)
    for i in range(m):
        x0,y0=c.get_current_point(); x1,y1=P[i]; x2=(P[i][0]+P[(i+1)%m][0])/2; y2=(P[i][1]+P[(i+1)%m][1])/2
        c.curve_to(x0+2/3*(x1-x0),y0+2/3*(y1-y0),x2+2/3*(x1-x2),y2+2/3*(y1-y2),x2,y2)
    c.close_path(); c.set_source_rgba(*rgb(col),a); c.fill()
def speck(c,w,h,n,seed,col,a=.10):
    r=random.Random(seed); c.set_source_rgba(*rgb(col),a)
    for _ in range(n): c.arc(r.uniform(0,w),r.uniform(0,h),r.uniform(.5,1.8),0,7); c.fill()
# 1 duna: faixas de terra
s,c=cv(900,1200,'#efe6d8')
for i,(y,col) in enumerate(((430,'#d9b48f'),(600,'#c4805a'),(760,'#a65a3c'),(910,'#7c8a6c'),(1050,'#4b5a47'))):
    c.move_to(0,1200); c.line_to(0,y+30*math.sin(i)); c.curve_to(250,y-110+40*i%70,520,y+120,900,y-40+25*math.cos(i*2)); c.line_to(900,1200); c.close_path(); c.set_source_rgb(*rgb(col)); c.fill()
c.arc(610,270,105,0,7); c.set_source_rgb(*rgb('#c96f45')); c.fill(); speck(c,900,1200,9000,1,'#2a211a',.07); s.write_to_png(T+'a1.png')
# 2 formas orgânicas
s,c=cv(900,1200,'#f1eadf'); blob(c,360,430,270,300,7,3,'#8b9a7f'); blob(c,600,760,230,270,6,8,'#c9805c'); blob(c,330,900,150,130,6,5,'#2f2c28'); blob(c,650,330,100,110,6,12,'#dcbf96')
c.set_line_width(7); c.set_source_rgb(*rgb('#2f2c28')); c.move_to(140,1010); c.curve_to(330,560,520,980,760,190); c.stroke(); speck(c,900,1200,9000,2,'#2a211a',.06); s.write_to_png(T+'a2.png')
# 3 linhas de contorno
s,c=cv(1400,900,'#ece3d5'); 
for k in range(26):
    c.set_line_width(4.2); c.set_source_rgba(*rgb('#5b5348' if k%5 else '#b1623f'),.9); c.move_to(0,60+k*33)
    for x in range(0,1410,14): c.line_to(x,60+k*33+46*math.sin(x/170+k*.13)*math.exp(-((x-700)/520)**2)*(1+.6*math.sin(k*.37))+20*math.sin(x/90+k*.3))
    c.stroke()
speck(c,1400,900,9000,3,'#2a211a',.05); s.write_to_png(T+'a3.png')
# 4 arcos
s,c=cv(900,1200,'#f3ede3')
for i,col in enumerate(('#b4623f','#d8a27c','#e8cfae','#8b9a7f','#5d6b55')):
    c.set_line_width(62); c.set_source_rgb(*rgb(col)); c.arc(450,790,360-68*i,math.pi,2*math.pi); c.line_to(810-68*i,1010); c.move_to(90+68*i,790); c.line_to(90+68*i,1010); c.stroke()
speck(c,900,1200,9000,4,'#2a211a',.06); s.write_to_png(T+'a4.png')
# 5 folha em traço
s,c=cv(900,1200,'#e9e4d8'); c.set_source_rgb(*rgb('#4e5d46')); c.set_line_width(9); c.move_to(430,1090); c.curve_to(400,800,470,500,520,160); c.stroke()
for i in range(11):
    t=i/11; x=430+90*t; y=1010-820*t; L=250*math.sin(math.pi*(.18+.72*t))
    for sg in (1,-1):
        c.move_to(x,y); c.curve_to(x+sg*L*.4,y-70,x+sg*L*.9,y-90,x+sg*L,y-150); c.curve_to(x+sg*L*.75,y-20,x+sg*L*.35,y+15,x,y); c.fill()
speck(c,900,1200,9000,6,'#2a211a',.06); s.write_to_png(T+'a5.png')
# 6 grande horizontal para a sala
s,c=cv(1500,1000,'#efe8dc'); blob(c,430,560,360,290,8,21,'#d7b28b',.95); blob(c,980,470,330,300,7,27,'#8f9c82',.95); blob(c,760,700,260,180,6,31,'#b8633f',.95); blob(c,1180,260,110,105,7,2,'#2f2c28'); c.set_line_width(8); c.set_source_rgb(*rgb('#2f2c28')); c.move_to(120,820); c.curve_to(420,200,820,980,1390,560); c.stroke(); speck(c,1500,1000,14000,7,'#2a211a',.06); s.write_to_png(T+'a6.png')
# tela de computador: gráfico genérico
s,c=cv(1600,900,'#f4f3ef'); c.set_source_rgb(*rgb('#26302b')); c.rectangle(0,0,250,900); c.fill()
for k in range(7): c.set_source_rgba(1,1,1,.75 if k==1 else .28); c.rectangle(40,110+k*62,150-12*(k%3),14); c.fill()
for k,(x,col) in enumerate(((300,'#8b9a7f'),(725,'#c9805c'),(1150,'#d7b28b'))): c.set_source_rgb(1,1,1); c.rectangle(x,60,385,170); c.fill(); c.set_source_rgb(*rgb(col)); c.rectangle(x+30,95,120,18); c.fill(); c.set_source_rgb(*rgb('#2f2c28')); c.rectangle(x+30,140,200-30*k,34); c.fill()
c.set_source_rgb(1,1,1); c.rectangle(300,270,810,560); c.fill(); c.rectangle(1150,270,385,560); c.fill()
for k in range(12): h=120+230*abs(math.sin(k*.55+.6)); c.set_source_rgb(*rgb('#8b9a7f' if k%4 else '#c9805c')); c.rectangle(340+k*62,790-h,38,h); c.fill()
c.set_line_width(46); a=-1.57
for f,col in ((.42,'#8b9a7f'),(.27,'#c9805c'),(.19,'#d7b28b'),(.12,'#2f2c28')): c.set_source_rgb(*rgb(col)); c.arc(1342,500,110,a,a+f*6.283); c.stroke(); a+=f*6.283
s.write_to_png(T+'tela.png')
