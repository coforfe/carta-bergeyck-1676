"""Escribe la clave en los dos README, entre las marcas <!-- clave --> y <!-- /clave -->, y copia el texto y la traducción. No se corrige a mano.
Uso: python3 -I analisis/clave_en_readme.py ."""
import re, sys; sys.dont_write_bytecode = True
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); from tabla_final import T, FILAS, LETRAS, SILABAS, PALABRAS, NULOS, V
us = {g for l in (R / "transcripcion/representacion_v2.txt").read_text(encoding="utf8").splitlines() if l and l[0] not in "#@" for g in re.split(r"[.|]", l)}
c = lambda s, v: f"{s} = **{v}**" if s in us else f"*{s} = {v}*"
def bloque(es):
    t = lambda a, b: a if es else b
    o = [t("| Números | a | e | i | o | u |", "| Numbers | a | e | i | o | u |"), "|" + ":---:|" * 6]
    for n, k in FILAS: o.append(f"| {n}-{n+4} | " + " | ".join(c(str(n + i), k + v) for i, v in enumerate(V)) + " |")
    o.append("| d + " + t("vocal", "vowel") + " | " + " | ".join(c("d" + v, "v" + v) for v in V) + " |")
    o += ["", t("**Letras sueltas:** ", "**Single letters:** ") + "; ".join(f"**{l}** = " + ", ".join(s if s in us else f"*{s}*" for s in ss) for l, ss in LETRAS.items()) + ".", "",
          t("**Otras sílabas:** ", "**Other syllables:** ") + ", ".join(c(s, v) for s, v in SILABAS.items() if s[0] != "d") + ".", "",
          t("**Palabras:** ", "**Words:** ") + ", ".join(c(s, v.replace("?", " (?)")) for s, v in PALABRAS.items()) + ".", "",
          t("**Signos que no cuentan:** ", "**Signs without value (nulls):** ") + ", ".join(NULOS) + t(". Están al principio, al final y detrás de «Inglaterra». **Sin valor seguro:** una letra tachada del f. 93v, quizá «y».", ". They stand at the beginning, at the end and after «Inglaterra». **No certain value:** a crossed-out letter on f. 93v, perhaps «y»."), "",
          t("En negrita, los valores que salen en esta pieza; en cursiva, los que se deducen del orden y aquí no se han visto. El 0 tachado (ø) vale lo mismo que el 10.", "Bold: values that occur in this paper. Italic: values implied by the order and not seen here. The crossed 0 (ø) has the same value as 10.")]
    return "\n".join(o)
lc = (R / "resultados/lectura_comentada.md").read_text(encoding="utf8"); par = lambda m: re.search(f"<!-- {m} -->\n(.*?)\n<!-- /{m} -->", lc, re.S).group(1)
cita = lambda s: "\n".join("> " + l if l else ">" for l in s.split("\n"))
for f, es in (("README.es.md", True), ("README.md", False)):
    p = R / f; s = p.read_text(encoding="utf8")
    for m, b in (("clave", bloque(es)), ("texto", cita(par("texto"))), ("english", cita(par("english")))):
        assert f"<!-- {m} -->" in s, (f, m); s = re.sub(f"<!-- {m} -->.*?<!-- /{m} -->", lambda _: f"<!-- {m} -->\n{b}\n<!-- /{m} -->", s, flags=re.S)
    p.write_text(s, encoding="utf8")
