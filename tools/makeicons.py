import sys,struct,zlib,math
exec(open(sys.argv[3]).read().split("d=open(sys.argv[1]")[0])   # c565 / cmpr from wit2png.py
d=open(sys.argv[1],'rb').read(); w,h=struct.unpack('>II',d[:8])
col,n=cmpr(d[32:],w,h); alp,_=cmpr(d[32+n:],w,h)
def px(x,y):
    x=min(max(x,0),w-1); y=min(max(y,0),h-1); c=col[y][x]; return (c[0],c[1],c[2],alp[y][x][1])
def bil(fx,fy):
    x0,y0=int(math.floor(fx)),int(math.floor(fy)); tx,ty=fx-x0,fy-y0
    p=[px(x0,y0),px(x0+1,y0),px(x0,y0+1),px(x0+1,y0+1)]
    return [p[0][k]*(1-tx)*(1-ty)+p[1][k]*tx*(1-ty)+p[2][k]*(1-tx)*ty+p[3][k]*tx*ty for k in range(4)]
icons={'a':(64.0,23.5),'b':(104.0,63.5),'x':(24.0,63.0),'y':(64.0,106.5)}   # Cross, Circle, Square, Triangle
R=17.0; N=94; prev=[]
for k,(cx,cy) in icons.items():
    out=bytearray()
    img=[]
    for y in range(N):
        row=[]
        for x in range(N):
            u=(x+0.5)/N*2-1; v=(y+0.5)/N*2-1; r=math.hypot(u,v)
            c=bil(cx+u*R-0.5,cy+v*R-0.5)
            edge=max(0.0,min(1.0,(1.0-r)*N/4))            # soft round edge, ~2 px
            a=c[3]*edge
            row.append((c[0],c[1],c[2],a)); out+=bytes((int(c[2]),int(c[1]),int(c[0]),int(a)))
        img.append(row)
    hdr=bytes([0,0,2,0,0,0,0,0,0,0,0,0,N&255,N>>8,N&255,N>>8,32,0x28])   # BGRA, top row first, 8 alpha bits
    open(f"{sys.argv[2]}/cus_button_{k}ps.tga",'wb').write(hdr+out)
    prev.append(img)
# preview strip on a mid-grey background
rows=[]
for y in range(N):
    r=bytearray(b'\0')
    for img in prev:
        for x in range(N):
            c=img[y][x]; a=c[3]/255; r+=bytes(int(c[k]*a+110*(1-a)) for k in range(3))
    rows.append(bytes(r))
def ch(t,b): return struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
open(sys.argv[4],'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',N*4,N,8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(rows)))+ch(b'IEND',b''))
print('written')
