"""Compara la tabla cerrada (v2) con todos los valores publicados por Andrew Beling.
Uso: python3 -I analisis/comparar_beling.py . CARPETA   (CARPETA = copia de los .tsv de research/borja_villahermosa_1673)
Los valores que Beling apoya solo en el contexto de la carta de 1673 se cuentan aparte."""
import json, re, sys
from pathlib import Path
R, B = Path(sys.argv[1]), Path(sys.argv[2])
ns = {}; exec((R / "analisis/tabla_representacion.py").read_text(encoding="utf8"), ns); T = ns["T"]
docu, ctx = {}, {}
def pon(d, s, v):
    if d.get(s, v) != v: raise SystemExit(f"Beling da dos valores a {s}: {d[s]} y {v}")
    d[s] = v
for p in sorted(B.rglob("*.tsv")):
    f = [l.split("\t") for l in p.read_text(encoding="utf8").splitlines() if l.strip()]
    c = f[0]
    if "groups" in c and "units" in c and "clear_folio" in c:
        for x in f[1:]:
            for s, v in zip(x[c.index("groups")].split(), x[c.index("units")].split()): pon(docu, s, v)
    elif c[:2] == ["group", "value"]:
        for x in f[1:]: pon(ctx if "basis" in c and x[c.index("basis")] == "context" else docu, x[0], x[1])
todo = {**ctx, **docu}
limpio = lambda s: re.sub(r"[\[\]<>]", "", s) if s else s
iguales = sorted((s for s in todo if limpio(T.get(s)) == todo[s]), key=lambda s: (len(s), s))
distintos = {s: [todo[s], limpio(T.get(s))] for s in sorted(todo) if s not in iguales}
sg = [s for l in (R / "transcripcion/representacion_v2.txt").read_text(encoding="utf8").splitlines() if l and l[0] not in "#@" for s in re.split(r"[.|]", l) if s and "?" not in s]
r = {"valores_beling": len(todo), "con_descifrado_de_epoca": len(docu), "solo_contexto": sorted(set(ctx) - set(docu)), "iguales": len(iguales), "distintos_beling_aqui": distintos,
     "signos_distintos_en_la_pieza": len(set(sg)), "de_ellos_en_beling": sum(s in todo for s in set(sg)), "signos_visibles": len(sg), "de_ellos_con_valor_en_beling": sum(s in todo for s in sg)}
(R / "resultados/comparacion_beling.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
print(json.dumps(r, ensure_ascii=False, indent=1))
