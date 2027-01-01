# «Representación» en cifra del barón de Bergeyck a Carlos II, 1676

[English version](README.md)

Biblioteca Nacional de España, **Mss/2413, ff. 91r-96v** ([visor, imágenes 94 a 100](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=94)), en la correspondencia del duque de Villahermosa, gobernador de los Países Bajos españoles.

**En pocas líneas.** En 1676 el barón de Bergeyck estaba en Madrid para pedir ayuda al rey. Este papel, en castellano y todo en números, es su petición. Cuenta que Flandes se pierde: los franceses han tomado dos plazas en tres semanas, cobran más de seis millones al año y pueden dejar aisladas Gante y Bruselas. Pide dinero, tropas y que se convenza a Inglaterra de entrar en la guerra. Se ha leído entero solo con la cifra, salvo un centenar de finales de renglón que tapa la encuadernación.

## Qué está comprobado y qué no

- **Comprobado:** la tabla se sacó de los ff. 91r-93r y se cerró en un commit (`caa8f46`). Después se copiaron los ff. 93v-95r. De sus 1.331 signos visibles, la tabla dio valor a 1.328, y el texto se lee de corrido. Los otros tres son «so», que resultó ser «xo» (en «exortacion»), y dos ceros tachados; uno de ellos es en realidad una letra tachada.
- **Comprobado:** ninguna de 1.000 tablas con los mismos valores barajados se acerca a ese resultado. Esta medida se hizo después de leer el texto.
- **Comprobado:** es la cifra de don Francisco de Borja. Andrew Beling [publicó 81 valores](https://github.com/dbourdeau/cyphersolver/tree/main/research/borja_villahermosa_1673) el 7 de diciembre de 2026, casi todos sacados de cartas de 1678 y 1679 con descifrado de la época. No los usamos para leer este papel: nuestra tabla sale solo de la cifra. Comparados después, 79 son iguales, otro es la misma letra (6 = i, y) y el último (28 = V.E.) no sale aquí. **Así que buena parte de la clave ya estaba publicada:** los valores de Beling cubren el 85 % de los signos visibles de este papel. Cuenta en [`resultados/comparacion_beling.json`](resultados/comparacion_beling.json).
- **Comprobado con un descifrado de la época:** el mismo tomo tiene una carta cifrada de Borja (Madrid, 16 de diciembre de 1676, ff. 118r-122r) y, metida dentro, una hoja de otra mano con su descifrado (f. 119r-v). Aplicamos nuestra tabla, sin cambiarla, a los 18 primeros renglones en cifra: 335 de las 345 letras que da son las de la hoja («es cierto que V.E. lo tiene representado todo…»). Quien copió esos renglones ya conocía la tabla y había visto la hoja. De ahí salen dos valores que aquí no aparecen: 28 = V.E. (ya dado por Beling) y 117 = porque. Cuenta en [`resultados/comparacion_borja.json`](resultados/comparacion_borja.json).
- **Comprobado:** de las 1.155 palabras, 1.026 (el 88,8 %) se leen enteras tal como están escritas. Cyphersolver, que no cuenta cuatro palabras en claro y separa tres que nosotros unimos, da 1.022 de 1.154 (88,6 %). En 103 falta alguna letra, tapada por la encuadernación. En 21 hay un descuido de quien cifró, que corregimos. Quedan cinco sin leer o dudosas.
- **Comprobado:** una nota al dorso dice «Decifrado en […] a 16 de Julio 1676». **No hemos encontrado ese descifrado.** Hemos mirado los encabezados de las imágenes 40 a 150; el resto del tomo y los demás tomos, NO VERIFICADO.
- **Inferido:** se escribió entre mediados de mayo y el 16 de julio de 1676. Las dos plazas de Henao serían Condé y Bouchain.
- **Inferido:** 173 = «Olanda». Solo sale una vez.
- **NO VERIFICADO:** ninguna persona experta ha revisado la lectura. Los signos los ha copiado una vez un modelo de IA (Claude); una segunda mirada a unos cincuenta renglones dudosos dejó ocho cambios, anotados con su motivo en [`transcripcion/decisiones_v2.tsv`](transcripcion/decisiones_v2.tsv).
- No hemos encontrado ninguna lectura anterior publicada de este papel.

## Lectura

Entre corchetes, las letras que tapa la encuadernación, suplidas por el sentido. [?] es un hueco sin suplir. La puntuación y las mayúsculas son nuestras. La ç se cifra como c: «fuercas» es «fuerças».

<!-- texto -->
> Señor: Representa mui humilmente el varon de Verghic que el Duque, governador de Flandes, haviendo estado con recelo i previsto desde el principio de el hivierno passado los malos i fatales successos de la entrada en esta campaña, por falta de exercito, socorro i medios proporcionados a las extremas necessidades a que se hallan reducidos aquellos estados i a las fuercas de el enemigo, de que dan fee las repetidas cartas que el Duque ha escrito a vuestra magestad sobre esta materia i la representacion hecha por el dicho varon a sus reales pies en virtud de sus credenci[a]les, haviendo puesto en la notici[a] de vuessa magestad muy por [me]nor la extrema necessida[d] a que havian llegado aquellos [pa]isses, totalmente exa[us]tos i reducidos a summa mis[e]ria por las continuadas [gu]erras de que representaro[n] el teatro en Europa po[r] un siglo entero con va[lo]r i fidelidad tan consta[nte] como es notorio,
>
> i particu[la]rmente los años passado[s], con los alojamientos i sus[te]nto que fueron obligados [a] dar a quatro exercitos, de[ma]s de las contribuciones pa[ga]das a Francia, que annualmen[te] llegan a muchos millones, pade[cie]ndo [la] confiscacion de sus bienes situados en el pais cedido, cuios motibos han occassionado que los campos esten sin cultibarsse, los ganados perdidos, las cassas desmanteladas o quemadas, con que gran numero de familias, de pura necessidad i miseria, passaron de la soberania de vuessa magestad a las de Francia i Olanda, a la total despoblacion de el pais; i como la maior parte de las letras que vuessa magestad ha mandado remmitir a Flandes haian salido infructuossas, protestadas o convertidas en beneficio de los aliados, de manera que no han producido los efectos que aquellos vasallos esperaban de el afecto paternal i de la benignidad de vuessa magestad,
>
> el dicho varon bu[e]lve humilde a sus reales pi[es] a implorar su real clemen[ci]a, representando que haviendo el [e]nemigo tomado dos muy conside[ra]bles fortalecas en la provi[n]cia de Henao en las tres pri[me]ras semanas de esta campa[ña], passa tan adelante que dest[ro]ca, quema i arruina con tal ex[ce]sso de violencia hasta las mi[s]mas entrañas de el pais, que [no] le queda oi un solo pie de ti[er]ra que no pague contribucio[n], i passa de seis millones al a[ño]; lo qual puede dar a temer que [los] habitadores desesperados [pe]rdan el animo, juzgandosse [de]samparados de vuesa magestad [i sa]crificados a la voluntad de un [e]xercito auxiliario muy superi[or] al [de] vuessa magestad, recelando la perdida general de todos, de que esta en evidente peligro, como se lo escrive al dicho varon el jefe pressidente, si vuessa magestad no los soccorre promtamente con remmessas efectibas i proporcionadas a las referidas necessidades,
>
> no pudiendo esperar el duque assistencias considerables del pais, aunque los estados de las provincias se esfuercan para aliviarlo, atento a la singular aficion que le tienen por su valor, grande aplicacion, desinteres i recto govierno; desde que el christianissimo ha passado al centro de las tres principales provincias de Brabante, Flandes i Henau, que hacen mas que las dos tercias partes de todo el pais, con intento, a lo que se reconoce, de conbatir el coracon de el estado i assi occupar con la vi[lla] de Ninone la de Aloste, detener [?] sitiadas las de Gante, Brusselas (y?) de Terramunda, assi e[n] verano como en hivierno, i hacie[n]dosse dueño de el canal i de el ri[o] Esquelda, prevaliendosse a di[cho] efecto de las pequeñas villas i [fu]ertes situados al rededor [la] ciudad de Aloste, para separar [e]nteramente las dichas provi[n]cias, quitandoles toda la com[mu]nicacion por tierra i por a[gua], a impossibilitar todo por este [me]dio el efecto de sus conces[si]ones hordinarias de las assi[s]tencias i subsidios, que es [el] alimento i sustento de el so[lda]do, po[r] la ruina i despoblacion general de el pais;
>
> haciendo assi mismo infructuossa por sus exercitos i nummerossas guarniciones la cobranca i percepcion de las contribuciones de sus subditos, que importarian annualmente muchos millones, como tambien los derechos de las licentas, confiscaciones i de cotissaciones, haviendosse vendido i alienado los dominios de vuessa magestad antes de la entrada de el Duque en este govierno, al tiempo de las guerras antecedentes que han caussado la pressente fatalidad, ruina i destruicion general; haviendo quitado al pais la entera subsistencia, como ha hecho tambien la privacion del commercio, manefacturas i navegacion, i llenandosse de misserias i calamidades; viendosse reduci[do]s los medios de vuessa magesta[d] i los de sus vassallos a tal ex[t]remo que no les queda que contribu[ir] mas que gemidos i suspiros; toda[via] con firme i constante fide[li]dad sacrificando sus vidas [i] hasta la ultima gota de sang[re] para mantenersse i conservars[se] devajo del legitimo i suave do[mini]o de vuessa magestad, su sobe[ra]no principe i monarcha;
>
> aten[to] a lo qual suplica otra vez mui hu[mi]lmente dicho varon se sirva [vu]essa magestad socorrer aque[llo]s estados con medios efec[ti]bos i cantidades proporcio[nada]s a las urgentes necessida[de]s, assi para mantener las gua[rni]ciones i las cortas tropas, como [?] augmen[tar]las, poniendo exercito con que el governador pueda obrar; por de otra manera sera irremediable la perdida, como tiene representado el Duque desde que vuessa magestad le mando se encargasse sus reales armas; i considerar con su alta prudencia si convendria a su real servicio honrrar a los tres consejos colaterales i a los estados de las respectivas provincias de el dicho pais con cartas consolatorias i de exortacion, i de dar a entender mañossamente a los estados de las Provincias Unidas el sentimiento de vuessa magestad de que sus armas auxiliares no haian concurrido al socorro de las placas que se han perdido esta campaña, instandosselo el governador de Flandes; por como tiene representado a vuessa magestad el Duque, no hai [que] fiar en aliados siendo [e]llos superiores, aunque conviene [?] desconfiarlos alli en la fla[que]ca en que se hallan aquellos es[ta]dos; seria peor si de todo nos [a]bandonassen;
>
> insinuando [ta]mbien con todo aprieto a[l re]i de Inglaterra el estado i [e]vidente peligro en que se ha[lla] expuesto dicho pais, passa[n]do los mismos oficios en [es]ta racon con arte i maña co[n lo]s ministros que mas suppo[nen] del Parlamento, de los que tie[ne]n su residencia fija en Lon[d]res, previniendoles que si di[cho] rei queda insensible a las mon[s]truossas conquistas i formi[da]bles fuercas de Francia por mar i po[r] tier[ra], sufriendo que lleguen a redoblarsse con la adquisicion de las diez i siete provincias con la de Borgoña i la de Lorena, que es el orgullo de Francia insaciable i monstruossa, no limitara su codicia en la conquista de todo el norte si sus fuercas llegan al numero de ducientos mil conbatientes i de cien navios de guerra mas de lo que tiene oi con la acquisicion de dichas provincias; de que el rei de Inglaterra puede tener justos recelos si no le previene concurriendo con sus fuercas, a que se inclina bastantemente el Parlamento i aquel pueblo, a apagar un incendio e[n] que su reino con los demas de el norte pudieran estar mui ap[ri]esa en visperas de estar [a]brassados.
<!-- /texto -->

**En castellano de hoy.** El duque de Villahermosa, gobernador de Flandes, ya temía desde el invierno el mal comienzo de esta campaña, porque no tiene ejército ni dinero. El país lleva un siglo siendo el campo de batalla de Europa. Ha tenido que alojar a cuatro ejércitos y además paga a Francia muchos millones al año. Los campos están sin cultivar, las casas quemadas, y muchas familias se han ido a vivir bajo otros soberanos. Casi todo el dinero que mandó el rey no se pudo cobrar o acabó en manos de los aliados.

El enemigo ha tomado dos plazas fuertes en Henao en las tres primeras semanas de campaña y lo arrasa todo. Si no llega dinero de verdad, se puede perder el país entero. Los franceses quieren ocupar Ninove y Aalst para dejar aisladas Gante, Bruselas y Dendermonde y adueñarse del canal y del Escalda. Así nadie podría pagar los impuestos que mantienen a los soldados.

Bergeyck pide al rey dinero para las guarniciones y para formar un ejército. Le propone también cartas de ánimo a los consejos y a los estados del país, y una queja hábil a los holandeses, que no ayudaron a las plazas perdidas. No hay que fiarse de aliados más fuertes, pero sería peor que se fueran del todo. Por último, hay que trabajar en Londres con el rey y con los ministros del Parlamento. Si Francia se queda con las diecisiete provincias, tendrá doscientos mil hombres y cien navíos más, y ningún reino del norte estará a salvo.

La lectura con notas está en [`resultados/lectura_comentada.md`](resultados/lectura_comentada.md); la de renglón a renglón, en [`transcripcion/lectura_palabras.txt`](transcripcion/lectura_palabras.txt).

### Traducción inglesa

<!-- english -->
> Sire: The baron of Bergeyck most humbly represents that the Duke, governor of Flanders, has been fearful and has foreseen since the beginning of last winter the bad and fatal events of the opening of this campaign, for want of an army, help and means in proportion to the extreme needs to which those states are reduced and to the forces of the enemy. This is attested by the repeated letters that the Duke has written to Your Majesty on this matter, and by the representation that the said baron made at your royal feet by virtue of his credentials, when he brought to Your Majesty's notice in full detail the extreme need which those lands had reached, wholly exhausted and reduced to the utmost misery by the continual wars of which they have been the theatre in Europe for a whole century, with courage and loyalty as constant as is well known,
>
> and particularly in past years, with the lodging and upkeep that they were obliged to give to four armies, besides the contributions paid to France, which come to many millions every year, while they suffer the confiscation of their property lying in the ceded country. For these reasons the fields are left untilled, the cattle lost, the houses dismantled or burnt, so that a great number of families, out of sheer need and misery, passed from Your Majesty's sovereignty to those of France and Holland, to the total depopulation of the country. And since most of the bills that Your Majesty has ordered to be sent to Flanders have proved fruitless, protested or turned to the benefit of the allies, so that they have not had the effects which those vassals hoped for from Your Majesty's fatherly affection and kindness,
>
> the said baron returns humbly to your royal feet to implore your royal clemency. He represents that the enemy, having taken two very considerable fortresses in the province of Hainaut in the first three weeks of this campaign, goes so far forward that he destroys, burns and ruins with such excess of violence, into the very bowels of the country, that there is [not] left today a single foot of land that does not pay contribution, and it comes to more than six millions a year. This may give cause to fear that the desperate inhabitants will lose heart, judging themselves forsaken by Your Majesty and sacrificed to the will of an auxiliary army much larger than that of Your Majesty, and dreading the general loss of all. They are in evident danger of it, as the chief president writes to the said baron, if Your Majesty does not help them promptly with real remittances in proportion to the needs described.
>
> The duke cannot expect considerable assistance from the country, although the estates of the provinces strive to relieve him, given the singular affection they have for him because of his courage, great diligence, disinterest and upright government; since the Most Christian King has passed to the centre of the three main provinces of Brabant, Flanders and Hainaut, which make more than two thirds of the whole country, with the intention, as far as can be seen, of attacking the heart of the state and so of occupying, with the town of Ninove, that of Aalst, of keeping [?] besieged those of Ghent, Brussels (and?) Dendermonde, both in summer and in winter, and making himself master of the canal and of the river Scheldt, using for that purpose the small towns and forts around the city of Aalst, to separate the said provinces entirely, taking from them all communication by land and by water, and by this means making impossible the effect of their ordinary grants of assistance and subsidies, which are the food and sustenance of the soldier, through the ruin and general depopulation of the country;
>
> making fruitless as well, by his armies and numerous garrisons, the collection and receipt of the contributions of his subjects, which would amount to many millions every year, and likewise the duties of the *licenten*, confiscations and assessments; Your Majesty's domains having been sold and alienated before the Duke came to this government, at the time of the earlier wars that have caused the present calamity, ruin and general destruction; having taken from the country its whole subsistence, as has also the loss of trade, manufactures and shipping, and filling it with miseries and calamities; the means of Your Majesty and of your vassals being reduced to such an extreme that they have nothing left to contribute but groans and sighs; and yet, with firm and constant loyalty, sacrificing their lives, to the last drop of blood, to maintain and keep themselves under the lawful and gentle rule of Your Majesty, their sovereign prince and monarch.
>
> In view of which the said baron most humbly begs again that Your Majesty be pleased to help those states with real means and amounts in proportion to the urgent needs, both to maintain the garrisons and the few troops, and [?] to increase them, setting up an army with which the governor can act; for otherwise the loss will be beyond remedy, as the Duke has represented ever since Your Majesty ordered him to take charge of your royal arms. And that you consider, in your high prudence, whether it would suit your royal service to honour the three collateral councils and the estates of the respective provinces of that country with letters of comfort and exhortation; and to give the estates of the United Provinces to understand, with skill, Your Majesty's regret that your auxiliary arms have not come to the help of the places lost in this campaign, though the governor of Flanders pressed them to do so. For, as the Duke has represented to Your Majesty, there is no trusting allies when they are the stronger, although it is advisable [?] to distrust them there, given the weakness in which those states find themselves; it would be worse if they abandoned us altogether;
>
> and also to put to the king of England, with all urgency, the state and evident danger to which that country is exposed, and to take the same steps on this matter, with art and skill, with the most influential ministers of the Parliament, among those who have their fixed residence in London, warning them that if the said king remains unmoved by the monstrous conquests and formidable forces of France by sea and by land, and suffers them to be doubled by the acquisition of the Seventeen Provinces, with that of Burgundy and that of Lorraine, the pride of France, insatiable and monstrous, will not limit its greed in the conquest of the whole north, if its forces reach the number of two hundred thousand fighting men and a hundred ships of war more than it has today with the acquisition of the said provinces. Of this the king of England may be justly afraid if he does not forestall it by joining with his forces, to which the Parliament and that people are much inclined, to put out a fire by which his kingdom, with the others of the north, could very soon be on the eve of being consumed.
<!-- /english -->

## La clave

Los números van por filas de cinco: consonante más *a, e, i, o, u*. De 90 a 94 son *ra, re, ri, ro, ru*. Los números bajos son letras sueltas, y los más frecuentes tienen dos o tres signos. Los de tres cifras a partir del 115 son palabras. Además hay sílabas disfrazadas: *da* se lee «va», *ta* se lee «ña», *fi* se lee «is».

<!-- clave -->
| Números | a | e | i | o | u |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 30-34 | 30 = **ba** | 31 = **be** | 32 = **bi** | 33 = **bo** | 34 = **bu** |
| 35-39 | 35 = **ca** | 36 = **ce** | 37 = **ci** | 38 = **co** | 39 = **cu** |
| 40-44 | 40 = **da** | 41 = **de** | 42 = **di** | 43 = **do** | 44 = **du** |
| 45-49 | 45 = **fa** | 46 = **fe** | 47 = **fi** | 48 = **fo** | 49 = **fu** |
| 50-54 | 50 = **ga** | 51 = **ge** | 52 = **gi** | 53 = **go** | 54 = **gu** |
| 55-59 | 55 = **ha** | 56 = **he** | 57 = **hi** | 58 = **ho** | 59 = **hu** |
| 60-64 | 60 = **ja** | 61 = **je** | *62 = ji* | 63 = **jo** | 64 = **ju** |
| 65-69 | 65 = **la** | 66 = **le** | 67 = **li** | 68 = **lo** | 69 = **lu** |
| 70-74 | 70 = **ma** | 71 = **me** | 72 = **mi** | 73 = **mo** | 74 = **mu** |
| 75-79 | 75 = **na** | 76 = **ne** | 77 = **ni** | 78 = **no** | 79 = **nu** |
| 80-84 | 80 = **pa** | 81 = **pe** | 82 = **pi** | 83 = **po** | 84 = **pu** |
| 90-94 | 90 = **ra** | 91 = **re** | 92 = **ri** | 93 = **ro** | 94 = **ru** |
| 95-99 | 95 = **sa** | 96 = **se** | 97 = **si** | 98 = **so** | 99 = **su** |
| 100-104 | 100 = **ta** | 101 = **te** | 102 = **ti** | 103 = **to** | 104 = **tu** |
| 105-109 | 105 = **cha** | *106 = che* | *107 = chi* | 108 = **cho** | *109 = chu* |
| 110-114 | 110 = **lla** | 111 = **lle** | 112 = **lli** | 113 = **llo** | *114 = llu* |
| d + vocal | da = **va** | de = **ve** | di = **vi** | do = **vo** | du = **vu** |

**Letras sueltas:** **a** = 4, 26; **b** = 25; **c** = 24; **d** = 23; **e** = 2, 22; **f** = 21; **g** = 20; **h** = 19; **i** = 6; **l** = 17; **m** = 16; **n** = 15; **o** = 3, 14; **p** = 13; **r** = 11; **s** = 10, n, ø; **t** = 9; **u** = 1, 8; **x** = 7; **z** = 5.

**Otras sílabas:** 85 = **qua**, 86 = **que**, 87 = **qui**, *88 = quo*, xa = **que**, se = **xe**, si = **xi**, so = **xo**, ta = **ña**, to = **ño**, fi = **is**, fo = **os**.

**Palabras:** 115 = **aunque**, 116 = **para**, 119 = **haviendo**, 120 = **como**, 147 = **Duque**, 171 = **Francia**, 172 = **Inglaterra**, 173 = **Olanda (?)**, 178 = **Flandes**.

**Signos que no cuentan:** 170, 179, 180, q, p, a, O. Están al principio, al final y detrás de «Inglaterra». **Sin valor seguro:** una letra tachada del f. 93v, quizá «y».

En negrita, los valores que salen en esta pieza; en cursiva, los que se deducen del orden y aquí no se han visto. El 0 tachado (ø) vale lo mismo que el 10.
<!-- /clave -->

**Cómo se abrió.** Un grupo largo se repetía muchas veces: *du 22 n 95 · 70 51 n 100 23*. Con filas de cinco encaja «vu-e-s-sa ma-ge-s-ta-d», y de ahí salen las filas de la g, la m, la s y la t. El resto salió del contexto de los tres primeros folios.

**Descuidos de quien cifró.** Escribió «mecessidades», «passaror», «suspiris», «samrados» por «desamparados». También confundió signos parecidos: un 1 por un 11, un 24 por un 26. Están todos en [`resultados/recuento_palabras.json`](resultados/recuento_palabras.json).

## Quién era Bergeyck

Jan Baptist van Brouchoven, barón de Bergeyck. Según la [Wikipedia en neerlandés](https://nl.wikipedia.org/wiki/Jan_Baptist_van_Brouchoven), el gobernador lo mandó a Madrid en enero de 1676 para explicar al rey el mal estado del ejército de Flandes, y en agosto lo nombraron enviado extraordinario en Londres. Encaja con este papel, que cita una petición anterior y propone insistir en Londres. Que sea la misma persona es **inferido**: el papel solo dice «varon de Verghic» y, al dorso, «Baron de Bergeyck».

## Con qué carta se mandó

**Comprobado: es el papel que Bergeyck mandó a Villahermosa con su carta del 1 de julio de 1676.** Lo preguntó Dan Bourdeau y lo dicen dos cartas del mismo tomo:

- **Bergeyck**, Madrid, 1 de julio (en cifra, [f. 75r](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=78) y siguientes; en claro, [f. 107r](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=110) y siguientes): adjunta «coppie de l'es[crit] ou Memorial que j'ay presenté au Roy», y ha pedido a don Francisco de Borja «de le vouloir faire mettre en chiffre par son secretaire».
- **Borja**, el mismo día ([f. 73r-v](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=76)): queda a su cargo «mandar cifrar el papel ynclusso», para aliviar al secretario del barón. En la posdata: «después de escrita esta ha embiado el varón por el papel cifrado con mi cifra […] y se le he embiado».

Por eso un papel de Bergeyck está en la cifra de Borja, y por eso el dorso dice que se descifró el 16 de julio, quince días después.

## Sus cartas francesas del mismo tomo

El Mss/2413 tiene además cinco cartas suyas en francés con pasajes en otra cifra (ff. 17r, 75r, 208r, 258r e imágenes 268-270). Las cinco tienen su descifrado de la época en el tomo. La tabla sacada de la carta del 22 de octubre de 1676 está en [`analisis/tabla_bergeyck.py`](analisis/tabla_bergeyck.py), y dónde está cada pieza, en [`resultados/donde_esta_cada_carta.md`](resultados/donde_esta_cada_carta.md).

**Cómo funciona esa otra cifra.** Es de la misma familia que la de Borja, pero con otros valores y en francés:

| Signos | Valen | Ejemplo |
|:---|:---|:---|
| 30 a 136, de cinco en cinco | sílabas en a, e, i, o, u | 35 a 39 = *la le li lo lu*; 130 a 134 = *ra re ri ro ru* |
| Vocal y consonante | una letra, o *s* y vocal | `of` = *r*, `uf` = *s*, `eb` = *se* |
| Letras sueltas y 18 a 25 | una letra | `a` = *o*, `e` = *s*, `18` = *a* |
| 154 a 282 | palabras y nombres | 162 Flandes, 241 el Rey, 249 Su Majestad |
| 105, 107, 108 y los mayores de 282 | nada | relleno, casi siempre entre dos frases |

**Comprobado en una carta que no se usó para hacer la tabla.** La tabla sale de la carta del 22 de octubre de 1676 y se cerró el 31 de diciembre de 2026 (commit `aecd596`). Al día siguiente la aplicamos a dos trozos de la del 1 de julio (ff. 75v-76r, 175 signos). De las 244 letras que da, 234 (el 95,9 %) están, en el mismo orden, en la copia en claro de la época; la mejor de 1.000 tablas barajadas se queda en el 47,8 %. El programa es [`analisis/prueba_1jul1676.py`](analisis/prueba_1jul1676.py). Los signos se copiaron después de ver la copia en claro.

## Cómo se ha hecho

1. Copia de los ff. 91r-93r y tabla sacada solo de la cifra: [`analisis/tabla_representacion.py`](analisis/tabla_representacion.py). Se cerró en el commit `caa8f46`.
2. Copia de los ff. 93v-96v y lectura con la tabla cerrada. La medida: `python3 -I analisis/prueba_apartado.py . quijote.txt`, con resultado en [`resultados/prueba_apartado.json`](resultados/prueba_apartado.json).
3. Comparación con los valores de Beling: `python3 -I analisis/comparar_beling.py . CARPETA`, con los `.tsv` de la suya.
4. Segunda mirada a los renglones dudosos y tabla final: [`analisis/tabla_final.py`](analisis/tabla_final.py).
5. Un programa comprueba que cada renglón de la lectura dice lo mismo que los signos, y cuenta las palabras: `python3 -I analisis/comprobar_lectura.py .`

**Límite.** Quien copió los ff. 93v-96v ya conocía la tabla y entendía el texto mientras copiaba: no es una copia a ciegas.

## Créditos

- Documento: Biblioteca Nacional de España, Mss/2413, CC BY 4.0. Las imágenes se han mirado en su visor; no se reproducen aquí.
- Ochenta y un valores de la misma cifra, publicados antes: Andrew Beling, en [Cyphersolver](https://cyphersolver.com).
- Trabajo de coforfe con ayuda de Claude (Anthropic).
- Licencia: código, MIT ([LICENSE](LICENSE)); textos, transcripciones y tablas, CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Otras cartas de la serie: [cartas-cifradas](https://github.com/coforfe/cartas-cifradas).
