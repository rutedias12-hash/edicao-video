# Vídeo completo (1.ª + 2.ª parte), máx. 1 min
V=2.0; VS=1.6; GAP=0.12
EDL=[]; VO=[]
def own(c,a,b): EDL.append((c,a,b,'own'))
import json
_W={}
def talks(c,a,b):
    if c not in _W:
        try: d=json.load(open(f'/tmp/claude-0/coleccao/edit/transcripts/IMG_{c}.json')); _W[c]=[(w['start'],w['end']) for w in d.get('words',d) if w.get('type','word')=='word']
        except Exception: _W[c]=[]
    return any(x<b and y>a for x,y in _W[c])
def br(c,t,src=1.2,au='own',s=V):
    if s!=1 and talks(c,t,t+src): au='mute'
    EDL.append((c,t,round(t+src,2),au,s))
def seg(lines,rolls,minp=0.55):
    tot=0.1+sum(b-a for _,a,b,_ in lines)+GAP*(len(lines)-1)+0.15
    d=max(minp,tot/len(rolls)); i0=len(EDL)
    for c,t in rolls: br(c,t,round(d*V,2),'mute')
    dl=0.1
    for c,a,b,txt in lines: VO.append((c,a,b,i0,dl,txt)); dl+=b-a+GAP
# ---- 1.ª parte: gancho, pilha, frango, torta
own('8801',0.00,3.50); own('8802',5.98,8.32)
for t in [2.09,6.13,16.67,29.98,34.71,42.89,48.46,62.6]: EDL.append(('8803',t-0.27,t+0.15,'own',VS))
EDL.append(('8804',1.53,2.45,'own',VS))
own('8806',3.38,4.92)
i0=len(EDL)
for c,t,s in [('8808',4.0,1.6),('8811',30.0,1.2),('8815',3.0,1.2),('8820',27.0,1.2),('8820',67.0,1.2),('8820',130.0,1.2)]:
    br(c,t,s,'mute' if c in('8808','8810') else 'own')
VO+=[('8806',5.02,6.14,i0,0.05,'uma vez lá dentro,'),('8806',6.82,7.96,i0,1.25,'ficarmos com as mãos livres')]
br('8825',6.0,1.2,'mute')
own('8829',14.08,15.50)
br('8839',3.0)
seg([('8840',8.70,10.80,'colocamos uma camada de batata'),('8840',10.84,12.20,'e depois uma camada de queijo')],
    [('8839',25.0),('8839',37.8),('8841',2.0),('8841',6.5)])
br('8842',2.0,1.6,'mute')
own('8868',0.04,4.42)
# ---- 2.ª parte: pequenos-almoços
seg([('8872',10.12,12.92,'vão ficar mini hambúrgueres e vou colocar queijo')],
    [('8873',3.2),('8875',4.3),('8875',34.8),('8877',25.5),('8878',5.6),('8880',2.2)])
seg([('8897',19.82,22.30,'Vou usar esta forma, também da coleção Continente')],
    [('8883',6.6),('8887',2.8),('8900',4.6),('8901',8.0),('8901',41.0),('8902',8.6)])
seg([('8903',17.70,20.66,'Esta tem o tamanho perfeito para aquele pãozinho de forma maravilhoso')],
    [('8903',26.0),('8903',34.6),('8903',43.4),('8904',0.8)])
for c,t in [('8908',1.8),('8916',4.2)]: br(c,t,1.0)
own('8918',18.70,20.40)
for c,t in [('8926',4.6),('8929',2.2)]: br(c,t,1.0)
seg([('8899',15.58,17.04,'Não têm PFAS'),('8899',17.06,20.86,'e aguentam todos uma temperatura máxima de 250 graus')],
    [('8932',1.9),('8919',3.6),('8922',2.0),('8932',3.8)])
seg([('8840',12.26,16.42,'e não precisamos utilizar gordura nenhuma porque as formas são antiaderentes')],
    [('8855',1.6),('8851',0.2),('8935',3.8),('8937',0.4),('8938',3.6)])
own('8934',4.58,10.95); own('8934',13.12,14.14); own('8936',21.36,24.72)
SUBS=[('8868',0.04,1.36,'Uma das coisas que nós temos'),('8868',1.36,3.10,'mais dificuldade em organizar'),('8868',3.10,4.42,'são os pequenos-almoços'),
      ('8801',0.00,0.68,'Quem é que vos disse'),('8801',0.68,1.66,'que para comer melhor'),('8801',1.66,2.52,'vocês precisavam'),('8801',2.52,3.50,'ter mais trabalho?'),
      ('8802',5.98,7.04,'vocês só precisam'),('8802',7.04,8.32,'dos utensílios certos'),
      ('8806',3.38,4.92,'e é tudo feito no forno para,'),
      ('8829',14.08,15.50,'forma desmontável'),
      ('8918',18.70,20.40,'Felizmente esta taça tem tampa'),
      ('8934',4.58,6.34,'A melhor parte é que por cada 20 €'),('8934',6.34,7.56,'em compras no Continente,'),('8934',7.56,8.90,'vocês recebem um selo'),('8934',8.90,10.95,'que depois podem usar para'),
      ('8934',13.12,14.14,'obter esta coleção'),
      ('8936',21.36,23.30,'E lembrem-se que a melhor forma de cozinhar'),('8936',23.30,24.72,'é ao nosso jeito')]
LAB=[('8815','FORMA PARA FRANGO'),('8825','MANDOLINA'),('8873','FORMA DE MUFFINS'),('8900','FORMA RETANGULAR'),('8903','FORMA DE BOLO INGLÊS'),('8908','FORMA AOS QUADRADINHOS'),('8918','TAÇA COM TAMPA')]
TITLES=[('frango assado','8808','8815'),('torta de batata','8825','8829'),('mini hambúrgueres','8873','8875'),('granola','8883','8887'),('pão de forma','8903','8903'),('madalenas','8908','8916')]
