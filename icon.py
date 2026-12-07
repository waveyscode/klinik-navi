import zlib,struct,sys,os
def png(path,N):
    Y=(255,229,0);O=(243,146,0);R=(215,20,26);W=(255,255,255)
    rows=[]
    for y in range(N):
        r=bytearray([0])
        for x in range(N):
            u,v=x/N,y/N
            t=min(1,max(0,(u*0.8+v*0.2-0.2)/0.8))
            c=tuple(int(Y[i]+(O[i]-Y[i])*t) for i in range(3))
            if 0.70<v<=0.80: c=R if int((x+y)/(N*0.06))%2==0 else Y
            if v>0.80: c=R
            # cross in red rounded square
            cx,cy=u-0.5,v-0.40
            if abs(cx)<0.25 and abs(cy)<0.25:
                k=0.06
                ax,ay=abs(cx)-(0.25-k),abs(cy)-(0.25-k)
                if not(ax>0 and ay>0 and ax*ax+ay*ay>k*k): c=R
                if (abs(cx)<0.055 and abs(cy)<0.17) or (abs(cy)<0.055 and abs(cx)<0.17): c=W
            r+=bytes(c)
        rows.append(bytes(r))
    raw=b''.join(rows)
    def ch(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',N,N,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b''))
d=sys.argv[1]
for n,f in [(180,'apple-touch-icon.png'),(192,'icon-192.png'),(512,'icon-512.png')]: png(os.path.join(d,f),n)
