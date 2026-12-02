# v2 (2026-12-02 22:1x): pilha sem os dois planos vazios, acaba na taça (8804); mais processo do frango e da torta; frango fora do forno
STACK=[2.09,6.13,16.67,29.98,34.71,42.89,48.46,62.6]
SL=0.27; SR=0.15
EDL=[('8801',0.00,3.50,'own'),
     ('8802',5.98,8.32,'own')]
EDL+=[('8803',t-SL,t+SR,'own') for t in STACK]
EDL+=[('8804',1.53,2.45,'own'),          # última taça pousada em cima
      # frango
      ('8806',3.38,4.92,'own'),          # "e é tudo feito no forno para,"
      ('8808',4.0,4.8,'mute'),           # cortar pimento
      ('8809',10.0,10.8,'mute'),         # cortar pimento
      ('8810',6.0,6.8,'mute'),           # descascar cenoura
      ('8811',30.0,30.7,'own'),          # cortar cenoura
      ('8812',1.5,2.2,'own'),            # cortar curgete
      ('8813',27.0,27.7,'own'),          # cortar milho
      ('8815',3.0,3.7,'own'),            # cenoura na forma
      ('8815',21.0,21.7,'own'),          # pimento na forma
      ('8815',27.6,28.3,'own'),          # milho na forma
      ('8817',2.0,2.7,'own'),            # temperar os legumes
      ('8820',19.8,20.6,'own'),          # tirar manteiga aromatizada
      ('8820',27.0,27.8,'own'),          # manteiga entre a pele e a carne
      ('8820',56.0,56.8,'own'),          # manteiga entre a pele e a carne
      ('8820',67.0,67.8,'own'),          # espalhar a marinada
      ('8820',100.2,101.0,'own'),        # levantar o frango
      ('8820',130.0,130.8,'own'),        # frango no cone
      ('8822',1.55,2.45,'own'),          # "Feito."
      # torta
      ('8824',0.16,2.08,'own'),          # "Vamos passar para a nossa"
      ('8824',2.68,3.88,'own'),          # "torta de batata."
      ('8825',6.0,6.8,'own'),            # laminar a batata (acessório em cima da taça)
      ('8826',4.0,4.7,'own'),
      ('8826',9.0,9.7,'own'),
      ('8829',14.08,15.50,'own'),        # "forma desmontável"
      ('8831',5.8,6.4,'own'),            # ovos
      ('8833',1.3,1.9,'own'),            # farinha
      ('8836',1.0,1.6,'own'),            # leite
      ('8837',2.0,2.6,'own'),            # batedor
      ('8838',3.0,3.7,'own'),            # batata na massa
      ('8839',1.0,1.8,'own'),            # envolver a batata no ovo
      ('8839',12.6,13.4,'own'),
      ('8839',25.0,25.9,'mute'),         # pôr as batatas na forma
      ('8839',37.8,38.7,'mute'),
      ('8841',2.0,2.9,'mute'),           # pôr o queijo
      ('8841',6.5,7.4,'mute'),
      ('8840',12.26,16.42,'own'),        # "e não precisamos utilizar gordura nenhuma porque as formas são antiaderentes"
      ('8842',2.0,2.6,'own'),            # resto do recheio
      # resultado
      ('8851',0.2,1.4,'own'),            # frango fora do forno
      ('8852',0.4,1.2,'own'),
      ('8855',1.6,3.2,'own')]
def ix(c,a): return next(k for k,e in enumerate(EDL) if e[0]==c and abs(e[1]-a)<1e-6)
# voz por cima: (clip, in, out, índice do pedaço onde começa, atraso, legenda)
VO=[('8806',5.02,6.14,ix('8808',4.0),0.05,'uma vez lá dentro,'),
    ('8806',6.82,7.96,ix('8808',4.0),1.25,'ficarmos com as mãos livres'),
    ('8840',8.70,10.80,ix('8839',25.0),0.05,'colocamos uma camada de batata'),
    ('8840',10.84,12.20,ix('8839',25.0),2.17,'e depois uma camada de queijo')]
