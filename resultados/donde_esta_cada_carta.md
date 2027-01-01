# Dónde está cada carta (mirado en el visor de la BNE, 31-12-2026)
Tomo 6 = Mss/2413. Imagen N, mitad derecha = f. (N-3) recto; mitad izquierda = f. (N-4) vuelto.

- **Carta del 3 de junio de 1676: ff. 17r-20v, ocho páginas**, francés con mucha cifra. Firma: baron de Bergeyck.
- ¿Tiene traducción de la época? **SÍ (comprobado): ff. 5r-9r (imágenes 8-12)**, «Madrid 3 Juin 1676. Monseigneur, La maladie dont le seigneur Dn Francisco de Borja a este travaille depuis le depart de l'ordinaire precedent…». Está doce folios ANTES de la carta. No se copia: no daría los puntos de una lectura nueva.
- **f. 107r, Madrid, 1 de julio de 1676.** Es otra carta, en claro. En el margen amplía la clave, «avec permission de V.E.»: 269 y 270 don Fernando de Valenzuela; 271 y 272 don Francisco de Borja; 273 y 274 don Juan Henríquez; 275 conde de Medellín; 276 y 277 don Juan de Austria; 278 y 279 marqués de Mejorada; 280 y 281 duque de Osuna. (Comprobado, leído ampliado.) Inferido: la clave original acaba en el 268.
- En esa misma carta Bergeyck dice que ni él ni su secretario ni el de Borja pudieron descifrar más de la mitad de una carta del duque del 10 de junio.
- **Carta del 22 de octubre de 1676 (El Escorial): ff. 208r-212r en cifra (imágenes 213-217); traducción de la época en ff. 204r-207r (imágenes 209-212).** De esta pareja sale la clave (`analisis/tabla_bergeyck.py`).
- **Tercera carta de Bergeyck en cifra, noviembre de 1676: ff. 258r-261r (imágenes 263-266).** Traducción de la época desde el f. 262r (imagen 267 derecha). Comprobado.
- **Cuarta, firmada por Bergeyck: imágenes 268 derecha a 270 izquierda.** Los dos bloques en cifra están tachados y con su descifrado al margen. Comprobado.
- **Conclusión: las cuatro cartas francesas en cifra de Bergeyck en este tomo ya se descifraron en su época y la copia se conserva.**
- f. 3r-v (imágenes 6-7): cifra del Condestable (letras y números). Descifrado de la época en el f. 1r (imagen 4 derecha), mismo comienzo. Comprobado.
- f. 252r-v (imágenes 257-258): Loeches, 18 de noviembre de 1676, firma «El Conde de Monterrey» (firma: inferido). Cifra corta. No se ha visto su descifrado.

## La «Representación», ff. 91r-96v (imágenes 94 derecha a 100 izquierda), toda en cifra
- Dorso, f. 96v: «Representación hecha a Su Mag.d por el Baron de Bergeyck sobre el estado y necesidad del pais baxo. Decifrado en H[…] a 16 de Julio 1676» (lugar: NO VERIFICADO). Luego se descifró entonces.
- **¿Se conserva ese descifrado? No lo hemos encontrado** en el tomo entre las imágenes 40 y 150 (vistos los encabezados de todas). El resto del tomo y los demás tomos: NO VERIFICADO.
- Leída entera con una tabla sacada solo de la cifra. Punto de entrada: el grupo repetido du.22.n.95.70.51.n.100.23 = «vu-e-s-sa ma-ge-s-ta-d» y las filas de cinco.
- Prueba: la tabla v2 se cerró en el commit caa8f46 con los ff. 91r-93r; en los ff. 93v-95r, no copiados hasta entonces, da valor a 1.328 de los 1.331 signos visibles (los otros: «so» = xo, y dos ceros tachados, uno de los cuales es una letra tachada) y se lee de corrido. Corregido el 1-1-2027: antes decía «todos menos uno».
- Faltan unos 100 finales de línea en los vueltos, dentro del pliegue de la encuadernación; ampliar no los recupera.
- **Es la cifra de don Francisco de Borja.** Andrew Beling publicó el 7-12-2026 81 valores de ella, casi todos de cartas de 1678 y 1679 con descifrado de la época (Cyphersolver, research/borja_villahermosa_1673). Comparados después de cerrar la nuestra: 79 iguales, uno es la misma letra (y / i) y 28 = V.E. no sale aquí. Corregido el 1-1-2027: antes decía 30 valores, porque solo habíamos mirado uno de sus archivos.

## Más piezas en la misma cifra, sin leer
- **Borja, ff. 118r-v y 121r-122r (imágenes 124-128)**, Madrid, 16 de diciembre de 1676, con firma «Fran.co de Borja». **Tiene descifrado de la época: f. 119r-v (imágenes 125 derecha y 126 izquierda)**, comprobado el 1-1-2027 (`comparacion_borja.json`). No daría los puntos de una lectura nueva.
- **Carta desde el f. 31r (imagen 44 derecha) hasta la imagen 47**, mismo saludo («Sobrino y S.r mio»); firma por mirar.
- Condestable, ff. 139r-141r (imágenes 145-147): por mirar si está en `condestable1675`.

## Añadido el 1-1-2027: ff. 73 a 76 (imágenes 76 a 79)
- **f. 73r-74r:** don Francisco de Borja a Villahermosa, Madrid, 1 de julio de 1676, casi toda en claro, con algunos renglones en cifra tachados y su descifrado encima. Habla del papel del barón «cifrado con mi cifra».
- **ff. 75r en adelante:** carta de Bergeyck a Villahermosa, «Madrid 1.er de Juillet 1676», en francés y con mucho texto en su propia cifra. Es la quinta en esa cifra. En el margen del f. 75r, también en cifra, están las ampliaciones de la clave del 269 al 281. El f. 107r y siguientes son su copia en claro (comprobado: mismo comienzo, y «Mon.r D. fr.co de Borja» donde la cifra pone 256 73 ud 23 130 ul 52 e 53 71 33 of 106 135). En el f. 107v dice que adjunta copia del memorial presentado al Rey, y en el 108r, que pidió a Borja que se lo cifrase: es la «Representación» de los ff. 91r-96v.
