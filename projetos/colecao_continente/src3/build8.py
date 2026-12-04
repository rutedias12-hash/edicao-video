import sys, os, json, subprocess, re, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edl8 import EDL, VO, SUBS, LAB, TITLES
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
        ins+=['-ss',f'{rt:.3f}','-t',f'{d+0.2:.3f}','-i',SRC%rc]
        st=k*0.55
        fc.append(f'[{k}:v]setpts=PTS-STARTPTS+{st}/TB,scale={W//2}:{H//2},fps={FPS}[r{k}]')
        x,y=pos[k]; fc.append(f"[{last}][r{k}]overlay={x}:{y}:enable='gte(t,{st})':eof_action=pass[o{k}]"); last=f'o{k}'
    run(['ffmpeg','-v','error','-y',*ins,'-ss',f'{a:.3f}','-t',f'{d+0.2:.3f}','-i',SRC%c,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-map',f'{len(res)}:a','-af',af,
         '-c:v','libx264','-preset','veryfast','-crf','18','-frames:v',str(round(d*FPS)),'-c:a','pcm_s16le','-ac','2','-t',f'{d:.5f}',p])
def mktrip(c,a,d,res,af,p):
    bh=H//3; n=len(res); ins=[]
    fc=[f'[{n}:v]setpts=PTS-STARTPTS,scale={W}:{H},fps={FPS}[bg]']; last='bg'
    for k,(rc,rt,cy) in enumerate(res):
        ins+=['-ss',f'{rt:.3f}','-t',f'{d+0.2:.3f}','-i',SRC%rc]
        st=0.9+k*0.45; dur=0.22; y0=int((H-bh)*cy)
        fc.append(f'[{k}:v]setpts=PTS-STARTPTS+{st}/TB,scale={W}:{H},fps={FPS},crop={W}:{bh}:0:{y0}[r{k}]')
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
    add(t0,t1,im,W//2,YSUB,'ma')
for c,a,b,txt in SUBS: sub(T(c,a),T(c,b),txt)
for (c,a,b,t0),v in zip(vo,VO): sub(t0,t0+(b-a)-0.02,v[5])
# nomes dos artigos (rótulos pequenos em maiúsculas, ao centro)
fR=font('Montserrat-SemiBold.ttf',30)
def bgcol(t,x,y,w,h):
    fr=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',B+'/base.mov','-frames:v','1','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(fr,np.uint8).reshape(H,W)[y:y+h,x:x+w].mean()
for c,src,txt in LAB:
    t0=(T(c,src) if src is not None else next(v[3] for v in vo if v[0]==c))+0.1; g=bgcol(t0+0.4,70*K,350*K,int(500*K),int(50*K))
    col=(0x6F,0x17,0x2B,255) if g>140 else (0xE8,0xD8,0xC5,255)
    add(t0,t0+2.2,text_img(txt,fR,col,0.04),70*K,350*K)
# títulos das receitas: máquina de escrever, em cima à esquerda
fT=font('Montserrat-SemiBold.ttf',64); CPS=20
TEC=[]
CHAMP=(0xE8,0xD8,0xC5,255)
def titulo(txt,t0,t1):
    x=60*K+10*K; y=260*K
    fr=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0+0.8:.2f}','-i',B+'/base.mov','-frames:v','1','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    g=np.frombuffer(fr,np.uint8).reshape(H,W)[y:y+int(90*K),x:x+int(600*K)].mean()
    BURG=(0x6F,0x17,0x2B,255) if g>140 else CHAMP
    print('titulo',txt,'fundo',round(g),'cor','burgundy' if g>140 else 'champagne')
    full=text_img(txt,fT,BURG,-0.06)
    hh=full.height
    for k in range(1,len(txt)+1):
        part=txt[:k]
        im=text_img(part,fT,BURG,-0.06) if part.strip() else None
        a=t0+(k-1)/CPS; b=t0+k/CPS if k<len(txt) else t1
        cur=Image.new('RGBA',(max(3*K,int(0.08*fT.size)),int(fT.size*0.95)),BURG)
        cw=(im.width if im else 0)+int(8*K)
        lay=Image.new('RGBA',(cw+cur.width+K,int(fT.size*1.1)),(0,0,0,0))
        if im: lay.alpha_composite(im,(0,lay.height-im.height-int(fT.size*0.12)))
        if k<len(txt): lay.alpha_composite(cur,(cw,int(fT.size*0.08)))
        L.append((a,b if k<len(txt) else a+0.0001,lay,x,y))
    te=t0+len(txt)/CPS
    TEC.append((t0,te))
    # cursor a piscar 2 vezes, depois só o texto
    im=text_img(txt,fT,BURG,-0.06); cw=im.width+int(8*K)
    for j in range(4):
        lay=Image.new('RGBA',(cw+int(0.08*fT.size)+K,int(fT.size*1.1)),(0,0,0,0))
        lay.alpha_composite(im,(0,lay.height-im.height-int(fT.size*0.12)))
        if j%2==0: lay.alpha_composite(Image.new('RGBA',(max(3*K,int(0.08*fT.size)),int(fT.size*0.95)),BURG),(cw,int(fT.size*0.08)))
        if te+j*0.4<t1: L.append((te+j*0.4,min(t1,te+(j+1)*0.4),lay,x,y))
    lay=Image.new('RGBA',(cw+int(0.08*fT.size)+K,int(fT.size*1.1)),(0,0,0,0)); lay.alpha_composite(im,(0,lay.height-im.height-int(fT.size*0.12)))
    L.append((te+1.6,t1,lay,x,y))
for txt,c1,c2 in TITLES: titulo(txt,first(c1),last(c2))
# ---------- 3. render ----------
L.sort(key=lambda z:z[0])
dec=subprocess.Popen(['ffmpeg','-v','error','-i',B+'/base.mov','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-c:v','libx264','-preset','medium','-crf','23' if K==1 else '16','-pix_fmt','yuv420p',B+'/v.mp4'],stdin=subprocess.PIPE)
cache={}; n=0
while True:
    raw=dec.stdout.read(W*H*3)
    if len(raw)<W*H*3: break
    t=(n+0.5)/FPS; n+=1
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
fc.append(''.join(mix)+f'amix=inputs={len(mix)}:normalize=0:duration=first[m]')
run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','0:v','-map','[m]','-c:v','copy','-c:a','pcm_s16le',B+'/mix.mov'])
# volume a -14 LUFS (só ganho)
o=subprocess.run(['ffmpeg','-i',B+'/mix.mov','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]); g=-14-I
run(['ffmpeg','-v','error','-y','-i',B+'/mix.mov','-af',f'volume={g:.2f}dB,alimiter=limit=0.97:level=false','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT])
print('dur',round(DUR,2),'LUFS antes',I,'ganho',round(g,1))
