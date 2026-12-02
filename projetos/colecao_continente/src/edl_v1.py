# (clip, in, out, audio)  audio: 'own' = som do clip, 'mute' = sem som (voz por cima)
STACK=[2.09,6.13,16.67,23.38,25.96,29.98,34.71,42.89,48.46,62.6]
SL=0.27; SR=0.15   # cada pedaço: 0,30 s antes da pancada, 0,17 s depois
EDL=[('8801',0.00,3.50,'own'),
     ('8802',5.98,8.32,'own')]
EDL+=[('8803',t-SL,t+SR,'own') for t in STACK]
EDL+=[('8804',1.53,2.45,'own'),          # taça pousada em cima
      ('8805',17.80,18.75,'own'),        # espreita por trás da pilha (pancada 18,13)
      # frango
      ('8806',3.38,4.92,'own'),          # "e é tudo feito no forno para,"
      ('8809',33.0,33.8,'mute'),         # cortar pimento
      ('8810',6.0,6.8,'mute'),           # descascar cenoura
      ('8811',27.0,27.8,'mute'),         # cortar milho
      ('8815',3.0,3.7,'own'),            # cenoura na forma
      ('8818',2.0,2.7,'own'),            # temperar
      ('8820',100.2,101.0,'own'),        # frango no cone
      ('8822',1.55,2.45,'own'),          # "Feito."
      # torta
      ('8824',0.16,2.08,'own'),          # "Vamos passar para a nossa"
      ('8824',2.68,3.88,'own'),          # "torta de batata."
      ('8825',6.0,6.6,'own'),            # mandolina
      ('8829',14.08,15.50,'own'),        # "forma desmontável"
      ('8831',5.8,6.4,'own'),            # ovos
            ('8837',2.0,2.6,'own'),            # batedor
      ('8838',3.0,3.6,'own'),            # batata na massa
      ('8839',30.0,30.6,'own'),          # camadas
      ('8842',2.0,2.6,'own'),            # resto do recheio
      # resultado
      ('8852',0.4,1.2,'own'),
      ('8855',1.6,3.2,'own')]
# voz por cima: (clip, in, out, posição = índice do pedaço onde começa, atraso)
VO=[('8806',5.02,6.14,'8809',0.05),('8806',6.82,7.96,'8809',1.25)]       # "uma vez lá dentro, ficarmos com as mãos livres."
