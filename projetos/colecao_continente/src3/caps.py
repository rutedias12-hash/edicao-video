# legendas dinâmicas: palavra a palavra, em blocos de 1-3 palavras, posições variadas (atrás dela com recorte, laterais, frente)
import re as _re, glob as _glob
KEY={'250graus','granoladecocoelimão','antiaderentes','pfas','250','graus','20','€','selo','selos','coleção','continente','bundt','desmontável','muffins','bolo','inglês',
     'quadradinhos','granola','madalenas','hambúrgueres','torta','batata','frango','pão','utensílios','certos','curiosa','feito','gordura','clássicos','laranja','jeito','trabalho'}
def norm(w): return _re.sub(r'[^\wà-ü€]','',w.lower())
_TW={}; _TT={}
def twords(c):
    if c not in _TW:
        d=json.load(open(f'/tmp/claude-0/coleccao/edit/transcripts/IMG_{c}.json')); ww=[w for w in d['words'] if w.get('type','word')=='word']
        _TW[c]=[(w['start'],w['end']) for w in ww]; _TT[c]=[w['text'] for w in ww]
    return _TW[c]
def timed(c,a,b,txt,tmap):
    # cada palavra da legenda aparece quando é dita: alinha pelo texto com a transcrição (janela um pouco mais larga)
    toks=txt.split(); cand=[(s_,e_,norm(w)) for (s_,e_),w in zip(twords(c),_TT[c]) if a-0.6<=s_<b+0.05]
    st=[None]*len(toks); k=0
    for i_,x in enumerate(toks):
        for j_ in range(k,len(cand)):
            if cand[j_][2]==norm(x): st[i_]=max(a,cand[j_][0]) if cand[j_][0]>=a-0.05 else None; k=j_+1; break
    # palavras sem par: interpolar entre vizinhos
    for i_ in range(len(toks)):
        if st[i_] is None:
            p=max([q for q in range(i_) if st[q] is not None],default=None); n_=min([q for q in range(i_+1,len(toks)) if st[q] is not None],default=None)
            lo=st[p] if p is not None else a; hi=st[n_] if n_ is not None else b-0.1
            st[i_]=max(a,lo+(hi-lo)*0.5) if p is not None else a
    st=[max(x,st[q-1]+0.04) if q else x for q,x in enumerate(st)]
    return [(tmap(s_),x) for s_,x in zip(st,toks)], tmap(b)
# máscara (recorte dela) por intervalos
MSK=[]
for p in sorted(_glob.glob('/tmp/claude-0/coleccao/seg/m_*.mp4')):
    t0=float(p.split('m_')[1][:-4].replace('_','.')); MSK.append((t0,p))
def masked(t0,t1): return any(m0<=t0 and t0+0.5<=m0+dur for m0,dur in MSKD)
def mend(t0): return next(m0+dur for m0,dur in MSKD if m0<=t0<=m0+dur)
MSKD=[(m0,float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)) for m0,p in MSK]
fBig=font('Montserrat-Black.ttf',150); fSide=font('Montserrat-SemiBold.ttf',96); fSideK=font('Montserrat-Black.ttf',116)
fFr=font('Montserrat-SemiBold.ttf',84); fFrK=font('Montserrat-Black.ttf',96)
SAFE_T,SAFE_B,SAFE_L,SAFE_R=int(230*K),int(1490*K),int(70*K),int(950*K)
def worst(col,reg):
    Lm=lum(reg.reshape(-1,3)); c=lum(col[:3]); return min(cr(c,np.percentile(Lm,q)) for q in (15,50,85))
def pick(reg,dark_first=False):
    if FC[0] and not dark_first: return FC[0]
    if not dark_first:
        m=np.percentile(lum(reg.reshape(-1,3)),50); return max([WW,ESP],key=lambda c:cr(lum(c[:3]),m))
    cands=[BURG,ESP,WW]
    return max(cands,key=lambda c:worst(c,reg)+(0.3 if dark_first and c==BURG else 0))
def hcol(reg):
    if FC[0]: return FC[0]
    Lm=lum(reg.reshape(-1,3)); m=np.percentile(Lm,50)
    if cr(lum(BURG[:3]),m)>=3: return BURG
    if cr(lum(CHAMP[:3]),m)>=2.2: return CHAMP
    return max([WW,ESP],key=lambda c:cr(lum(c[:3]),m))
LB=[]; USED=set()
OVR={(10,16,'em compras'):ESP,(12,14.5,'continente'):CHAMP,(7,9.5,'tenho-vos'):CHAMP,(7,9.5,'que esta'):CHAMP,(36,39,'também da'):CHAMP,(13,17,'selo'):CHAMP}  # cores pedidas pela Rute (taupe = Espresso, creme = Champagne)
GW=(g0,g1); FC=[None]
MAN={'cada 20':dict(al='l',y=800),'em compras':dict(al='l',y=800),'vocês recebem':dict(apron=1),'madalenas de laranja':dict(al='c',y=1420),'vamos utilizar':dict(al='c',y=1620),'não têm pfas':dict(al='c',y=1615),'bolo inglês':dict(al='c',y=1520),'artigos da':dict(al='l',y=560),'continente':dict(al='c',y=800),'feito':dict(al='c',y=880),'selo':dict(al='c',y=870,size=2.3),'que depois podem':dict(apron=1),'usar para':dict(apron=1),
     'obter esta':dict(apron=1),'torta de batata':dict(al='c',y=1440),'granola de coco e limão':dict(al='c',y=420,col='burg'),'hambúrgueres':dict(al='c',y=1440),'também da':dict(al='l',y=820),'e aguentam':dict(al='l',y=260),'uma temperatura':dict(al='l',y=260),'temperatura':dict(al='l',y=260),'máxima':dict(al='l',y=260),
     'para esta receita':dict(al='c',y=1500,col='hl',burg='receita'),'250 graus':dict(al='c',y=1340,size=1.45)}
def man(words):
    tx=' '.join(words).lower().strip(',.?!')
    return next((v for k,v in MAN.items() if tx.startswith(k)),None)
def headtop(t):
    for m0,p in MSK:
        if m0<=t<=m0+dict(MSKD)[m0]:
            fr=subprocess.run(['ffmpeg','-v','error','-ss',f'{t-m0+0.1:.2f}','-i',p,'-frames:v','1','-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
            m=np.frombuffer(fr,np.uint8).reshape(H,W)[:,W//4:3*W//4]>128; rows=np.where(m.sum(1)>int(20*K))[0]
            return int(rows[0]) if len(rows) else None
    return None
def chunks(words):
    ws=[]
    for t,w in words:
        if ws and norm(ws[-1][1])=='250' and norm(w)=='graus': ws[-1]=(ws[-1][0],'250 graus')
        elif w=='granola' and len(words)==1: ws.append((t,'granola de coco e limão'))
        else: ws.append((t,w))
    out=[]; cur=[]
    for t,w in ws:
        if w in ('250 graus','granola de coco e limão'):
            if cur: out.append(cur); cur=[]
            out.append([(t,w)]); continue
        cur.append((t,w))
        if len(cur)>=3 or sum(len(x) for _,x in cur)>=16 or w[-1] in ',.?!': out.append(cur); cur=[]
    if cur:
        if out and len(cur)==1 and len(out[-1])<3: out[-1]+=cur
        else: out.append(cur)
    return out
def blocked(t0,t1): return any(a<t1 and b>t0 for a,b,_ in BLK)
LAYS=['side_l','front','side_r','front']; li=[0]
UNI=True
fU=font('Montserrat-Black.ttf',78); fUK=fU
def uw(w,col):
    # palavra com altura fixa (mesma linha de base para todas as palavras)
    asc,desc=fU.getmetrics(); tr=-0.03*fU.size; xs=[];x=0
    for c_ in w: xs.append(x); x+=fU.getlength(c_)+tr
    im=Image.new('RGBA',(int(x)+int(10*K),asc+desc),(0,0,0,0)); d=ImageDraw.Draw(im)
    for x_,c_ in zip(xs,w): d.text((x_,0),c_,font=fU,fill=col)
    bb=im.getbbox(); return im.crop((bb[0],0,bb[2],im.height)) if bb else im
def place_uni(ch,t1):
    # legendas simples e iguais: mesma letra, tamanho e sítio (centro do terço inferior), palavra a palavra
    t0=ch[0][0]; words=[w for _,w in ch]; iskey=[norm(w) in KEY for w in words]
    y=int((1150 if blocked(t0,t1) else 1320)*K)
    ims=[uw(w,WW) for w in words]
    sp=int(20*K); tw=sum(i.width for i in ims)+sp*(len(ims)-1); x0=W//2-tw//2; bh=max(i.height for i in ims)
    rr=np.concatenate([f_[y:y+bh,max(0,x0):min(W,x0+tw)].reshape(-1,3) for f_ in (frame_rgb(min(t0+0.1,DUR-0.05)),frame_rgb(min((t0+t1)/2,DUR-0.05)))])
    Lr=lum(rr); col=max([WW,ESP],key=lambda c:min(cr(lum(c[:3]),np.percentile(Lr,q)) for q in (20,50,80)))
    ims=[uw(w,col) for w in words]; x=x0
    for (t,_),im in zip(ch,ims): L.append((t,t1,im,int(x),int(y+bh-im.height))); x+=im.width+sp
    return 'uni '+('branco' if col==WW else 'castanho')
def place(ch,t1):
    if UNI: return place_uni(ch,t1)
    t0=ch[0][0]; words=[w for _,w in ch]; iskey=[norm(w) in KEY for w in words]
    fr=frame_rgb(min(t0+0.15,DUR-0.05))
    hy=headtop(t0) if not man(words) and masked(t0,t1) and any(iskey) and mend(t0) not in USED else None
    if man(words): lay='man'
    elif hy is not None and hy-SAFE_T>=int(120*K): lay='behind'; t1=min(t1,mend(t0)); USED.add(mend(t0))
    elif man(words): lay='man'
    elif words==['250 graus']: lay='front'
    elif GW[0]<=t0<GW[1]: lay='top'
    else:
        lay=LAYS[li[0]%4]
        if lay=='front' and blocked(t0,t1): lay='side_l' if li[0]%8<4 else 'side_r'
        # leitura primeiro: se o sítio previsto tem pouco contraste, vai para o sítio com melhor contraste
        fr2=frame_rgb(min((t0+t1)/2,DUR-0.05)); hh=int(110*K*len(words))
        R={'side_l':(int(640*K),int(640*K)+hh,SAFE_L,int(W*0.5)),'side_r':(int(640*K),int(640*K)+hh,int(W*0.5),SAFE_R),
           'front':(int(1180*K),int(1280*K),int(W*0.2),int(W*0.8)),'top':(int(300*K),int(400*K),int(W*0.2),int(W*0.8))}
        cands=['side_l','side_r']+([] if blocked(t0,t1) else ['front'])+([] if masked(t0,t1) else ['top'])
        def sc(k):
            y0_,y1_,x0_,x1_=R[k]; return min(max(worst(c,f_[y0_:y1_,x0_:x1_]) for c in (WW,ESP)) for f_ in (fr,fr2))
        S_={k:sc(k) for k in cands}
        if lay not in S_ or S_[lay]<1.8: lay='low'  # sem leitura no sítio previsto: centro do terço inferior
        print('   t',round(t0,2),'contraste',{k:round(v,1) for k,v in S_.items()},'->',lay)
    li[0]+=1
    FC[0]=next((cc for (a_,b_,w_),cc in OVR.items() if a_<=t0<b_ and ' '.join(words).lower().startswith(w_)),None)
    items=[]  # (img, x, y) por palavra
    if lay=='behind':
        f=fBig; up=[w.upper().strip(',.?!') for w in words]
        def fit(lines,f):
            while max(f.getlength(' '.join(l)) for l in lines)*0.96>SAFE_R-SAFE_L: f=ImageFont.truetype(f.path,int(f.size*0.93))
            return f
        lines=[up]; f=fit(lines,fBig)
        if f.size<int(120*K) and len(up)>1:
            k=min(range(1,len(up)),key=lambda k:abs(len(' '.join(up[:k]))-len(' '.join(up[k:])))); lines=[up[:k],up[k:]]; f=fit(lines,fBig)
        lh=int(f.size*0.86); hgt=lh*len(lines)
        # só o fundo da última linha passa por trás da cabeça (cerca de 1/4 da altura de uma linha)
        while hy+int(lh*0.25)-hgt<SAFE_T and f.size>int(90*K):
            f=ImageFont.truetype(f.path,int(f.size*0.9)); lh=int(f.size*0.86); hgt=lh*len(lines)
        y0=max(SAFE_T,hy+int(lh*0.25)-hgt); sp=int(f.size*0.22)
        reg=fr[y0:y0+hgt,W//6:5*W//6]; col=pick(reg,True)
        for li2,l in enumerate(lines):
            ims=[text_img(w,f,col,-0.065) for w in l]; tw=sum(i.width for i in ims)+sp*(len(ims)-1); x=W//2-tw//2; yb=y0+(li2+1)*lh
            for im in ims: items.append((im,x,yb-im.height)); x+=im.width+sp
    elif lay in ('side_l','side_r'):
        y=int(640*K); hh=int(110*K*len(words))
        rl=fr[y:y+hh,SAFE_L:int(W*0.45)]; rr=fr[y:y+hh,int(W*0.55):SAFE_R]
        sl=max(worst(c,rl) for c in (WW,ESP)); sr=max(worst(c,rr) for c in (WW,ESP))
        if max(sl,sr)>=1.3*min(sl,sr): lay='side_l' if sl>sr else 'side_r'
        x0=SAFE_L if lay=='side_l' else SAFE_R
        reg=fr[y:y+int(110*K*len(words)),(SAFE_L if lay=='side_l' else W//2):(W//2 if lay=='side_l' else SAFE_R)]
        col=pick(reg,False); hc=hcol(reg)
        for w,k in zip(words,iskey):
            im=text_img(w,fSideK if k else fSide,hc if k else col,-0.06)
            if im.width>SAFE_R-SAFE_L: im=im.resize((SAFE_R-SAFE_L,int(im.height*(SAFE_R-SAFE_L)/im.width)),Image.LANCZOS)
            items.append((im,x0 if lay=='side_l' else x0-im.width,y)); y+=int((128 if k else 104)*K)
    elif lay=='top':
        y=int(300*K); reg=fr[y:y+int(100*K),SAFE_L:SAFE_R]; col=pick(reg)
        ims=[text_img(w,fFrK if norm(w) in KEY else fFr,(hcol(reg) if norm(w) in KEY else col),-0.06) for w in words]; sp=int(18*K); tw=sum(i.width for i in ims)+sp*(len(ims)-1); x=W//2-tw//2
        for i in ims: items.append((i,x,y)); x+=i.width+sp
    elif lay=='man' and man(words).get('apron'):
        # palavra a palavra, uma de cada vez, centrada no avental vermelho, em creme
        fA=ImageFont.truetype(fFrK.path,int(96*K)); seq=[t for t,_ in ch]+[t1]; P=[]
        for tt in np.linspace(t0+0.05,max(t0+0.06,t1-0.1),4):
            f_=frame_rgb(min(tt,DUR-0.05)).astype(int); r,g,b=f_[...,0],f_[...,1],f_[...,2]
            m=(r>70)&(r<190)&(g<70)&(r>g*2.2)&(r>b*1.6); m[:int(450*K)]=False; m[int(1500*K):]=False
            ys,xs=np.nonzero(m)
            if len(xs)>3000: P.append((np.median(xs),np.percentile(ys,40)))
        cx,cy=(int(np.median([p[0] for p in P])),int(np.median([p[1] for p in P]))) if P else (W//2,int(1100*K))
        for i_,(t,w) in enumerate(ch):
            im=text_img(w,fA,CHAMP,-0.06); L.append((t,seq[i_+1],im,int(max(SAFE_L,min(SAFE_R-im.width,cx-im.width//2))),int(cy-im.height//2)))
        return 'apron'
    else:
        M=man(words) if lay=='man' else {}
        y=int((M.get('y') or ((1150 if blocked(t0,t1) else 1330) if lay=='low' else (1100 if blocked(t0,t1) else 1180)))*K); reg=fr[y:y+int(90*K),int(W*0.25):int(W*0.75)]; col=pick(reg,False); hc=hcol(reg)
        if M.get('col')=='hl': col=hc=BURG if cr(lum(BURG[:3]),np.percentile(lum(reg.reshape(-1,3)),50))>=cr(lum(CHAMP[:3]),np.percentile(lum(reg.reshape(-1,3)),50)) else CHAMP
        if M.get('burg'): iskey=[norm(w)==M['burg'] for w in words]; hc=BURG
        z=M.get('size',1); fa=ImageFont.truetype(fFr.path,int(fFr.size*z)); fb=ImageFont.truetype(fFrK.path,int(fFrK.size*z))
        ims=[text_img(w,fb if k else fa,hc if k else col,-0.06) for w,k in zip(words,iskey)]
        sp=int(18*K); tw=sum(i.width for i in ims)+sp*(len(ims)-1)
        if tw>SAFE_R-SAFE_L:
            sc=(SAFE_R-SAFE_L)/tw; ims=[i.resize((max(1,int(i.width*sc)),max(1,int(i.height*sc))),Image.LANCZOS) for i in ims]; sp=int(sp*sc); tw=sum(i.width for i in ims)+sp*(len(ims)-1)
        al=M.get('al','c'); x=SAFE_L if al=='l' else (SAFE_R-tw if al=='r' else W//2-tw//2); base=max(i.height for i in ims)
        # cor medida exatamente onde o texto fica (dois momentos do bloco)
        if M.get('col')=='burg':
            ims=[text_img(w,fb if k else fa,BURG,-0.06).resize(o.size,Image.LANCZOS) for (w,k),o in zip(zip(words,iskey),ims)]
        elif not FC[0] and M.get('col')!='hl':
            rr=np.concatenate([f_[y:y+base,max(0,x):min(W,x+tw)].reshape(-1,3) for f_ in (fr,frame_rgb(min((t0+t1)/2,DUR-0.05)))])
            col=pick(rr,False); hc=hcol(rr)
            ims=[text_img(w,fb if k else fa,hc if k else col,-0.06) for w,k in zip(words,iskey)]
            if tw>SAFE_R-SAFE_L: ims=[i.resize((max(1,int(i.width*sc)),max(1,int(i.height*sc))),Image.LANCZOS) for i in ims]
        for i in ims: items.append((i,x,y+base-i.height)); x+=i.width+sp
    # cada palavra só aparece (e fica até ao fim do bloco)
    for k,((t,_),(im,x,y)) in enumerate(zip(ch,items)):
        (LB if lay=='behind' else L).append((t,t1,im,int(x),int(y)))
    return lay
fFin=font('Montserrat-SemiBold.ttf',80); fFinK=font('Montserrat-Black.ttf',92)
def final(words,keys,t1):
    # frase completa no fim: 2 linhas ao centro, palavras-chave a negrito e na cor de destaque
    toks=[w for _,w in words]; n=len(toks); best=min(range(1,n),key=lambda k:abs(len(' '.join(toks[:k]))-len(' '.join(toks[k:]))))
    y=int(250*K); fr=frame_rgb(words[0][0]+0.3); reg=fr[y:y+int(180*K),SAFE_L:SAFE_R]; col=pick(reg); hc=hcol(reg)
    for li_,rng in enumerate([range(0,best),range(best,n)]):
        ims=[text_img(toks[i],fFinK if norm(toks[i]) in keys else fFin,hc if norm(toks[i]) in keys else col,-0.06) for i in rng]
        sp=int(20*K); tw=sum(i.width for i in ims)+sp*(len(ims)-1); x=W//2-tw//2; yl=y+li_*int(84*K); bh=max(i.height for i in ims)
        for i,im in zip(rng,ims): L.append((words[i][0],t1,im,int(x),int(yl+bh-im.height))); x+=im.width+sp
    print('legenda final',' '.join(toks))
def build_caps(entries):
    allw=[]
    for (words,tend),txt in entries:
        if txt in FULL: final(words,FULL[txt],DUR); continue
        for c in chunks(words): allw.append((c,tend))
    allw.sort(key=lambda z:z[0][0][0])
    for i,(c,tend) in enumerate(allw):
        nxt=allw[i+1][0][0][0] if i+1<len(allw) else 1e9
        t1=min(nxt,max(tend,c[-1][0]+0.35)+0.25)
        print('legenda',place(c,t1),' '.join(w for _,w in c))
ENT=[(timed(c,a,b,txt,lambda s,c=c:T(c,s)),txt) for c,a,b,txt in SUBS]
ENT+=[(timed(c,a,b,v[5],lambda s,a=a,t0=t0:t0+s-a),v[5]) for (c,a,b,t0),v in zip(vo,VO)]
_CL={cl for cl,_ in COLE}
ENT=[((([(t,w) for t,w in ws if not (any(abs(t-tvo(cl,sr))<1.2 for cl,sr in COLE) and norm(w) in ('coleção','continente'))]),te),tx) for (ws,te),tx in ENT]
from PIL import ImageFilter
fC=font('Montserrat-SemiBold.ttf',46); CY=int(1470*K)  # base da última linha: sempre no mesmo sítio
def cine_img(txt):
    # legenda de cinema: branco, letra pequena, sombra suave; 1 ou 2 linhas centradas
    ws=txt.split(); maxw=int(880*K)
    lines=[txt] if fC.getlength(txt)<=maxw else (lambda k:[' '.join(ws[:k]),' '.join(ws[k:])])(min(range(1,len(ws)),key=lambda k:abs(fC.getlength(' '.join(ws[:k]))-fC.getlength(' '.join(ws[k:])))))
    asc,desc=fC.getmetrics(); lh=int(fC.size*1.25); pad=int(26*K)
    w=int(max(fC.getlength(l) for l in lines))+2*pad; h=lh*(len(lines)-1)+asc+desc+2*pad
    sh=Image.new('RGBA',(w,h),(0,0,0,0)); tx=Image.new('RGBA',(w,h),(0,0,0,0)); ds=ImageDraw.Draw(sh); dt=ImageDraw.Draw(tx)
    for i,l in enumerate(lines):
        x=(w-fC.getlength(l))/2; y=pad+i*lh
        ds.text((x+1*K,y+2*K),l,font=fC,fill=(0x1E,0x16,0x12,255)); dt.text((x,y),l,font=fC,fill=WW)
    wide=sh.filter(ImageFilter.GaussianBlur(9*K)); tight=sh.filter(ImageFilter.GaussianBlur(2*K))
    wide.putalpha(wide.getchannel('A').point(lambda a:min(255,int(a*1.6))))
    out=Image.new('RGBA',sh.size,(0,0,0,0)); out.alpha_composite(wide); out.alpha_composite(tight); out.alpha_composite(tx)
    return out,pad+(len(lines)-1)*lh+asc
def build_cine(entries):
    items=sorted([(ws[0][0],te,' '.join(w for _,w in ws)) for (ws,te),tx in entries if ws],key=lambda z:z[0])
    for i,(t0,te,txt) in enumerate(items):
        nxt=items[i+1][0] if i+1<len(items) else DUR
        t1=min(nxt,te+0.3); im,base=cine_img(txt)
        L.append((t0,t1,im,W//2-im.width//2,CY-base)); print('legenda cinema',round(t0,2),txt)
if UNI:
    ENT0=[(timed(c,a,b,txt,lambda s,c=c:T(c,s)),txt) for c,a,b,txt in SUBS]+[(timed(c,a,b,v[5],lambda s,a=a,t0=t0:t0+s-a),v[5]) for (c,a,b,t0),v in zip(vo,VO)]
    build_cine(ENT0)
else: build_caps(ENT)
