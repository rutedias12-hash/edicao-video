# Vídeo completo v6 — cada receita apresentada pelo nome, formas apresentadas, sem boca a mexer sem som
import json
V=1.4; VS=1.6; GAP=0.12
EDL=[]; VO=[]
FACE={'8826','8839','8841','8842','8903','8904','8880','8902'}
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
    d=max(minp,tot/len(rolls)); i0=len(EDL)
    for r in rolls:
        c,t=r[0],r[1]; o=dict(r[2]) if len(r)>2 else {}
        if 'src' in o: sp=o.pop('s',V); br(c,t,o.pop('src'),'mute',s=sp,**o)
        else: br(c,t,round(d*V,2),'mute',**o)
    dl=0.1; prev=None
    for c,a,b,txt in lines:
        if prev and prev[0]==c and abs(prev[1]-a)<0.01: dl-=GAP
        VO.append((c,a,b,i0,dl,txt)); dl+=b-a+GAP; prev=(c,b)
# gancho: ecrã dividido com os pratos prontos
own('8801',0.00,3.50,grid=[('8850',0.5),('8941',0.3),('8944',1.0),('8945',6.8)])
own('8802',5.98,8.32,zoom=0.18)
for t in [2.09,16.67,42.89,62.6]: EDL.append(('8803',t-0.27,t+0.15,'own',VS,{}))
EDL.append(('8804',1.53,2.45,'own',VS,{}))
# frango
own('8806',11.60,13.10); own('8814',4.70,8.20)
for c,t in [('8815',3.0),('8820',27.0),('8820',67.0),('8820',130.0)]: br(c,t)
own('8822',1.85,2.42)
# torta
own('8824',0.18,2.08); own('8824',2.70,3.86)
br('8826',2.0); br('8826',7.4)
own('8829',13.10,15.50)
seg([('8840',8.70,16.50,'colocamos uma camada de batata e depois uma camada de queijo e não precisamos utilizar gordura nenhuma porque as formas são antiaderentes')],
    [('8839',25.0),('8839',30.0),('8839',37.8),('8841',6.5),('8841',12.0),('8841',24.0),('8841',36.0),('8842',2.0),('8842',13.5)])
# mini hambúrgueres
own('8868',0.04,4.42); own('8868',16.84,18.82)
seg([('8872',10.12,12.92,'vão ficar mini hambúrgueres e vou colocar queijo')],
    [('8873',3.2),('8875',4.3),('8875',34.8),('8877',25.5),('8878',5.6),('8880',2.2)])
# granola
own('8881',0.00,3.16)
STOP=[('8883',1.0,0.52,0.60),('8883',10.0,0.52,0.60),('8884',8.0,0.52,0.60),('8886',6.5,0.50,0.66),('8886',14.0,0.50,0.66),('8887',5.5,0.50,0.66),('8888',9.0,0.50,0.66),('8892',15.0,0.50,0.64)]
seg([('8881',3.96,5.72,'E eu vou aproveitar para fazer'),('8881',6.72,7.52,'a da semana')],[('8883',0.0,{'stop':STOP})])
seg([('8897',19.82,22.62,'Vou usar aqui esta forma, também da coleção Continente')],
    [('8900',4.6),('8900',9.0),('8901',8.0),('8901',41.0)])
# pão de forma
own('8903',1.80,3.00); own('8903',11.94,13.82)
seg([('8903',17.70,20.66,'Esta tem o tamanho perfeito para aquele pãozinho de forma maravilhoso')],
    [('8903',26.0,{'cu':(2.0,1.0)}),('8903',34.6,{'cu':(2.0,1.0)}),('8903',43.4,{'cu':(2.0,1.0)}),('8904',0.8,{'cu':(2.0,1.0)})])
# madalenas
own('8907',1.50,3.02)
seg([('8907',3.04,5.58,'vamos aos clássicos, madalenas de laranja')],
    [('8911',62.4),('8914',1.8),('8916',4.2)])
own('8908',0.24,3.40)
seg([('8898',50.52,53.66,'À semelhança de todos os outros artigos da coleção Continente,')],
    [('8926',9.4,{'src':1.0,'s':1.6}),('8927',3.0,{'src':0.9,'s':1.6}),('8929',3.8,{'src':1.1,'s':1.6}),('8930',0.2,{'src':0.9,'s':1.6}),
     ('8930',6.9,{'src':1.2,'s':1.6}),('8931',0.3,{'src':0.9,'s':1.6}),('8931',6.6,{'src':1.2,'s':1.6}),('8931',8.5,{'src':0.8,'s':1.6})])
seg([('8899',15.58,17.04,'não têm PFAS'),('8899',17.06,20.86,'e aguentam todos uma temperatura máxima de 250 graus')],
    [('8919',10.0),('8922',2.0),('8932',4.0)])
# selos sobre os pratos a sair do forno
seg([('8934',4.58,6.34,'A melhor parte é que por cada 20 €'),('8934',6.34,7.56,'em compras no Continente,'),('8934',7.56,8.90,'vocês recebem um selo'),('8934',8.90,10.95,'que depois podem usar para'),('8934',16.52,17.52,'obter esta coleção')],
    [('8935',3.8),('8937',0.4),('8938',3.6),('8942',0.9),('8944',1.2),('8944',8.8),('8945',6.6),('8849',0.0),('8855',1.6),('8851',0.2)])
own('8936',52.36,55.66)
SUBS=[('8801',0.00,0.68,'Quem é que vos disse'),('8801',0.68,1.66,'que para comer melhor'),('8801',1.66,2.52,'vocês precisavam'),('8801',2.52,3.50,'ter mais trabalho?'),
      ('8802',5.98,7.04,'vocês só precisam'),('8802',7.04,8.32,'dos utensílios certos'),
      ('8806',11.60,13.10,'Vamos começar por esta receita aqui'),
      ('8814',4.70,6.55,'Tenho-vos a admitir que esta receita'),('8814',6.55,8.20,'é curiosa'),('8822',1.85,2.42,'Feito.'),
      ('8824',0.18,2.08,'Vamos passar para a nossa'),('8824',2.70,3.86,'torta de batata'),
      ('8829',13.10,15.50,'vamos usar a forma desmontável'),
      ('8868',0.04,1.36,'Uma das coisas que nós temos'),('8868',1.36,3.10,'mais dificuldade em organizar'),('8868',3.10,4.42,'são os pequenos-almoços'),
      ('8868',16.84,18.82,'Por isso, vou usar esta forminha de muffins'),
      ('8881',0.00,1.50,'Uma coisa que deixámos mesmo'),('8881',1.50,3.16,'de comprar no supermercado foi granola'),
      ('8903',1.80,3.00,'Vocês não amam pão de forma?'),('8903',11.94,13.82,'E obviamente, uma forma de bolo inglês'),
      ('8907',1.50,3.02,'Por último, mas não menos importante,'),
      ('8908',0.24,1.80,'Para esta receita vamos utilizar'),('8908',1.80,3.40,'esta aqui aos quadradinhos'),
      ('8936',52.36,53.20,'E lembrem-se,'),('8936',53.20,55.66,'a melhor forma é cozinhar ao nosso jeito')]
LAB=[('8815',3.0,'FORMA PARA FRANGO'),('8829',13.1,'FORMA DESMONTÁVEL'),('8868',16.84,'FORMA DE MUFFINS'),('8897',None,'FORMA RETANGULAR'),('8903',11.94,'FORMA DE BOLO INGLÊS'),('8908',0.24,'FORMA AOS QUADRADINHOS')]
TITLES=[('frango assado','8806','8814'),('torta de batata','8824','8826'),('mini hambúrgueres','8873','8875'),('granola','8881','8881'),('pão de forma','8903','8903'),('madalenas','8907','8907')]
