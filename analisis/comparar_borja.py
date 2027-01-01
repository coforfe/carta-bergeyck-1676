"""La tabla final de la «Representación», sin cambios, aplicada al comienzo de la carta de Borja (f. 118r-v), contra la hoja en claro de la época (f. 119r). Uso: python3 -I analisis/comparar_borja.py ."""
import difflib, json, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]); ns = {}; exec((R / "analisis/tabla_final.py").read_text(encoding="utf8"), ns); T = ns["T"]
filas = lambda p: [l for l in (R / p).read_text(encoding="utf8").splitlines() if l and l[0] != "#"]
def llano(s):   # u/v, i/y, ç/c, letras dobles y h muda no cuentan como diferencia
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
    s = re.sub(r"[^a-z]", "", s.replace("ñ", "n")).replace("v", "u").replace("y", "i").replace("z", "c").replace("h", ""); return re.sub(r"(.)\1", r"\1", s)
sin, tot, sal = {}, 0, []
for l in filas("transcripcion/borja_f118_comienzo.txt"):
    o = ""
    for s in l.split("."):
        if s == "?": continue
        if s == "remmiti": o += s; continue
        tot += 1
        if s in T: o += re.sub(r"[<>?]", "", T[s])
        else: sin[s] = sin.get(s, 0) + 1; o += "·"
    sal.append(o)
a, b = llano("".join(sal)), llano(" ".join(filas("transcripcion/borja_f119_claro.txt")))
ig = sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
r = {"signos_visibles": tot, "sin_valor_en_la_tabla": sin, "letras_descifradas": len(a), "iguales_en_la_hoja": ig, "parte": round(ig / len(a), 3), "lectura": sal}
(R / "resultados/comparacion_borja.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); print(json.dumps(r, ensure_ascii=False, indent=1))
