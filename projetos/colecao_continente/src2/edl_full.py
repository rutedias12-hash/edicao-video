# Vídeo completo (1.ª + 2.ª parte), máx. 1 min
V=2.0; VS=1.6; GAP=0.12
EDL=[]; VO=[]
def own(c,a,b): EDL.append((c,a,b,'own'))
def br(c,t,src=1.2,au='own',s=V): EDL.append((c,t,round(t+src,2),au,s))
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
for c,t,s in [('8808',4.0,1.6),('8810',6.0,1.6),('8811',30.0,1.2),('8815',3.0,1.2),('8820',27.0,1.2),('8820',56.0,1.2),('8820',67.0,1.2),('8820',130.0,1.2)]:
    br(c,t,s,'mute' if c in('8808','8810') else 'own')
VO+=[('8806',5.02,6.14,i0,0.05,'uma vez lá dentro,'),('8806',6.82,7.96,i0,1.25,'ficarmos com as mãos livres')]
br('8825',6.0,1.2,'mute'); br('8826',9.0,1.2,'mute')
own('8829',14.08,15.50)
br('8831',5.8); br('8839',3.0)
seg([('8840',8.70,10.80,'colocamos uma camada de batata'),('8840',10.84,12.20,'e depois uma camada de queijo')],
    [('8839',25.0),('8839',37.8),('8841',2.0),('8841',6.5)])
# ---- 2.ª parte: pequenos-almoços
seg([('8872',10.12,12.92,'vão ficar mini hambúrgueres e vou colocar queijo')],
    [('8873',3.2),('8874',8.2),('8875',8.0),('8877',12.2),('8878',5.6)])
seg([('8897',19.82,22.30,'Vou usar esta forma, também da coleção Continente')],
    [('8883',6.6),('8885',14.6),('8887',2.8),('8892',21.8),('8900',4.4)])
seg([('8903',17.70,20.12,'Esta tem o tamanho perfeito para aquele pãozinho de forma maravilhoso')],
    [('8903',26.0),('8903',34.6),('8903',43.4),('8904',0.8)])
for c,t in [('8908',1.8),('8911',62.4),('8916',4.2)]: br(c,t,1.0)
own('8918',18.70,20.40)
for c,t in [('8926',4.6),('8929',2.2)]: br(c,t,1.0)
seg([('8899',15.58,17.04,'Não têm PFAS'),('8899',17.06,20.86,'e aguentam todos uma temperatura máxima de 250 graus')],
    [('8919',3.6),('8922',1.6),('8932',4.2)])
seg([('8898',54.80,60.65,'Não é necessário utilizar papel vegetal ou algum tipo de gordura, porque as superfícies são antiaderentes')],
    [('8855',1.6),('8851',0.2),('8935',3.8),('8937',0.4),('8938',3.6)])
own('8934',4.58,10.72); own('8934',13.25,14.15); own('8936',21.36,24.72)
SUBS=[('8801',0.00,0.68,'Quem é que vos disse'),('8801',0.68,1.66,'que para comer melhor'),('8801',1.66,2.52,'vocês precisavam'),('8801',2.52,3.50,'ter mais trabalho?'),
      ('8802',5.98,7.04,'vocês só precisam'),('8802',7.04,8.32,'dos utensílios certos'),
      ('8806',3.38,4.92,'e é tudo feito no forno para,'),
      ('8829',14.08,15.50,'forma desmontável'),
      ('8918',18.70,20.40,'Felizmente esta taça tem tampa'),
      ('8934',4.58,6.34,'A melhor parte é que por cada 20 €'),('8934',6.34,7.56,'em compras no Continente,'),('8934',7.56,8.90,'vocês recebem um selo'),('8934',8.90,10.72,'que depois podem usar para'),
      ('8934',13.25,14.15,'obter esta coleção'),
      ('8936',21.36,23.30,'E lembrem-se que a melhor forma de cozinhar'),('8936',23.30,24.72,'é ao nosso jeito')]
LAB=[('8815','FORMA PARA FRANGO'),('8825','MANDOLINA'),('8873','FORMA DE MUFFINS'),('8900','FORMA RETANGULAR'),('8903','FORMA DE BOLO INGLÊS'),('8908','FORMA AOS QUADRADINHOS'),('8918','TAÇA COM TAMPA')]
TITLES=[('frango assado','8808','8811'),('torta de batata','8825','8826'),('mini hambúrgueres','8873','8875'),('granola','8883','8887'),('pão de forma','8903','8903'),('madalenas','8908','8916')]
