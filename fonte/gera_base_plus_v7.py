# Base Apple II Plus - v1 (CROQUI; STL so com --stl apos aprovacao). Duas metades com dovetails.
# Baseada em gera_base_v8.py (Apple IIe). Coordenadas: X esq->dir, Y frente->tras (traseira = topo do desenho), placa em X 0..PW, Y 0..PD
import sys, numpy as np, trimesh
from trimesh.creation import box, cylinder, extrude_polygon
from shapely.geometry import Polygon
PW, PD = 217.0, 365.0                 # escritos no desenho (linha a linha)
ANEL=8.4; LIP=6.0; FOLGA=0.4; FOLGA_X=0.25
H_ANEL=8.8; H_LIP=10.0; H_NERV=5.0; NERV=2.0
PAINEL_E=5.0; TRI_E=5.0; SOBRA_TRAS=2.0+PAINEL_E;   # face interna do painel continua a 2 mm da borda da placa
SOBRA_DUMMY=0; SAP=12.0
FURO_SAP=1.5                           # rosca soberba
ext=ANEL-2.0
X0,X1=-ext,PW+ext; W=X1-X0
YB=PD+SOBRA_TRAS; YF=-4.0              # furos BL/BR a ~5.5 mm da frente: base comeca 4 mm antes da borda da placa
YM=182.0                               # corte (meio)
# dovetails
BAND=30.0; ESP_FUNDO=3.0
N_DT=5; HW=28.0; NW=18.0; DEPTH=12.0; CL=0.25; GAP=0.2
parts=[];cuts=[]
def b(x0,y0,z0,x1,y1,z1,l=parts): l.append(box((x1-x0,y1-y0,z1-z0)).apply_translation(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)))
for xa,xb,la,lb in ((X0,2.0,X0,-FOLGA_X),(PW-2.0,X1,PW+FOLGA_X,X1)):
    b(xa,YF,0,xb,YB,H_ANEL); b(la,YF,H_ANEL,lb,YB,H_LIP)
b(X0,YF,0,X1,YF+ANEL,H_NERV)                                   # travessa frontal
b(X0,PD-2.0,0,X1,YB,H_ANEL); b(X0,PD+FOLGA,H_ANEL,X1,YB,H_LIP) # traseira
for x in (27,81,135,189): b(x-1,YF,0,x+1,PD,H_NERV)
for y in np.arange(YF+ANEL+25,PD-10,27): b(X0,y-1,0,X1,y+1,H_NERV)
b(X0,YM-BAND,0,X1,YM+BAND,ESP_FUNDO)   # faixa de fundo fechado 3 mm, 3 cm para cada lado do corte
# furos lidos do scan (X da borda esquerda, Y da borda frontal; mm)
furos=[('TL',19.0,359.1),('T2',69.0,354.0),('T3',116.5,354.3),('T4',164.1,354.5),('TR',210.4,359.9),
       ('C1',116.5,272.7),('C2',108.1,190.9),('BR',210.9,6.7),('BL',6.7,5.5)]
ys=[]
for n,x,y in furos:
    b(x-SAP/2,y-SAP/2,0,x+SAP/2,y+SAP/2,H_ANEL)
    c=cylinder(radius=FURO_SAP/2,height=H_ANEL+2,sections=32); c.apply_translation((x,y,H_ANEL/2)); cuts.append(c)
    if all(abs(y-q)>1.0 for q in ys): ys.append(y)
for y in ys:
    if abs(y-YM)>DEPTH+3: b(X0,y-1,0,X1,y+1,H_NERV)
# painel traseiro (igual ao IIe)
HP=80.0; TRI=HP-H_LIP            # painel com 100 mm de altura total; reforco a 45 graus
b(X0,YB-PAINEL_E,0,X1,YB,HP)
for xa in (X0,X1-TRI_E):
    tri=extrude_polygon(Polygon([(YB-PAINEL_E,H_LIP),(YB-PAINEL_E,HP),(YB-PAINEL_E-TRI,H_LIP)]),TRI_E)
    tri.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0])@trimesh.transformations.rotation_matrix(np.pi/2,[0,0,1]))
    tb=tri.bounds; tri.apply_translation((xa-tb[0][0],0,0)); parts.append(tri)
def corte_d(xc,zc,top,h,pas):
    bot=top-2*h*np.tan(np.radians(10))
    p=extrude_polygon(Polygon([(-h/2,top/2),(-h/2,-top/2),(h/2,-bot/2),(h/2,bot/2)]),20)
    p.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0])); p.apply_translation((xc,YB+5,zc)); cuts.append(p)
    for s_ in (-1,1):
        c=cylinder(radius=1.6,height=20,sections=32); c.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0])); c.apply_translation((xc,YB,zc+s_*pas/2)); cuts.append(c)
DZ=-1.0   # conectores subidos: furo de parafuso mais alto a 20 mm do topo do painel (z=80)
for g in range(3):
    x0=24.5+g*42
    corte_d(x0,46.0+DZ,41.6,11.0,47.04); corte_d(x0+17,62.0+DZ,19.6,11.0,25.0); corte_d(x0+17,30.0+DZ,19.6,11.0,25.0)
c=cylinder(radius=5.0,height=20,sections=64); c.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0])); c.apply_translation((X0+14,YB,46.0+DZ)); cuts.append(c)
# rasgo traseiro do desenho: 40 mm de largura, borda direita a 10 mm da borda direita da placa; altura 20 mm como no IIe
SLOT_W=40.0; SLOT_D=10.0
b(PW-SLOT_D-SLOT_W,YB-10,H_LIP,PW-SLOT_D,YB+5,H_LIP+20,cuts)
# ---- encaixes do meio (3 caudas de andorinha): R tem 2 dentes p/ frente (1,3), F tem 1 dente p/ tras (2)
ROOT=20.0; FL=12.0
cs=[X0+HW/2+i*(W-HW)/(N_DT-1) for i in range(N_DT)]
def dt(c,sgn,buf=0.0,depth=20.0):
    p=Polygon([(c-NW/2,YM-sgn*ROOT),(c+NW/2,YM-sgn*ROOT),(c+NW/2,YM+sgn*(depth-FL)),(c+HW/2,YM+sgn*depth),(c-HW/2,YM+sgn*depth),(c-NW/2,YM+sgn*(depth-FL))])
    return p.buffer(buf,join_style=2) if buf else p
def pr(p,z0,z1): m=extrude_polygon(p,z1-z0); m.apply_translation((0,0,z0)); return m
Rt=[dt(cs[i],-1) for i in (1,3)]; Ft=[dt(cs[2],+1)]
plates=[pr(p,0,H_NERV) for p in Rt+Ft]
RT=[pr(p,-5,200) for p in Rt]; FT=[pr(p,-5,200) for p in Ft]
RTc=[pr(dt(cs[i],-1,CL),-5,200) for i in (1,3)]; FTc=[pr(dt(cs[2],+1,CL),-5,200)]
# ---- juncao colada: R (traseira) tem faixa de fundo continua lateral a lateral + trilhos laterais; F (frontal) tem 2 pinos ligados as laterais
PIN_L=BAND; PIN_W=9.8; PIN_Z0=ESP_FUNDO+0.2; PIN_Z1=7.0; RAIL_W=6.0; BLK=30.0
U=lambda l:trimesh.boolean.union(l,engine='manifold')
M=U(parts+plates); M=trimesh.boolean.difference([M]+cuts,engine='manifold')
bigbox=lambda y0,y1: box((600,y1-y0,300)).apply_translation((0,(y0+y1)/2,100))
bx=lambda x0,y0,z0,x1,y1,z1: box((x1-x0,y1-y0,z1-z0)).apply_translation(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
xr=2.0                                            # trilho: encosta na parede lateral (que termina em x=2) e na faixa de fundo
rails=[(xr,xr+RAIL_W),(X1-xr-RAIL_W,X1-xr)]       # trilhos de R
pins=[(xr+RAIL_W+GAP,xr+RAIL_W+GAP+PIN_W),(X1-xr-RAIL_W-GAP-PIN_W,X1-xr-RAIL_W-GAP)]   # pinos de F (encostam no trilho c/ folga 0,2)
band=trimesh.boolean.difference([bx(X0,YM+GAP/2,0,X1,YM+PIN_L,ESP_FUNDO)]+FTc,engine='manifold')   # sem invadir o encaixe do dente de F
railR=[bx(a,YM+GAP/2,0,b_,YM+PIN_L,H_NERV) for a,b_ in rails]
pocket=[bx(a-CL,YM,ESP_FUNDO,b_+CL,YM+PIN_L+CL,PIN_Z1+CL) for a,b_ in pins]   # rebaixo nas nervuras de R onde o pino assenta
MR=trimesh.boolean.intersection([M,U([bigbox(YM+GAP/2,YB+50)]+RT)],engine='manifold'); MR=trimesh.boolean.difference([MR]+FTc,engine='manifold')
MR=U([MR,band]+railR); MR=trimesh.boolean.difference([MR]+pocket,engine='manifold')
MF=trimesh.boolean.intersection([M,U([bigbox(YF-50,YM-GAP/2)]+FT)],engine='manifold'); MF=trimesh.boolean.difference([MF]+RTc,engine='manifold')
blk=[bx(xr if i==0 else X1-xr-16.0,YM-BLK,0,(xr+16.0) if i==0 else X1-xr,YM-GAP/2,PIN_Z1) for i in (0,1)]
pn=[bx(a,YM-2,PIN_Z0,b_,YM+PIN_L-GAP,PIN_Z1) for a,b_ in pins]
MF=U([MF]+blk+pn)
for n,m in (('traseira',MR),('frontal',MF)):
    print(n,'bbox',m.bounds.round(1).tolist(),'wt',m.is_watertight,'corpos',len(m.split(only_watertight=False)))
if '--stl' in sys.argv:
    MR.export('base_appleIIplus_traseira_v7.stl'); MF.export('base_appleIIplus_frontal_v7.stl')
else:
    MR.export('/tmp/MR.stl'); MF.export('/tmp/MF.stl')
