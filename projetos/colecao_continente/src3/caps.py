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
    cands=[BURG,ESP,WW] if dark_first else [WW,ESP]
    return max(cands,key=lambda c:worst(c,reg)+(0.3 if dark_first and c==BURG else 0))
def hcol(reg):
    return max([BURG,ESP,WW,CHAMP],key=lambda c:worst(c,reg)+(0.3 if c==BURG else 0))
LB=[]; USED=set(); GW=(g0,g1)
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
        if len(cur)>=3 or sum(len(x) for _,x in cur)>=14 or w[-1] in ',.?!': out.append(cur); cur=[]
    if cur:
        if out and len(cur)==1 and len(out[-1])<3: out[-1]+=cur
        else: out.append(cur)
    return out
def blocked(t0,t1): return any(a<t1 and b>t0 for a,b,_ in BLK)
LAYS=['side_l','front','side_r','front']; li=[0]
def place(ch,t1):
    t0=ch[0][0]; words=[w for _,w in ch]; iskey=[norm(w) in KEY for w in words]
    fr=frame_rgb(min(t0+0.15,DUR-0.05))
    hy=headtop(t0) if masked(t0,t1) and any(iskey) and mend(t0) not in USED else None
    if hy is not None and hy-SAFE_T>=int(120*K): lay='behind'; t1=min(t1,mend(t0)); USED.add(mend(t0))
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
        if lay not in S_ or S_[lay]<3.0: lay=max(S_,key=S_.get)
        print('   contraste',{k:round(v,1) for k,v in S_.items()},'->',lay)
    li[0]+=1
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
    else:
        y=int(1180*K); reg=fr[y:y+int(90*K),SAFE_L:SAFE_R]; col=pick(reg,False); hc=hcol(reg)
        ims=[text_img(w,fFrK if k else fFr,hc if k else col,-0.06) for w,k in zip(words,iskey)]
        sp=int(18*K); tw=sum(i.width for i in ims)+sp*(len(ims)-1)
        if tw>SAFE_R-SAFE_L:
            sc=(SAFE_R-SAFE_L)/tw; ims=[i.resize((max(1,int(i.width*sc)),max(1,int(i.height*sc))),Image.LANCZOS) for i in ims]; sp=int(sp*sc); tw=sum(i.width for i in ims)+sp*(len(ims)-1)
        x=W//2-tw//2; base=max(i.height for i in ims)
        for i in ims: items.append((i,x,y+base-i.height)); x+=i.width+sp
    # cada palavra só aparece (e fica até ao fim do bloco)
    for k,((t,_),(im,x,y)) in enumerate(zip(ch,items)):
        (LB if lay=='behind' else L).append((t,t1,im,int(x),int(y)))
    return lay
fFin=font('Montserrat-SemiBold.ttf',80); fFinK=font('Montserrat-Black.ttf',92)
def final(words,keys,t1):
    # frase completa no fim: 2 linhas ao centro, palavras-chave a negrito e na cor de destaque
    toks=[w for _,w in words]; n=len(toks); best=min(range(1,n),key=lambda k:abs(len(' '.join(toks[:k]))-len(' '.join(toks[k:]))))
    y=int(1120*K); fr=frame_rgb(words[0][0]+0.3); reg=fr[y:y+int(220*K),SAFE_L:SAFE_R]; col=pick(reg); hc=hcol(reg)
    for li_,rng in enumerate([range(0,best),range(best,n)]):
        ims=[text_img(toks[i],fFinK if norm(toks[i]) in keys else fFin,hc if norm(toks[i]) in keys else col,-0.06) for i in rng]
        sp=int(20*K); tw=sum(i.width for i in ims)+sp*(len(ims)-1); x=W//2-tw//2; yl=y+li_*int(110*K); bh=max(i.height for i in ims)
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
build_caps(ENT)
