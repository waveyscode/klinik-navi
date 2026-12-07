import zlib,struct,sys,os
# Entwurf E: roter Navi-Pfeil nach oben, kleines rotes Kreuz darunter, weisser Hintergrund
ARROW=[(50,10),(75,62),(50,51),(25,62)]
RECTS=[(46,66,54,88),(39,73,61,81)]
def inpoly(x,y,p):
    c=False
    j=len(p)-1
    for i in range(len(p)):
        xi,yi=p[i];xj,yj=p[j]
        if (yi>y)!=(yj>y) and x<(xj-xi)*(y-yi)/(yj-yi)+xi: c=not c
        j=i
    return c
def inside(x,y):
    if inpoly(x,y,ARROW): return True
    for a,b,c,d in RECTS:
        if a<=x<=c and b<=y<=d: return True
    return False
def png(path,N):
    R=(215,20,26);W=(255,255,255)
    S=4
    rows=[]
    for y in range(N):
        r=bytearray([0])
        for x in range(N):
            k=0
            for sy in range(S):
                for sx in range(S):
                    if inside((x+(sx+.5)/S)*100/N,(y+(sy+.5)/S)*100/N): k+=1
            t=k/(S*S)
            r+=bytes(int(W[i]+(R[i]-W[i])*t) for i in range(3))
        rows.append(bytes(r))
    raw=b''.join(rows)
    def ch(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',N,N,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b''))
d=sys.argv[1]
for n,f in [(180,'apple-touch-icon.png'),(192,'icon-192.png'),(512,'icon-512.png')]: png(os.path.join(d,f),n)
