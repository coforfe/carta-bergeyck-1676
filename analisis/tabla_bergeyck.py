"""Tabla de la cifra Bergeyck - Villahermosa (1676), version 1, CERRADA el 31-12-2026.
Sale solo de la carta del 22-10-1676 (Mss/2413 ff. 208-212) y su descifrado de la epoca (ff. 204-207),
mas los nombres que el propio Bergeyck da en claro en el f. 107r. Ya vistos, ANTES de cerrar, los renglones
cifrados del f. 17r (carta del 3-6-1676): no cuentan como prueba. El resto de esa carta (ff. 17v-20v) no se ha copiado."""
VISTO = {}
FILA = {}   # valores que nadie ha visto: salen de completar la fila
def fila(ini, silabas, vistos):
    for k, s in enumerate(silabas.split()):
        (VISTO if ini + k in vistos else FILA)[str(ini + k)] = s
fila(18, "a b c d e f g h", {18,19,20,21,22,23,24})
fila(30, "ba be bi bo bu", {30,31,32,33})
fila(35, "la le li lo lu", {35,36,37,38,39})
fila(40, "ta te ti to tu", {40,41,42,43})
fila(45, "an en in on un", {46,47,48})
fila(50, "ca ce ci co cu", {50,51,52,53,54})
fila(55, "ma me mi mo mu", {55,56,57,58,59})
fila(60, "va ve vi vo vu", {60,61,62,63})
fila(65, "as es is os us", {65,66,67,69})
fila(70, "da de di do du", {70,71,72,73,74})
fila(75, "na ne ni no nu", {75,76,77,78,79})
fila(85, "cha che chi cho chu", {85,87,88})
fila(90, "fa fe fi fo fu", {90,91,92,93})
fila(95, "pa pe pi po pu", {95,96,97,98,99})
fila(110, "ga ge gi go gu", {110,111,113})
fila(115, "qua que qui quo", {115,116,117,118})
fila(120, "ya ye yi yo yu", {121})
fila(125, "ha he hi ho hu", {125,126,127,128})
fila(130, "ra re ri ro ru", {130,131,132,133})
fila(135, "ja je ji jo ju", {136})
VISTO.update({"1":"l","14":"le","105":"","107":"",
 "a":"o","b":"p","d":"r","e":"s","f":"t","g":"u","h":"x","l":"y","n":"i","o":"a","p":"e","r":"n","s":"s","t":"u",
 "ab":"sa","eb":"se","ib":"si","ob":"so","ub":"su","ic":"il",
 "ad":"i","id":"l","od":"m","ud":"n","ue":"u",
 "af":"o","ef":"p","if":"q","of":"r","uf":"s","ag":"t","eg":"u","ig":"x","og":"y","ug":"z",
 "eh":"e","ih":"f","oh":"g","ai":"i","ei":"a","oi":"d","ui":"c","al":"i","il":"l","ol":"m","ul":"n",
 "as":"[V.E.]","us":"[Conseil]","ur":"[Connestable]","az":"[campagne]","oz":"[Dieu]",
 "162":"[Flandre]","163":"[general]","166":"[frontiere]","172":"[guerre]","173":"[garnison]","175":"[Hollande]","195":"[Liege]",
 "204":"[Marquis]","226":"[ordre]","228":"[Orange]","229":"[Prince]","234":"[proposition]","237":"[personne]","241":"[Roy]",
 "243":"[resolution]","249":"[S.M.]","256":"[Sr]","269":"[Valenzuela]","270":"[Valenzuela]","282":"[Eguia]",
 "271":"[Borja]","272":"[Borja]","273":"[Henriquez]","274":"[Henriquez]","275":"[Medellin]","276":"[Don Juan]","277":"[Don Juan]",
 "278":"[Mejorada]","279":"[Mejorada]","280":"[Osuna]","281":"[Osuna]","154":"[Estat]"})
FILA.update({"ac":"al","ec":"el","oc":"ol","uc":"ul","ed":"k","ah":"d","uh":"h","el":"k"})
TABLA = {**FILA, **VISTO}
