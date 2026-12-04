# Vídeo completo v6 — cada receita apresentada pelo nome, formas apresentadas, sem boca a mexer sem som
import json
V=1.4; VS=1.6; GAP=0.12
EDL=[]; VO=[]
FACE={'8815','8817','8820','8826','8839','8841','8842','8903','8904','8880','8902'}
CU={'cu':(1.7,0.85)}
_W={}
def talks(c,a,b):
    if c not in _W:
        try: d=json.load(open(f'/tmp/claude-0/coleccao/edit/transcripts/IMG_{c}.json')); _W[c]=[(w['start'],w['end']) for w in d.get('words',d) if w.get('type','word')=='word']
        except Exception: _W[c]=[]
    return any(x<b and y>a for x,y in _W[c])
def own(c,a,b,**o): EDL.append((c,a,b,'own',1.0,o))
def br(c,t,src=0.8,au='own',s=V,**o):
    if s!=1 and talks(c,t,t+src): au='mute'
    if c in FACE and talks(c,t,t+src) and 'cu' not in o: o.update(CU)
    EDL.append((c,t,round(t+src,2),au,s,o))
def seg(lines,rolls,minp=0.5):
    tot=0.1+sum(b-a for _,a,b,_ in lines)+GAP*(len(lines)-1)+0.15
    ex=sum(r[2]['src']/r[2].get('s',V) for r in rolls if len(r)>2 and 'src' in r[2]); na=sum(1 for r in rolls if not(len(r)>2 and 'src' in r[2]))
    d=max(minp,(tot-ex)/na) if na else 0; i0=len(EDL)
    for r in rolls:
        c,t=r[0],r[1]; o=dict(r[2]) if len(r)>2 else {}
        if 'src' in o: sp=o.pop('s',V); br(c,t,o.pop('src'),'mute',s=sp,**o)
        else: br(c,t,round(d*V,2),'mute',**o)
    dl=0.1; prev=None
    for c,a,b,txt in lines:
        if prev and prev[0]==c and abs(prev[1]-a)<0.01: dl-=GAP
        VO.append((c,a,b,i0,dl,txt)); dl+=b-a+GAP; prev=(c,b)
# gancho: ecrã dividido com os pratos prontos
own('8801',0.00,3.50,trip=[('8851',0.0,0.32),('8937',0.6,0.5),('8944',12.0,0.6)])
own('8802',5.98,8.32,zoom=0.18)
for t in [2.09,16.67,42.89,62.6]: EDL.append(('8803',t-0.27,t+0.15,'own',VS,{}))
EDL.append(('8804',1.53,2.45,'own',VS,{}))
# frango
own('8814',4.70,8.20)
seg([('8934',4.58,6.34,'A melhor parte é que por cada 20 €'),('8934',6.34,7.56,'em compras no Continente,'),('8934',7.56,8.90,'vocês recebem um selo'),('8934',8.90,10.95,'que depois podem usar para'),('8934',16.52,17.52,'obter esta coleção')],
    [('8815',3.0),('8815',21.0),('8815',27.6),('8817',2.0),('8820',19.8),('8820',27.0),('8820',56.0),('8820',67.0),('8820',100.2),('8820',130.0)])
own('8822',1.85,2.42)
# torta
own('8824',2.70,3.86)
br('8825',7.0,2.0,'mute')
own('8829',13.10,15.50)
seg([('8840',12.36,16.50,'não precisamos utilizar gordura nenhuma porque as formas são antiaderentes')],
    [('8839',25.0),('8839',37.8),('8841',6.5),('8841',36.0),('8842',2.0),('8842',13.5)])
# mini hambúrgueres
own('8868',17.08,18.82)
seg([('8872',10.12,11.52,'vão ficar mini hambúrgueres')],
    [('8873',3.2),('8875',4.3),('8877',25.5),('8880',2.2)],minp=0.42)
# granola
own('8881',2.50,3.16)
STOP=[('8883',1.0,0.52,0.60),('8883',10.0,0.52,0.60),('8884',8.0,0.52,0.60),('8886',6.5,0.50,0.66),('8886',14.0,0.50,0.66),('8887',5.5,0.50,0.66),('8888',9.0,0.50,0.66),('8892',15.0,0.50,0.64)]
seg([('8881',3.96,5.72,'E eu vou aproveitar para fazer'),('8881',6.72,7.52,'a da semana')],[('8883',0.0,{'stop':STOP})])
seg([('8897',19.82,22.62,'Vou usar aqui esta forma, também da coleção Continente')],
    [('8900',4.6),('8900',9.0),('8901',8.0),('8901',41.0)])
# pão de forma
own('8903',1.80,3.00); own('8903',12.60,13.82)
seg([('8903',17.70,20.66,'Esta tem o tamanho perfeito para aquele pãozinho de forma maravilhoso')],
    [('8903',26.0,{'cu':(2.0,1.0)}),('8903',34.6,{'cu':(2.0,1.0)}),('8903',43.4,{'cu':(2.0,1.0)}),('8904',0.8,{'cu':(2.0,1.0)})])
# madalenas
seg([('8907',3.04,5.58,'vamos aos clássicos, madalenas de laranja')],
    [('8914',1.8),('8916',4.2)])
own('8908',0.24,3.40)
seg([('8898',50.52,53.66,'À semelhança de todos os outros artigos da coleção Continente,'),('8899',15.58,17.04,'não têm PFAS'),('8899',17.06,20.86,'e aguentam todos uma temperatura máxima de 250 graus')],
    [('8926',9.4,{'src':1.0,'s':1.6}),('8927',3.0,{'src':0.9,'s':1.6}),('8929',3.8,{'src':1.1,'s':1.6}),('8930',0.2,{'src':0.9,'s':1.6}),
     ('8930',6.9,{'src':1.2,'s':1.6}),('8931',0.3,{'src':0.9,'s':1.6}),('8931',6.6,{'src':1.2,'s':1.6}),('8931',8.5,{'src':0.8,'s':1.6}),
     ('8919',10.0),('8922',2.0),('8932',4.0)],minp=0.6)
# saída do forno
i0=len(EDL)
for c,t in [('8935',3.8),('8938',3.6),('8945',6.6),('8855',1.6),('8851',0.2)]: br(c,t,0.6,'mute')
_d=sum(round((b-a)/s*30)/30 for _,a,b,_,s,_ in EDL[i0:])
VO.append(('8936',52.36,53.20,i0,_d-0.84-0.04,'E lembrem-se,'))
own('8936',53.20,55.66)
SUBS=[('8801',0.00,0.68,'Quem é que vos disse'),('8801',0.68,1.66,'que para comer melhor'),('8801',1.66,2.52,'vocês precisavam'),('8801',2.52,3.50,'ter mais trabalho?'),
      ('8802',5.98,7.04,'vocês só precisam'),('8802',7.04,8.32,'dos utensílios certos'),
      ('8814',4.70,6.55,'Tenho-vos a admitir que esta receita'),('8814',6.55,8.20,'é curiosa'),('8822',1.85,2.42,'Feito.'),
      ('8824',2.70,3.86,'torta de batata'),
      ('8829',13.10,15.50,'vamos usar a forma desmontável'),
      ('8868',17.08,18.82,'vou usar esta forminha de muffins'),
      ('8881',2.50,3.16,'granola'),
      ('8903',1.80,3.00,'Vocês não amam pão de forma?'),('8903',12.60,13.82,'uma forma de bolo inglês'),
      ('8908',0.24,1.80,'Para esta receita vamos utilizar'),('8908',1.80,3.40,'esta aqui aos quadradinhos'),
      ('8936',53.20,55.66,'a melhor forma é cozinhar ao nosso jeito')]
FULL={'a melhor forma é cozinhar ao nosso jeito':{'melhor','forma','nosso','jeito'}}
LAB=[('8815',3.0,'FORMA BUNDT'),('8829',13.1,'FORMA DESMONTÁVEL'),('8868',17.08,'FORMA DE MUFFINS'),('8897',None,'FORMA RETANGULAR'),('8903',12.60,'FORMA DE BOLO INGLÊS'),('8908',0.24,'FORMA AOS QUADRADINHOS')]
TITLES=[('frango assado','8814','8814'),('torta de batata','8824','8825'),('mini hambúrgueres','8873','8875'),('granola de coco e limão','8881','8900'),('pão de forma','8903','8903'),('madalenas','8914','8916')]

CARDS=[('8815',3.0,'bundt','FRANGO ASSADO'),('8829',13.1,'desmontavel','TORTA DE BATATA'),('8868',17.08,'redondos','MINI HAMBÚRGUERES'),('8897',None,'retangular','GRANOLA',1.7),('8903',12.60,'bolo_ingles','PÃO DE FORMA'),('8908',0.24,'quadrados','MADALENAS')]
DCARD=2.6
GRID=('8935','8936')
COLE=[('8897',21.6),('8898',52.7)]
