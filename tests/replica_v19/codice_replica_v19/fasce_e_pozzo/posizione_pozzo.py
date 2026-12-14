"""Dove cade il pozzo A di Osiride sulla linea GCF5-GCF6.
Mappa di Grassi (Osiris-Shaft-Line-1.jpg, Google Earth) georeferenziata su ESRI World Imagery z19 con 6 pozzi comuni.
Ancora: latitudine e longitudine dell'imbocco sud scritte nel modello 3D di Seyfzadeh; pozzo A = ancora + (1,814 E; 20,479 N)."""
import numpy as np, json
J=json.load(open('esri_z19.json')); mpp=J['m_per_px']
G=np.array([[732.5,297.5],[900.5,429.0],[1049.0,504.5],[1186.5,475.5],[737.5,627.5],[967.5,604.0]])   # mappa di Grassi, px
E=np.array([[1072.3,496.7],[1172.3,603.0],[1261.7,666.3],[1356.0,661.0],[1050.0,709.3],[1200.7,717.7]]) # ESRI, px
# similitudine (scala, rotazione, traslazione) ESRI -> Grassi ai minimi quadrati
def simil(src,dst):
    A=[];b=[]
    for (x,y),(u,v) in zip(src,dst): A+= [[x,-y,1,0],[y,x,0,1]]; b+=[u,v]
    p,res,_,_=np.linalg.lstsq(np.array(A),np.array(b),rcond=None); a,c,tx,ty=p
    f=lambda q: np.array([a*q[0]-c*q[1]+tx, c*q[0]+a*q[1]+ty])
    return f,np.hypot(a,c),np.degrees(np.arctan2(c,a))
f,s,rot=simil(E,G)
res=np.array([np.hypot(*(f(e)-g)) for e,g in zip(E,G)])
print('scala Grassi/ESRI %.4f -> %.3f px di Grassi per metro; rotazione %.2f gradi'%(s,s/mpp,rot))
print('scarti dei 6 pozzi (m): '+' '.join('%.1f'%(r/(s/mpp)) for r in res))
gcf5=np.array([183.1,291.0]); gcf6=np.array([1084.6,405.3])
L=np.hypot(*(gcf6-gcf5)); print('lunghezza GCF5-GCF6: %.1f px = %.1f m (attesi 148)'%(L,L/(s/mpp)))
u=(gcf6-gcf5)/L
anc_e=np.array(J['ancora_px'])
def P(pt_esri,nome):
    g=f(pt_esri); d=g-gcf5; al=d@u; pe=-d[0]*u[1]+d[1]*u[0]
    print(f'{nome:46s} mappa px ({g[0]:.0f},{g[1]:.0f})  P = {al/L*148:6.1f}   distanza dalla linea {pe/(s/mpp):+.1f} m (+ = a sud)')
    return al/L*148
P(anc_e,'ancora sud del modello (lat/lon)')
pA=P(anc_e+np.array([1.814,-20.479])/mpp,'pozzo A (ancora + 1,81 E, 20,48 N)')
P(anc_e+np.array([1.867,-28.161])/mpp,'pozzo B')
P(anc_e+np.array([4.764,-29.329])/mpp,'pozzo C')
# sensibilita: errore di georeferenziazione dell'ancora di 5 m in ogni direzione
for dx,dy,n in [(5,0,'ancora 5 m piu a est'),(-5,0,'ancora 5 m piu a ovest'),(0,5,'ancora 5 m piu a nord'),(0,-5,'ancora 5 m piu a sud')]:
    P(anc_e+np.array([1.814+dx,-(20.479+dy)])/mpp,'pozzo A, '+n)
# cosa c'e a P 116-128 sulla linea
for p in (116,122,128,131,137,143):
    g=gcf5+u*L*p/148; print(f'P {p}: mappa px ({g[0]:.0f},{g[1]:.0f})')
