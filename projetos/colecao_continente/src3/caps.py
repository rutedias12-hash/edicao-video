# legendas dinâmicas: palavra a palavra, em blocos de 1-3 palavras, posições variadas (atrás dela com recorte, laterais, frente)
import re as _re, glob as _glob
KEY={'antiaderentes','pfas','250','graus','20','€','selo','selos','coleção','continente','bundt','desmontável','muffins','bolo','inglês',
     'quadradinhos','granola','madalenas','hambúrgueres','torta','batata','frango','pão','utensílios','certos','curiosa','feito','gordura','clássicos','laranja','jeito','trabalho'}
def norm(w): return _re.sub(r'[^\wà-ü€]','',w.lower())
_TW={}
def twords(c):
    if c not in _TW:
        d=json.load(open(f'/tmp/claude-0/coleccao/edit/transcripts/IMG_{c}.json')); _TW[c]=[(w['start'],w['end']) for w in d['words'] if w.get('type','word')=='word']
    return _TW[c]
def timed(c,a,b,txt,tmap):
    toks=txt.split(); ws=[(s,e) for s,e in twords(c) if s>=a-0.08 and s<b-0.05]
    if len(ws)==len(toks): st=[max(a,s) for s,_ in ws]
    else:
        tot=sum(len(x) for x in toks); st=[]; acc=0
        for x in toks: st.append(a+(b-a)*acc/tot); acc+=len(x)
    return [(tmap(s),x) for s,x in zip(st,toks)], tmap(b)
# máscara (recorte dela) por intervalos
MSK=[]
for p in sorted(_glob.glob('/tmp/claude-0/coleccao/seg/m_*.mp4')):
    t0=float(p.split('m_')[1][:-4].replace('_','.')); MSK.append((t0,p))
def masked(t0,t1): return any(m0<=t0 and t0+0.5<=m0+dur for m0,dur in MSKD)
def mend(t0): return next(m0+dur for m0,dur in MSKD if m0<=t0<=m0+dur)
MSKD=[(m0,float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)) for m0,p in MSK]
fBig=font('Montserrat-Black.ttf',150); fSide=font('Montserrat-SemiBold.ttf',90); fSideK=font('Montserrat-Black.ttf',112)
fFr=font('Montserrat-Medium.ttf',74); fFrK=font('Montserrat-Black.ttf',86)
SAFE_T,SAFE_B,SAFE_L,SAFE_R=int(230*K),int(1490*K),int(70*K),int(950*K)
def pick(reg,dark_first):
    Lm=lum(reg.reshape(-1,3)); lo,hi=np.percentile(Lm,20),np.percentile(Lm,80)
    if dark_first:
        return BURG if cr(lum(BURG[:3]),lo)>=3 else (WW if cr(lum(WW[:3]),hi)>=2.2 else ESP)
    return WW if cr(lum(WW[:3]),hi)>=2.2 else ESP
def hcol(reg):
    Lm=lum(reg.reshape(-1,3)); lo=np.percentile(Lm,20)
    return BURG if cr(lum(BURG[:3]),lo)>=3 else CHAMP
LB=[]
def chunks(words):
    out=[]; cur=[]
    for t,w in words:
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
    if masked(t0,t1) and (any(iskey) or li[0]%2==0): lay='behind'; t1=min(t1,mend(t0))
    else:
        lay=LAYS[li[0]%4]
        if lay=='front' and blocked(t0,t1): lay='side_l' if li[0]%8<4 else 'side_r'
    li[0]+=1
    items=[]  # (img, x, y) por palavra
    if lay=='behind':
        lines=[w.upper().strip(',.?!') for w in words]; f=fBig
        while max(f.getlength(x) for x in lines)>SAFE_R-SAFE_L: f=ImageFont.truetype(f.path,int(f.size*0.92))
        y=SAFE_T; reg=fr[y:y+int(f.size*1.0*len(lines)),W//6:5*W//6]; col=pick(reg,True)
        for x in lines:
            im=text_img(x,f,col,-0.04); items.append((im,W//2-im.width//2,y)); y+=int(f.size*0.98)
    elif lay in ('side_l','side_r'):
        y=int(640*K); x0=SAFE_L if lay=='side_l' else SAFE_R
        reg=fr[y:y+int(110*K*len(words)),(SAFE_L if lay=='side_l' else W//2):(W//2 if lay=='side_l' else SAFE_R)]
        col=pick(reg,False); hc=hcol(reg)
        for w,k in zip(words,iskey):
            im=text_img(w,fSideK if k else fSide,hc if k else col,-0.035)
            if im.width>SAFE_R-SAFE_L: im=im.resize((SAFE_R-SAFE_L,int(im.height*(SAFE_R-SAFE_L)/im.width)),Image.LANCZOS)
            items.append((im,x0 if lay=='side_l' else x0-im.width,y)); y+=int((128 if k else 104)*K)
    else:
        y=int(1180*K); reg=fr[y:y+int(90*K),SAFE_L:SAFE_R]; col=pick(reg,False); hc=hcol(reg)
        ims=[text_img(w,fFrK if k else fFr,hc if k else col,-0.035,shear=0 if k else 0.2) for w,k in zip(words,iskey)]
        sp=int(18*K); tw=sum(i.width for i in ims)+sp*(len(ims)-1)
        if tw>SAFE_R-SAFE_L:
            sc=(SAFE_R-SAFE_L)/tw; ims=[i.resize((max(1,int(i.width*sc)),max(1,int(i.height*sc))),Image.LANCZOS) for i in ims]; sp=int(sp*sc); tw=sum(i.width for i in ims)+sp*(len(ims)-1)
        x=W//2-tw//2; base=max(i.height for i in ims)
        for i in ims: items.append((i,x,y+base-i.height)); x+=i.width+sp
    # cada palavra só aparece (e fica até ao fim do bloco)
    for k,((t,_),(im,x,y)) in enumerate(zip(ch,items)):
        (LB if lay=='behind' else L).append((t,t1,im,int(x),int(y)))
    return lay
def build_caps(entries):
    allw=[]
    for words,tend in entries: 
        for c in chunks(words): allw.append((c,tend))
    allw.sort(key=lambda z:z[0][0][0])
    for i,(c,tend) in enumerate(allw):
        nxt=allw[i+1][0][0][0] if i+1<len(allw) else 1e9
        t1=min(nxt,max(tend,c[-1][0]+0.35)+0.25)
        print('legenda',place(c,t1),' '.join(w for _,w in c))
ENT=[timed(c,a,b,txt,lambda s,c=c:T(c,s)) for c,a,b,txt in SUBS]
ENT+=[timed(c,a,b,v[5],lambda s,a=a,t0=t0:t0+s-a) for (c,a,b,t0),v in zip(vo,VO)]
build_caps(ENT)
