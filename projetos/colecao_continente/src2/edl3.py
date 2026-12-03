# 2.ª parte v2: preparações sempre a correr, voz off focada nas formas
V=2.0; GAP=0.12
EDL=[]; VO=[]
def own(c,a,b): EDL.append((c,a,b,'own'))
def br(c,t,src=1.0,au='own'): EDL.append((c,t,round(t+src,2),au,V))
def seg(lines,rolls,minp=0.55):
    "voz off (clip,a,b,texto) por cima de planos (clip,t) sem som"
    tot=0.1+sum(b-a for _,a,b,_ in lines)+GAP*(len(lines)-1)+0.15
    d=max(minp,tot/len(rolls)); i0=len(EDL)
    for c,t in rolls: br(c,t,round(d*V,2),'mute')
    dl=0.1
    for c,a,b,txt in lines: VO.append((c,a,b,i0,dl,txt)); dl+=b-a+GAP
own('8868',0.04,4.42)
seg([('8872',10.12,12.92,'vão ficar mini hambúrgueres e vou colocar queijo')],
    [('8873',3.2),('8874',8.2),('8875',8.0),('8875',38.6),('8877',12.2),('8878',5.6)])
seg([('8881',0.00,3.16,'Uma coisa que deixámos mesmo de comprar no supermercado foi granola.'),
     ('8897',19.82,22.30,'Vou usar esta forma, também da coleção Continente')],
    [('8883',6.6),('8885',14.6),('8886',8.8),('8887',2.8),('8890',6.6),('8892',21.8),('8900',4.4),('8901',15.6),('8902',1.0)])
seg([('8903',17.70,20.12,'Esta tem o tamanho perfeito para aquele pãozinho de forma maravilhoso'),
     ('8903',25.10,27.40,'Mais uma vez, não é preciso preocuparem-se em untar')],
    [('8903',26.0),('8903',30.2),('8903',34.6),('8903',39.0),('8903',43.4),('8904',0.8)])
own('8907',13.82,16.24)
for c,t in [('8908',1.8),('8911',62.4),('8916',4.2)]: br(c,t)
own('8918',17.45,20.40)
for c,t in [('8926',4.6),('8929',2.2)]: br(c,t)
seg([('8899',15.58,17.04,'Não têm PFAS'),('8899',17.06,20.86,'e aguentam todos uma temperatura máxima de 250 graus')],
    [('8919',3.6),('8922',1.6),('8932',4.2)])
seg([('8898',54.80,60.65,'Não é necessário utilizar papel vegetal ou algum tipo de gordura, porque as superfícies são antiaderentes')],
    [('8935',3.8),('8937',0.4),('8938',3.6)])
own('8942',0.90,2.16)
br('8945',6.6,1.6)
own('8934',4.58,10.72); own('8934',13.25,14.15); own('8936',21.36,24.72)
SUBS=[('8868',0.04,1.36,'Uma das coisas que nós temos'),('8868',1.36,3.10,'mais dificuldade em organizar'),('8868',3.10,4.42,'são os pequenos-almoços'),
      ('8907',13.82,15.44,'Por último, vamos ao clássico,'),('8907',15.44,16.24,'madalenas'),
      ('8918',17.45,18.60,'Tapamos.'),('8918',18.60,20.40,'Felizmente esta taça tem tampa'),
      ('8942',0.90,2.16,'isto não agarra mesmo'),
      ('8934',4.58,6.34,'A melhor parte é que por cada 20 €'),('8934',6.34,7.56,'em compras no Continente,'),('8934',7.56,8.90,'vocês recebem um selo'),('8934',8.90,10.72,'que depois podem usar para'),
      ('8934',13.25,14.15,'obter esta coleção'),
      ('8936',21.36,23.30,'E lembrem-se que a melhor forma de cozinhar'),('8936',23.30,24.72,'é ao nosso jeito')]
LAB=[('8873','FORMA DE MUFFINS'),('8900','FORMA RETANGULAR'),('8903','FORMA DE BOLO INGLÊS'),('8908','FORMA AOS QUADRADINHOS'),('8918','TAÇA COM TAMPA')]
TITLES=[('mini hambúrgueres','8873','8875'),('granola','8883','8887'),('pão de forma','8903','8903'),('madalenas','8907','8908')]
