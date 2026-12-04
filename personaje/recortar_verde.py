# Recorta las piezas de una hoja de ChatGPT con fondo verde #00FF00 (una pieza por PNG con transparencia).
# Uso: python3 recortar_verde.py hoja.png nombre [area_minima] [alto_de_fila]
#   → recortes/nombre_0.png, nombre_1.png… ordenadas por filas y de izquierda a derecha.
import sys, os, numpy as np, cv2
from PIL import Image
def key(path):
    a=np.array(Image.open(path).convert('RGB')).astype(np.float32)
    r,g,b=a[...,0],a[...,1],a[...,2];d=g-np.maximum(r,b)          # cuánto verde hay
    al=np.clip(1-(d-40)/60,0,1)                                    # verdor >100 = fondo
    sp=np.minimum(g,np.maximum(r,b)*1.02);a[...,1]=np.where(d>0,sp,g)  # quitar el verde de los bordes
    return a,al
def piezas(path,name,minarea=1500,row=250):
    a,al=key(path);m=(al>.5).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m,8);out=[]
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if ar>=minarea: out.append((x,y,w,h,i))
    out.sort(key=lambda o:(round(o[1]/row),o[0]));os.makedirs('recortes',exist_ok=True)
    for k,(x,y,w,h,i) in enumerate(out):
        p=6;x0,y0=max(0,x-p),max(0,y-p);x1,y1=min(a.shape[1],x+w+p),min(a.shape[0],y+h+p)
        msk=cv2.dilate((lab[y0:y1,x0:x1]==i).astype(np.uint8),np.ones((7,7),np.uint8))
        rgba=np.dstack([a[y0:y1,x0:x1].clip(0,255).astype(np.uint8),(al[y0:y1,x0:x1]*msk*255).astype(np.uint8)])
        Image.fromarray(rgba).save(f'recortes/{name}_{k}.png');print(name,k,'w',w,'h',h,'x',x,'y',y)
if __name__=='__main__':
    piezas(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1500,int(sys.argv[4]) if len(sys.argv)>4 else 250)
