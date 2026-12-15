import sys,struct,zlib
def c565(v): return ((v>>11&31)*255//31,(v>>5&63)*255//63,(v&31)*255//31)
def cmpr(d,w,h):
    px=[[(0,0,0)]*w for _ in range(h)]; o=0
    for ty in range(0,h,8):
        for tx in range(0,w,8):
            for sb in range(4):
                bx=tx+(sb&1)*4; by=ty+(sb>>1)*4
                a,b=struct.unpack_from('>HH',d,o); idx=struct.unpack_from('>I',d,o+4)[0]; o+=8
                ca,cb=c565(a),c565(b)
                if a>b: pal=[ca,cb,tuple((2*x+y)//3 for x,y in zip(ca,cb)),tuple((x+2*y)//3 for x,y in zip(ca,cb))]
                else: pal=[ca,cb,tuple((x+y)//2 for x,y in zip(ca,cb)),(0,0,0)]
                for i in range(16):
                    y,x=by+i//4,bx+i%4
                    if y<h and x<w: px[y][x]=pal[(idx>>(30-2*i))&3]
    return px,o
d=open(sys.argv[1],'rb').read(); w,h=struct.unpack('>II',d[:8])
col,n=cmpr(d[32:],w,h); alp,_=cmpr(d[32+n:],w,h) if len(d)-32>=2*n else (None,0)
rows=[]
for y in range(h):
    r=bytearray(b'\0')
    for x in range(w):
        c=col[y][x]; a=alp[y][x][1] if alp else 255
        bg=(60,60,60) if ((x//8+y//8)&1) else (90,90,90)
        r+=bytes(int(c[k]*a/255+bg[k]*(255-a)/255) for k in range(3))
    rows.append(bytes(r))
def ch(t,b): return struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
open(sys.argv[2],'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(rows)))+ch(b'IEND',b''))
print(w,h,'alpha plane' if alp else 'no alpha')
