"""Prueba con texto apartado: la tabla v2, cerrada en el commit caa8f46 con los ff. 91r-93r, aplicada a los ff. 93v-95r, copiados despues.
Mide si el resultado parece castellano (secuencias de cuatro letras del Quijote) frente a 1.000 tablas con los mismos valores barajados.
Uso: python3 -I analisis/prueba_apartado.py . RUTA_QUIJOTE.txt"""
import collections, json, math, random, re, sys, unicodedata
from pathlib import Path
SEED = 20286760; R = Path(sys.argv[1])
ns = {}; exec((R / "analisis/tabla_representacion.py").read_text(encoding="utf8"), ns); T = ns["T"]
norm = lambda s: re.sub("[^a-zñ]", "", "".join(c if c == "ñ" else unicodedata.normalize("NFD", c)[0] for c in s.lower()).replace("v", "u").replace("j", "i").replace("y", "i"))
q = norm(Path(sys.argv[2]).read_text(encoding="utf8")); C4 = collections.Counter(q[i:i+4] for i in range(len(q) - 3)); C3 = collections.Counter(q[i:i+3] for i in range(len(q) - 2))
sg = [g for l in (R / "transcripcion/representacion_f93v-95r_v1.txt").read_text(encoding="utf8").splitlines() if l and l[0] not in "#@" for g in re.split(r"[.|]", l) + ["\n"] if g]
def nota(t):
    s = n = 0
    for trozo in "".join("\n" if g == "\n" else norm(t[g]) if g in t and t[g][0] != "[" else "\n" for g in sg).split("\n"):
        for i in range(len(trozo) - 3): s += math.log((C4[trozo[i:i+4]] + .1) / (C3[trozo[i:i+3]] + 2.7)); n += 1
    return s / n
usados = sorted(g for g in T if g in set(sg) and T[g][0] != "["); vis = [g for g in sg if g != "\n" and not g.endswith("?")]
real = nota(T); rnd = random.Random(SEED); az = []
for _ in range(1000):
    v = [T[g] for g in usados]; rnd.shuffle(v); az.append(nota({**T, **dict(zip(usados, v))}))
r = dict(semilla=SEED, signos=len([g for g in sg if g != "\n"]), visibles=len(vis), sin_valor=dict(collections.Counter(g for g in vis if g not in T)), con_valor=round(sum(g in T for g in vis) / len(vis), 4), nota_tabla=round(real, 3), nota_barajadas_media=round(sum(az) / 1000, 3), nota_barajadas_mejor=round(max(az), 3), barajadas_iguales_o_mejores=sum(a >= real for a in az))
(R / "resultados/prueba_apartado.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8"); print(json.dumps(r, ensure_ascii=False))
