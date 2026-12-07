import numpy as np, trimesh, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
MR=trimesh.load('/tmp/MR.stl'); MF=trimesh.load('/tmp/MF.stl')
furos=[('TL',19.0,359.1),('T2',69.0,354.0),('T3',116.5,354.3),('T4',164.1,354.5),('TR',210.4,359.9),('C1',116.5,272.7),('C2',108.1,190.9),('BR',210.9,6.7),('BL',6.7,5.5)]
def add(ax,m,col,dy=0):
    v=m.vertices.copy(); v[:,1]+=dy; tr=v[m.faces]
    L=np.array([-.4,-.5,.8]); L/=np.linalg.norm(L)
    sh=np.clip(m.face_normals@L,0,1)*.65+.35
    c=np.array(matplotlib.colors.to_rgb(col))[None,:]*sh[:,None]
    ax.add_collection3d(Poly3DCollection(tr,facecolors=c,edgecolors='none'))
def setup(ax,el,az,dy=0,title=''):
    ax.set_xlim(-10,230); ax.set_ylim(-10+0,380+dy); ax.set_zlim(0,80); ax.set_box_aspect((240,390+dy,160) if False else (240,380+dy,70))
    ax.view_init(el,az); ax.set_title(title,fontsize=11); ax.set_axis_off()
fig=plt.figure(figsize=(18,12))
ax=fig.add_subplot(221,projection='3d'); add(ax,MR,'#4f8fd9'); add(ax,MF,'#e0a040'); setup(ax,30,-60,0,'Montada - vista traseira/esquerda (azul=metade traseira c/ painel, laranja=frontal)')
ax=fig.add_subplot(222,projection='3d'); add(ax,MR,'#4f8fd9',30); add(ax,MF,'#e0a040',-30); setup(ax,38,-125,60,'Explodida - faixa 3 cm/lado + 3 encaixes do meio + 2 pinos colados')
ax=fig.add_subplot(223); 
ax.set_aspect('equal')
for m,c in ((MR,'#4f8fd9'),(MF,'#e0a040')):
    tr=m.vertices[m.faces][:,:,:2]; top=m.face_normals[:,2]>0.9
    from matplotlib.collections import PolyCollection
    z=m.vertices[m.faces][:,:,2].mean(1)
    idx=np.argsort(z); ax.add_collection(PolyCollection(tr[idx],facecolors=[c]*len(idx),edgecolors='none',alpha=.55))
ax.add_patch(plt.Rectangle((0,0),217,365,fill=False,ec='k',lw=1.5,ls='--'))
for n,x,y in furos: ax.plot(x,y,'r+',ms=10); ax.annotate(f'{n} ({x},{y})',(x,y),xytext=(x+6,y+4),fontsize=7,color='r')
ax.axhline(182,color='g',lw=.8); ax.text(2,185,'corte Y=182',color='g',fontsize=8)
ax.set_xlim(-12,232); ax.set_ylim(-10,378); ax.set_title('Vista de cima: contorno da placa 217x365 (tracejado), furos (+) e corte',fontsize=11)
ax=fig.add_subplot(224); ax.set_aspect('equal')
from matplotlib.collections import PolyCollection
tr=MR.vertices[MR.faces]; sel=(MR.face_normals[:,1]>0.9)&(tr[:,:,1].min(1)>367)
P=tr[sel][:,:,[0,2]].copy(); P[:,:,0]*=-1
ax.add_collection(PolyCollection(P,facecolors='#4f8fd9',edgecolors='none'))
ax.add_patch(plt.Rectangle((-223.4,0),229.8,80,fill=False,ec='k'))
ax.set_xlim(-230,12); ax.set_ylim(-10,90); ax.set_title('Painel visto por tras: 80 mm de altura; furo de 10 mm a direita; rasgo 40x20 a esquerda',fontsize=11)
plt.tight_layout(); plt.savefig('croqui_base_appleIIplus_v7.png',dpi=110)
