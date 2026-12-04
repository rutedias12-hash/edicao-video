import sys, os, json, subprocess, re, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edl8 import EDL, VO, SUBS, CARDS, GRID, DCARD, COLE, FULL
R='/tmp/claude-0/coleccao'; B=R+'/build11'; os.makedirs(B+'/p',exist_ok=True)
OUT=sys.argv[1]
K=2 if os.environ.get('K')=='2' else 1
W,H=1080*K,1920*K; FPS=30
SRC=R+'/dl/IMG_%s.MOV'
def run(a): subprocess.run(a,check=True)
# ---------- 1. pedaços ----------
tl=[]; t=0; pieces=[]
def mkstop(frames,d,p):
    import tempfile
    td=tempfile.mkdtemp(dir=B); hold=d/len(frames); lst=''
    for k,(cc,tt,cx,cy) in enumerate(frames):
        f=f'{td}/{k:02d}.png'; cw=0.62; w=int(1080*cw)//2*2; h=int(w*16/9)//2*2
        x=max(0,min(1080-w,int(1080*cx-w/2))); y=max(0,min(1920-h,int(1920*cy-h/2)))
        run(['ffmpeg','-v','error','-y','-ss',f'{tt:.2f}','-i',SRC%cc,'-frames:v','1','-vf',f'scale=1080:1920,crop={w}:{h}:{x}:{y},scale={W}:{H}',f])
        lst+=f"file '{f}'\nduration {hold:.4f}\n"
    lst+=f"file '{f}'\n"; open(td+'/l.txt','w').write(lst)
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',td+'/l.txt','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-vf',f'fps={FPS},format=yuv420p','-t',f'{d:.5f}',
         '-c:v','libx264','-preset','veryfast','-crf','18','-frames:v',str(round(d*FPS)),'-c:a','pcm_s16le','-ac','2','-shortest',p])
def mkgrid(c,a,d,res,af,p):
    ins=[]; fc=[f'color=c=0xF2EFE6:s={W}x{H}:r={FPS}:d={d+0.2:.3f}[bg]']; last='bg'
    pos=[(0,0),(W//2,H//2),(W//2,0),(0,H//2)]
    for k,(rc,rt) in enumerate(res):
        ins+=['-ss',f'{rt:.3f}','-i',SRC%rc]
        st=k*0.55
        fc.append(f'[{k}:v]setpts=PTS-STARTPTS+{st}/TB,scale={W//2}:{H//2},fps={FPS}[r{k}]')
        x,y=pos[k]; fc.append(f"[{last}][r{k}]overlay={x}:{y}:enable='gte(t,{st})':eof_action=pass[o{k}]"); last=f'o{k}'
    run(['ffmpeg','-v','error','-y',*ins,'-ss',f'{a:.3f}','-t',f'{d+0.2:.3f}','-i',SRC%c,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-map',f'{len(res)}:a','-af',af,
         '-c:v','libx264','-preset','veryfast','-crf','18','-frames:v',str(round(d*FPS)),'-c:a','pcm_s16le','-ac','2','-t',f'{d:.5f}',p])
def mktrip(c,a,d,res,af,p):
    bh=H//3; n=len(res); ins=[]
    fc=[f'[{n}:v]setpts=PTS-STARTPTS,scale={W}:{H},fps={FPS}[bg]']; last='bg'
    for k,(rc,rt,cy) in enumerate(res):
        ins+=['-ss',f'{rt:.3f}','-i',SRC%rc]
        st=0.9+k*0.45; dur=0.22; y0=int((H-bh)*cy)
        fc.append(f'[{k}:v]trim=duration={d:.3f},setpts=PTS-STARTPTS+{st}/TB,scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration={d:.3f},crop={W}:{bh}:0:{y0}[r{k}]')
        sgn=-1 if k%2==0 else 1
        e=f"(1-pow(1-min(1\\,max(0\\,(t-{st})/{dur}))\\,3))"
        fc.append(f"[{last}][r{k}]overlay=x='{sgn}*{W}*(1-{e})':y={k*bh}:enable='gte(t,{st})':eof_action=pass[o{k}]"); last=f'o{k}'
    run(['ffmpeg','-v','error','-y',*ins,'-ss',f'{a:.3f}','-t',f'{d+0.2:.3f}','-i',SRC%c,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-map',f'{n}:a','-af',af,
         '-c:v','libx264','-preset','veryfast','-crf','18','-frames:v',str(round(d*FPS)),'-c:a','pcm_s16le','-ac','2','-t',f'{d:.5f}',p])
def mksplit(c,a,d,res,af,p):
    n=len(res); sd=d/n; parts=[]
    for k,(rc,rt) in enumerate(res):
        q=p+f'.s{k}.mov'; me=f'[0:v]setpts=PTS-STARTPTS,scale={W}:{H},fps={FPS},crop={W//2}:{H}[m]'; ro=f'[1:v]setpts=PTS-STARTPTS,scale={W}:{H},fps={FPS},crop={W//2}:{H}[r]'
        st='[m][r]hstack' if k%2==0 else '[r][m]hstack'
        run(['ffmpeg','-v','error','-y','-ss',f'{a+k*sd:.3f}','-t',f'{sd+0.1:.3f}','-i',SRC%c,'-ss',f'{rt:.3f}','-t',f'{sd+0.1:.3f}','-i',SRC%rc,
             '-filter_complex',f'{me};{ro};{st}[v]','-map','[v]','-an','-c:v','libx264','-preset','veryfast','-crf','18','-frames:v',str(round(sd*FPS)),q]); parts.append(q)
    open(p+'.l.txt','w').write(''.join(f"file '{q}'\n" for q in parts))
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',p+'.l.txt','-ss',f'{a:.3f}','-i',SRC%c,'-map','0:v','-map','1:a','-af',af,'-c:v','copy','-c:a','pcm_s16le','-ac','2','-t',f'{d:.5f}',p])
for i,e in enumerate(EDL):
    c,a,b,au=e[:4]; S=e[4] if len(e)>4 else 1.0; o=e[5] if len(e)>5 else {}
    nf=max(1,round((b-a)/S*FPS)); d=nf/FPS
    import hashlib; p=f"{B}/p/{hashlib.md5((repr(e)+('t2' if 'trip' in o else '')).encode()).hexdigest()[:12]}_{K}.mov"
    if not os.path.exists(p) or os.environ.get('REDO'):
        af=('volume=0,' if au=='mute' else '')+(f'atempo={S},' if S!=1 else '')+f'afade=t=in:d=0.012,afade=t=out:st={d-0.015:.3f}:d=0.015,aresample=48000,apad,atrim=0:{d:.5f}'
        if 'stop' in o: mkstop(o['stop'],d,p)
        elif 'split' in o: mksplit(c,a,d,o['split'],af,p)
        elif 'trip' in o: mktrip(c,a,d,o['trip'],af,p)
        elif 'grid' in o: mkgrid(c,a,d,o['grid'],af,p)
        else:
            vf=f'setpts=(PTS-STARTPTS)/{S},scale={W}:{H},fps={FPS}'
            if 'cu' in o:
                z,cy=o['cu']; zw,zh=int(W*z)//2*2,int(H*z)//2*2
                vf=f'setpts=(PTS-STARTPTS)/{S},scale={zw}:{zh},crop={W}:{H}:{(zw-W)//2}:{int((zh-H)*cy)},fps={FPS}'
            if 'zoom' in o:
                vf+=f",zoompan=z='1+{o['zoom']}*on/{nf}':d=1:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':s={W}x{H}:fps={FPS}"
            run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-i',SRC%c,'-t',f'{d*S+0.2:.3f}','-vf',vf,'-af',af,
             '-c:v','libx264','-preset','veryfast','-crf','16' if K==2 else '18','-frames:v',str(nf),'-c:a','pcm_s16le','-ac','2',p])
    pieces.append(p); tl.append((c,a,b,t,t+d,S)); t+=d
DUR=t
open(B+'/list.txt','w').write(''.join(f"file '{p}'\n" for p in pieces))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',B+'/list.txt','-c','copy',B+'/base.mov'])
json.dump(tl,open(B+'/timeline.json','w'),indent=0)
def T(clip,src,occ=0):
    "tempo no vídeo final de um segundo 'src' do clip"
    k=0
    for c,a,b,t0,t1,S in tl:
        if c==clip and a-0.05<=src<=b+0.05:
            if k==occ: return t0+(src-a)/S
            k+=1
    raise ValueError((clip,src))
def first(clip): return next(r[3] for r in tl if r[0]==clip)
def last(clip): return max(r[4] for r in tl if r[0]==clip)
# voz por cima
vo=[(c,a,b,tl[ix][3]+dl) for c,a,b,ix,dl,_ in VO]
# ---------- 2. textos ----------
F='/home/user/edicao-video/marca/fontes/'
def font(n,s): return ImageFont.truetype(F+n,int(s*K))
BURG=(0x6F,0x17,0x2B,255); WW=(0xF2,0xEF,0xE6,255)
def text_img(txt,fnt,fill,track=-0.035,shear=0.0):
    sz=fnt.size; asc,desc=fnt.getmetrics(); w=0; xs=[]
    for ch in txt: xs.append(w); w+=fnt.getlength(ch)+track*sz
    pad=int(sz*0.4); im=Image.new('RGBA',(int(w)+2*pad,asc+desc+pad),(0,0,0,0)); d=ImageDraw.Draw(im)
    for x,ch in zip(xs,txt): d.text((pad+x,pad//2),ch,font=fnt,fill=fill)
    if shear: im=im.transform(im.size,Image.AFFINE,(1,shear,-shear*im.height*0.6,0,1,0),resample=Image.BICUBIC)
    return im.crop(im.getbbox())
L=[]
def add(t0,t1,img,x,y,anchor='la'):
    if anchor=='ma': x-=img.width//2
    L.append((t0,t1,img,int(x),int(y)))
YSUB=int(1000*K)
fL=font('Montserrat-Medium.ttf',42)
def sub(t0,t1,txt):
    im=text_img(txt,fL,WW,-0.035,shear=0.2)
    if im.width>0.86*W:
        w=txt.split(); best=min(range(1,len(w)),key=lambda k:abs(len(' '.join(w[:k]))-len(' '.join(w[k:]))))
        p1,p2=' '.join(w[:best]),' '.join(w[best:]); tm=t0+(t1-t0)*len(p1)/(len(p1)+len(p2))
        sub(t0,tm,p1); sub(tm,t1,p2); return
    add(t0,t1,im,W//2,ysub(t0,t1),'ma')
# cartões Cuisinart (como no story 2): nome da receita + cartão ao centro quando ela apresenta a forma
CD='/mnt/project-files/colecao-continente-story/cartoes-cuisinart/'
ORDER=['bolo_ingles','desmontavel','retangular','bundt','quadrados','redondos']
def csz(n,w): im=Image.open(CD+n+'.png').convert('RGBA'); return im.resize((int(w*K),int(im.height*w*K/im.width)),Image.LANCZOS)
ONE={n:csz(n,240) for n in ORDER}; SMALL={n:csz(n,200) for n in ORDER}
ESP=(0x49,0x3A,0x33,255); CHAMP=(0xE8,0xD8,0xC5,255)
fRec=font('Montserrat-SemiBold.ttf',58)
def lum(c):
    c=np.asarray(c,dtype=float)/255; c=np.where(c<=0.03928,c/12.92,((c+0.055)/1.055)**2.4); return c@[0.2126,0.7152,0.0722]
def cr(a,b): return (max(a,b)+0.05)/(min(a,b)+0.05)
def frame_rgb(t):
    fr=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',B+'/base.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(fr,np.uint8).reshape(H,W,3)
CLK=[]; BLK=[]
def worst(col,reg):
    Lm=lum(reg.reshape(-1,3)); c=lum(col[:3]); return min(cr(c,np.percentile(Lm,q)) for q in (15,50,85))
def pick(reg,dark_first=False):
    cands=[BURG,ESP,WW] if dark_first else [WW,ESP]
    return max(cands,key=lambda c:worst(c,reg)+(0.3 if dark_first and c==BURG else 0))
def hcol(reg):
    Lm=lum(reg.reshape(-1,3)); m=np.percentile(Lm,50)
    if cr(lum(BURG[:3]),m)>=3: return BURG
    if cr(lum(CHAMP[:3]),m)>=2.2: return CHAMP
    return max([WW,ESP],key=lambda c:cr(lum(c[:3]),m))
def bloco(t0,t1,n,txt):
    c=ONE[n] if n else Image.new('RGBA',(1,1),(0,0,0,0)); nm=text_img(txt,fRec,WW,0.03)
    th=int(46*K); gap=int(28*K) if n else 0; top=int((1560 if not n else 1490)*K)-(th+gap+c.height)
    reg=frame_rgb(t0+0.5)[top:top+th+int(8*K),W//2-nm.width//2:W//2+nm.width//2].reshape(-1,3); Lm=lum(reg)
    col=max([WW,ESP],key=lambda cc:min(cr(lum(cc[:3]),np.percentile(Lm,q)) for q in (15,50,85)))
    nm=text_img(txt,fRec,col,0.03)
    lay=Image.new('RGBA',(max(nm.width,c.width),th+gap+c.height),(0,0,0,0))
    lay.alpha_composite(nm,((lay.width-nm.width)//2,th-nm.height)); lay.alpha_composite(c,((lay.width-c.width)//2,th+gap))
    add(t0,t1,lay,W//2,top,'ma'); BLK.append((t0,t1,top+lay.height))
    if n: CLK.append(t0)
    print('cartão',txt,'cor','branco' if col==WW else 'espresso')
for cd in CARDS:
    c,src,n,txt=cd[:4]
    t0=(T(c,src) if src is not None else next(v[3] for v in vo if v[0]==c))+0.05
    bloco(t0,t0+(cd[4] if len(cd)>4 else DCARD),n,txt)
# fim: os 6 cartões entram um a um numa grelha 3x2 + caixa dos selos por cima
LOGO=Image.open('/mnt/project-files/colecao-continente-story/logo_continente_nome.png').convert('RGBA')
fP1=font('Montserrat-SemiBold.ttf',46); fP2=font('Montserrat-Black.ttf',104)
def promo(gy):
    l1=text_img('20 € EM COMPRAS',fP1,ESP,0.03); l2=text_img('= 1 SELO',fP2,BURG,0.0)
    pad=int(40*K); bw=max(l1.width,l2.width)+2*pad
    bh=pad+l1.height+int(24*K)+l2.height+pad
    box=Image.new('RGBA',(bw,bh),(0,0,0,0)); d=ImageDraw.Draw(box); d.rounded_rectangle((0,0,bw-1,bh-1),radius=int(30*K),fill=CHAMP)
    y=pad
    box.alpha_composite(l1,((bw-l1.width)//2,y)); y+=l1.height+int(24*K); box.alpha_composite(l2,((bw-l2.width)//2,y))
    return box
g0,g1=first(GRID[0])+0.25,first(GRID[1])
cw,chh=SMALL['bundt'].size; gp=int(18*K); gx=W//2-(3*cw+2*gp)//2
# sem imagens dos produtos: fica só a caixa dos selos, no terço inferior
bx=promo(0); by=int(1490*K)-bx.height; BLK.append((g0,g1,0))
add(g0,g1,bx,W//2,by,'ma'); CLK.append(g0)
TEC=[]
# 'coleção Continente' na voz: COLEÇÃO em máquina de escrever + nome CONTINENTE por baixo, em cima ao centro (como no story)
fCol=font('Montserrat-SemiBold.ttf',76); LWc=int(330*K); LGc=LOGO.resize((LWc,int(LOGO.height*LWc/LOGO.width)),Image.LANCZOS)
def tvo(clip,src): return next(t0+src-a for c,a,b,t0 in vo if c==clip and a-0.05<=src<=b+0.05)
COLY={'8898':1580,'8897':560}
for clip,src in COLE:
    t0=tvo(clip,src); T1='COLEÇÃO'; cps=14; te=t0+len(T1)/cps; t1=te+1.7
    if clip=='8897': t1=min(t1,39.0)
    f2=font('Montserrat-Black.ttf',96); l2=text_img('CONTINENTE',f2,BURG,-0.04)
    full=text_img(T1,fCol,WW,-0.03); yT=int(COLY.get(clip,1490)*K)-full.height-int(18*K)-l2.height
    reg=frame_rgb(t0+0.6)[yT:int(1490*K),W//2-l2.width//2:W//2+l2.width//2]
    col=hc=BURG; l2=text_img('CONTINENTE',f2,hc,-0.04)
    full=text_img(T1,fCol,col,-0.03); x0=W//2-full.width//2
    for k in range(1,len(T1)+1):
        part=text_img(T1[:k],fCol,col,-0.03); lay=Image.new('RGBA',(full.width+int(20*K),full.height+int(10*K)),(0,0,0,0))
        lay.alpha_composite(part,(0,lay.height-part.height-int(5*K)))
        if k<len(T1): lay.alpha_composite(Image.new('RGBA',(int(5*K),full.height),col),(part.width+int(6*K),int(5*K)))
        L.append((t0+(k-1)/cps,t0+k/cps if k<len(T1) else t1,lay,x0,yT))
    add(te,t1,l2,W//2,yT+full.height+int(18*K),'ma'); TEC.append((t0,te)); BLK.append((t0,t1,0))
    print('coleção',clip,round(t0,2))
def ysub(t0,t1):
    for a,b,yb in BLK:
        if a<t1 and b>t0: return yb+int(36*K)
    return YSUB
exec(open('/tmp/claude-0/coleccao/src3/caps.py').read())
# ---------- 3. render ----------
L.sort(key=lambda z:z[0])
dec=subprocess.Popen(['ffmpeg','-v','error','-i',B+'/base.mov','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-c:v','libx264','-preset','medium','-crf','23' if K==1 else '16','-pix_fmt','yuv420p',B+'/v.mp4'],stdin=subprocess.PIPE)
cache={}; n=0
LB.sort(key=lambda z:z[0]); cacheB={}
mdec=None
if LB:
    mi=[]; fcm=[f'color=black:s={W}x{H}:r={FPS}:d={DUR:.3f},format=gray[b0]']
    for j,(m0,p) in enumerate(MSK):
        mi+=['-itsoffset',f'{m0:.3f}','-i',p]; fcm.append(f'[{j}:v]scale={W}:{H},format=gray[m{j}];[b{j}][m{j}]overlay=eof_action=pass[b{j+1}]')
    mdec=subprocess.Popen(['ffmpeg','-v','error',*mi,'-filter_complex',';'.join(fcm),'-map',f'[b{len(MSK)}]','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
while True:
    raw=dec.stdout.read(W*H*3)
    if len(raw)<W*H*3: break
    t=(n+0.5)/FPS; n+=1
    mraw=mdec.stdout.read(W*H) if mdec else None
    actB=tuple(i for i,(a,b,_,_,_) in enumerate(LB) if a<=t<b)
    if actB and mraw and len(mraw)==W*H:
        if actB not in cacheB:
            cacheB.clear(); ov=Image.new('RGBA',(W,H),(0,0,0,0))
            for i in actB: _,_,im,x,y=LB[i]; ov.alpha_composite(im,(x,y))
            o=np.asarray(ov).astype(np.float32); cacheB[actB]=(o[...,:3],o[...,3:4]/255)
        rgb,al=cacheB[actB]; m=np.frombuffer(mraw,np.uint8).reshape(H,W,1).astype(np.float32)/255
        a2=al*(1-m); f=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
        raw=(f*(1-a2)+rgb*a2).astype(np.uint8).tobytes()
    act=tuple(i for i,(a,b,_,_,_) in enumerate(L) if a<=t<b)
    if act:
        if act not in cache:
            cache.clear(); ov=Image.new('RGBA',(W,H),(0,0,0,0))
            for i in act: _,_,im,x,y=L[i]; ov.alpha_composite(im,(x,y))
            o=np.asarray(ov).astype(np.float32); cache[act]=(o[...,:3],o[...,3:4]/255)
        rgb,al=cache[act]; f=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
        raw=(f*(1-al)+rgb*al).astype(np.uint8).tobytes()
    enc.stdin.write(raw)
enc.stdin.close(); enc.wait()
# ---------- 4. som: base + voz por cima + teclado ----------
ins=['-i',B+'/v.mp4','-i',B+'/base.mov']; NI=[2]; fc=['[1:a]aresample=48000[b]']; mix=['[b]']
for j,(c,a,b,t0) in enumerate(vo):
    ins+=['-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',SRC%c]; k=NI[0]; NI[0]+=1
    fc.append(f'[{k}:a]afade=t=in:d=0.012,afade=t=out:st={b-a-0.02:.3f}:d=0.02,aresample=48000,aformat=channel_layouts=stereo,adelay={int(t0*1000)}|{int(t0*1000)}[v{j}]'); mix.append(f'[v{j}]')
for j,(a,b) in enumerate(TEC):
    ins+=['-i','/home/user/edicao-video/marca/sons/teclado.wav']; k=NI[0]; NI[0]+=1
    fc.append(f'[{k}:a]atrim=0:{b-a:.3f},afade=t=out:st={b-a-0.05:.3f}:d=0.05,volume=0.35,aresample=48000,aformat=channel_layouts=stereo,adelay={int(a*1000)}|{int(a*1000)}[k{j}]'); mix.append(f'[k{j}]')
for j,a in enumerate(CLK):
    ins+=['-i','/home/user/edicao-video/marca/sons/clique.wav']; k=NI[0]; NI[0]+=1
    fc.append(f'[{k}:a]volume=-8dB,aresample=48000,aformat=channel_layouts=stereo,adelay={int(a*1000)}|{int(a*1000)}[q{j}]'); mix.append(f'[q{j}]')
fc.append(''.join(mix)+f'amix=inputs={len(mix)}:normalize=0:duration=first[m]')
run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','0:v','-map','[m]','-c:v','copy','-c:a','pcm_s16le',B+'/mix.mov'])
# volume a -14 LUFS (só ganho)
o=subprocess.run(['ffmpeg','-i',B+'/mix.mov','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]); g=-14-I
# música por baixo: ~13 dB abaixo da voz (voz a -14 LUFS, música a -27 LUFS), a desaparecer no último 1,5 s
MUS='/mnt/project-files/Elifas Sonaru - Kitchen War.wav'
om=subprocess.run(['ffmpeg','-i',MUS,'-t',f'{DUR:.2f}','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
gm=-27-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',om)[-1])
run(['ffmpeg','-v','error','-y','-i',B+'/mix.mov','-i',MUS,'-filter_complex',
     f'[0:a]volume={g:.2f}dB[v];[1:a]atrim=0:{DUR:.3f},aresample=48000,volume={gm:.2f}dB,afade=t=out:st={DUR-1.5:.3f}:d=1.5[mu];[v][mu]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.97:level=false[a]',
     '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT])
print('musica ganho',round(gm,1))
print('dur',round(DUR,2),'LUFS antes',I,'ganho',round(g,1))
