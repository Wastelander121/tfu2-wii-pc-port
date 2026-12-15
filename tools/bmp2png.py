import sys,struct,zlib
d=open(sys.argv[1],'rb').read()
off=struct.unpack_from('<I',d,10)[0]; w,h=struct.unpack_from('<ii',d,18); bp=struct.unpack_from('<H',d,28)[0]//8
stride=(w*bp+3)&~3; rows=[]
for y in range(abs(h)):
    sy=(abs(h)-1-y) if h>0 else y; r=d[off+sy*stride:off+sy*stride+w*bp]
    rows.append(b'\0'+b''.join(bytes((r[i+2],r[i+1],r[i])) for i in range(0,w*bp,bp)))
def ch(t,b): return struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
open(sys.argv[2],'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,abs(h),8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(rows)))+ch(b'IEND',b''))
