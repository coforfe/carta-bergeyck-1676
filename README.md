# The baron of Bergeyck's «Representation» in cipher to Charles II of Spain, 1676

[Versión en español](README.es.md)

Biblioteca Nacional de España, **Mss/2413, ff. 91r-96v** ([viewer, images 94 to 100](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=94)), in the correspondence of the Duke of Villahermosa, governor of the Spanish Netherlands.

**In a few lines.** In 1676 the baron of Bergeyck was in Madrid to ask the king for help. This paper, in Spanish and entirely in numbers, is his petition. It says that Flanders is being lost: the French have taken two fortresses in three weeks, they collect more than six millions a year, and they can cut off Ghent and Brussels. He asks for money, for troops, and for England to be won over to the war. It has been read whole from the cipher alone, except for about a hundred line ends hidden in the binding.

## What is checked and what is not

- **Checked:** the table was built from ff. 91r-93r and closed in a commit (`caa8f46`). Folios 93v-95r were copied afterwards. Of their 1,331 visible signs, the table gave a value to 1,328, and the text reads on without a break. The other three are «so», which turned out to be «xo» (in «exortacion»), and two crossed zeros, one of which is in fact a crossed-out letter.
- **Checked:** none of 1,000 tables with the same values shuffled comes near that result. This was measured after the text had been read.
- **Checked:** it is the cipher of Don Francisco de Borja. Andrew Beling [published 81 values](https://github.com/dbourdeau/cyphersolver/tree/main/research/borja_villahermosa_1673) on 7 December 2026, nearly all taken from letters of 1678 and 1679 with a decipherment of the time. We did not use them to read this paper: our table comes from the cipher alone. Compared afterwards, 79 are the same, another is the same letter (6 = i, y), and the last (28 = V.E.) does not occur here. **So a good part of the key was already published:** Beling's values cover 85 % of the visible signs of this paper. The count is in [`resultados/comparacion_beling.json`](resultados/comparacion_beling.json).
- **Checked against a decipherment of the time:** the same volume has a letter in cipher by Borja (Madrid, 16 December 1676, ff. 118r-122r) and, tucked inside it, a sheet in another hand with its decipherment (f. 119r-v). We applied our table, unchanged, to the first 18 lines in cipher: 335 of the 345 letters it gives are those of the sheet («es cierto que V.E. lo tiene representado todo…»). Whoever copied those lines already knew the table and had seen the sheet. Two values that do not occur here come from it: 28 = V.E. (already given by Beling) and 117 = porque. The count is in [`resultados/comparacion_borja.json`](resultados/comparacion_borja.json).
- **Checked:** of the 1,155 words, 1,026 (88.8 %) read whole exactly as written. Cyphersolver, which does not count four words in clear and splits three that we join, gives 1,022 of 1,154 (88.6%). In 103 some letters are hidden by the binding. In 21 there is a slip by the person who enciphered, which we correct. Five are unread or doubtful.
- **Checked:** a note on the back says «Decifrado en […] a 16 de Julio 1676» («Deciphered at […] on 16 July 1676»). **We have not found that decipherment.** We looked at the headings of images 40 to 150; the rest of the volume and the other volumes are NOT VERIFIED.
- **Inferred:** it was written between mid-May and 16 July 1676. The two fortresses in Hainaut would be Condé and Bouchain.
- **Inferred:** 173 = «Olanda» (Holland). It occurs only once.
- **NOT VERIFIED:** no expert has reviewed the reading. The signs were copied once by an AI model (Claude); a second look at about fifty doubtful lines led to eight changes, each with its reason in [`transcripcion/decisiones_v2.tsv`](transcripcion/decisiones_v2.tsv).
- We have found no earlier published reading of this paper.

## Reading

In square brackets, the letters hidden by the binding, supplied from the sense. [?] is a gap we do not fill. Punctuation and capitals are ours. The ç is enciphered as c: «fuercas» is «fuerças».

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

### English translation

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

The reading with notes is in [`resultados/lectura_comentada.md`](resultados/lectura_comentada.md); the line-by-line one, in [`transcripcion/lectura_palabras.txt`](transcripcion/lectura_palabras.txt).

## The key

The numbers go in rows of five: a consonant plus *a, e, i, o, u*. From 90 to 94 they are *ra, re, ri, ro, ru*. The low numbers are single letters, and the most frequent letters have two or three signs. Three-figure numbers from 115 on are words. There are also disguised syllables: *da* reads «va», *ta* reads «ña», *fi* reads «is».

<!-- clave -->
| Numbers | a | e | i | o | u |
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
| d + vowel | da = **va** | de = **ve** | di = **vi** | do = **vo** | du = **vu** |

**Single letters:** **a** = 4, 26; **b** = 25; **c** = 24; **d** = 23; **e** = 2, 22; **f** = 21; **g** = 20; **h** = 19; **i** = 6; **l** = 17; **m** = 16; **n** = 15; **o** = 3, 14; **p** = 13; **r** = 11; **s** = 10, n, ø; **t** = 9; **u** = 1, 8; **x** = 7; **z** = 5.

**Other syllables:** 85 = **qua**, 86 = **que**, 87 = **qui**, *88 = quo*, xa = **que**, se = **xe**, si = **xi**, so = **xo**, ta = **ña**, to = **ño**, fi = **is**, fo = **os**.

**Words:** 115 = **aunque**, 116 = **para**, 119 = **haviendo**, 120 = **como**, 147 = **Duque**, 171 = **Francia**, 172 = **Inglaterra**, 173 = **Olanda (?)**, 178 = **Flandes**.

**Signs without value (nulls):** 170, 179, 180, q, p, a, O. They stand at the beginning, at the end and after «Inglaterra». **No certain value:** a crossed-out letter on f. 93v, perhaps «y».

Bold: values that occur in this paper. Italic: values implied by the order and not seen here. The crossed 0 (ø) has the same value as 10.
<!-- /clave -->

**How it was opened.** A long group kept coming back: *du 22 n 95 · 70 51 n 100 23*. With rows of five it fits «vu-e-s-sa ma-ge-s-ta-d» («Your Majesty»), and that gives the rows of g, m, s and t. The rest came from the context of the first three folios.

**Slips by the person who enciphered.** The text has «mecessidades», «passaror», «suspiris», and «samrados» for «desamparados». Similar signs were also mixed up: a 1 for an 11, a 24 for a 26. All are listed in [`resultados/recuento_palabras.json`](resultados/recuento_palabras.json).

## Who Bergeyck was

Jan Baptist van Brouchoven, baron of Bergeyck. According to the [Dutch Wikipedia](https://nl.wikipedia.org/wiki/Jan_Baptist_van_Brouchoven), the governor sent him to Madrid in January 1676 to explain to the king the sorry state of the army in Flanders, and in August he was named envoy extraordinary to London. That fits this paper, which mentions an earlier petition and proposes pressing the matter in London. That it is the same person is **inferred**: the paper only says «varon de Verghic» and, on the back, «Baron de Bergeyck».

## With which letter it was sent

**Checked: it is the paper Bergeyck sent to Villahermosa with his letter of 1 July 1676.** Dan Bourdeau asked, and two letters in the same volume say so:

- **Bergeyck**, Madrid, 1 July (in cipher, [f. 75r](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=78) onwards; in clear, [f. 107r](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=110) onwards): he encloses "coppie de l'es[crit] ou Memorial que j'ay presenté au Roy" (a copy of the paper or Memorial that I presented to the King), and has asked don Francisco de Borja "de le vouloir faire mettre en chiffre par son secretaire" (to have his secretary put it in cipher).
- **Borja**, the same day ([f. 73r-v](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=76)): he will see to "mandar cifrar el papel ynclusso" (having the enclosed paper put in cipher), to relieve the baron's secretary. In the postscript: "después de escrita esta ha embiado el varón por el papel cifrado con mi cifra […] y se le he embiado" (after this was written the baron sent for the paper in my cipher, and I have sent it to him).

That is why a paper of Bergeyck's is in Borja's cipher, and why its back says that it was deciphered on 16 July, fifteen days later.

## His French letters in the same volume

Mss/2413 also has five letters of his in French with passages in another cipher (ff. 17r, 75r, 208r, 258r and images 268-270). All five have their decipherment of the time in the volume. The table taken from the letter of 22 October 1676 is in [`analisis/tabla_bergeyck.py`](analisis/tabla_bergeyck.py), and where each piece is, in [`resultados/donde_esta_cada_carta.md`](resultados/donde_esta_cada_carta.md).

**How that other cipher works.** It is of the same family as Borja's, but with other values and in French:

| Signs | Stand for | Example |
|:---|:---|:---|
| 30 to 136, by fives | syllables in a, e, i, o, u | 35 to 39 = *la le li lo lu*; 130 to 134 = *ra re ri ro ru* |
| Vowel and consonant | one letter, or *s* and a vowel | `of` = *r*, `uf` = *s*, `eb` = *se* |
| Single letters and 18 to 25 | one letter | `a` = *o*, `e` = *s*, `18` = *a* |
| 154 to 282 | words and names | 162 Flanders, 241 the King, 249 His Majesty |
| 105, 107, 108 and those above 282 | nothing | filler, almost always between two phrases |

**Checked in a letter that was not used to make the table.** The table comes from the letter of 22 October 1676 and was closed on 31 December 2026 (commit `aecd596`). The next day we applied it to two pieces of the letter of 1 July (ff. 75v-76r, 175 signs). Of the 244 letters it gives, 234 (95.9 %) are in the clear copy of the time, in the same order; the best of 1,000 shuffled tables reaches 47.8 %. The program is [`analisis/prueba_1jul1676.py`](analisis/prueba_1jul1676.py). The signs were copied after the clear copy had been seen.

## How it was done

1. Copy of ff. 91r-93r and a table taken from the cipher alone: [`analisis/tabla_representacion.py`](analisis/tabla_representacion.py). Closed in commit `caa8f46`.
2. Copy of ff. 93v-96v and reading with the closed table. The measure: `python3 -I analisis/prueba_apartado.py . quijote.txt`, result in [`resultados/prueba_apartado.json`](resultados/prueba_apartado.json).
3. Comparison with Beling's values: `python3 -I analisis/comparar_beling.py . FOLDER`, with the `.tsv` files of that folder.
4. Second look at the doubtful lines, and final table: [`analisis/tabla_final.py`](analisis/tabla_final.py).
5. A program checks that every line of the reading says the same as the signs, and counts the words: `python3 -I analisis/comprobar_lectura.py .`

**Limit.** Whoever copied ff. 93v-96v already knew the table and understood the text while copying: it is not a blind copy.

## Credits

- Document: Biblioteca Nacional de España, Mss/2413, CC BY 4.0. The images were viewed in its viewer; none is reproduced here.
- Eighty-one values of the same cipher, published earlier: Andrew Beling, on [Cyphersolver](https://cyphersolver.com).
- Work by coforfe with the help of Claude (Anthropic).
- Licence: code, MIT ([LICENSE](LICENSE)); texts, transcriptions and tables, CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Other letters of the series: [cartas-cifradas](https://github.com/coforfe/cartas-cifradas).
