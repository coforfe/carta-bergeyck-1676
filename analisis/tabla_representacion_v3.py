# v3 (despues de leer todo; la v2 cerrada esta en tabla_representacion.py). Tabla de la "Representacion" del f. 91 (Mss/2413). Sacada solo de la cifra: "vuessa magestad" y filas de cinco.
V='aeiou'
T={}
def fila(ini,c): 
    for k,v in enumerate(V): T[str(ini+k)]=c+v
for ini,c in [(30,'b'),(35,'c'),(40,'d'),(45,'f'),(50,'g'),(55,'h'),(60,'j'),(65,'l'),(70,'m'),(75,'n'),(80,'p'),(90,'r'),(95,'s'),(100,'t')]: fila(ini,c)
T.update({'85':'qua','86':'que','87':'qui','88':'quo','da':'va','de':'ve','di':'vi','do':'vo','du':'vu',
 '2':'e','22':'e','3':'o','14':'o','4':'a','6':'i','26':'a','10':'s','n':'s','11':'r','15':'n','17':'l','13':'p','23':'d','24':'c','9':'t','xa':'que','20':'g'})

# Valores sacados del contexto en los ff. 91r-93r
fila(105,'ch'); fila(110,'ll')
T.update({'5':'z','7':'x','8':'u','1':'u','16':'m','25':'b','21':'f','19':'h','ta':'ña','to':'ño','fi':'is','fo':'os','se':'xe','si':'xi','muy':'muy',
 '115':'[aunque]','116':'[para]','119':'[haviendo]','120':'[como]','147':'[el Duque de Villahermosa?]','171':'[Francia]','173':'[Olanda?]','178':'[Flandes]'})

# Anadido despues de la prueba con texto reservado
T.update({'so':'xo','ø':'s','172':'[Inglaterra]','179':'','180':'','170':'','q':'','p':'','a':'','O':'','147':'[el Duque]','120':'[como]'})
