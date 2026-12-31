"""Comprueba que la lectura por palabras dice lo mismo que los signos con la tabla final, y cuenta palabras enteras.
Uso: python3 -I analisis/comprobar_lectura.py .   Escribe resultados/recuento_palabras.json y resultados/lectura_seguida.txt"""
import json, re, sys; sys.dont_write_bytecode = True
from pathlib import Path
R = Path(sys.argv[1]).resolve(); sys.path.insert(0, str(R / "analisis")); from tabla_final import T
lee = lambda f: [l for l in (R / f).read_text(encoding="utf8").splitlines() if l and l[0] != "#"]
cif, pal = lee("transcripcion/representacion_v2.txt"), lee("transcripcion/lectura_palabras.txt")
assert len(cif) == len(pal), (len(cif), len(pal))
mal, tot, tap, sin = [], 0, 0, 0
for a, b in zip(cif, pal):
    if a[0] == "@": assert a == b, (a, b); hoja, n = a[1:], 0; continue
    n += 1; m = ""
    for g in re.split(r"[.|]", a):
        if not g: continue
        tot += 1
        if g not in T: assert g.endswith("?"), g; m += "_"; tap += 1
        else: m += T[g]; sin += g == "a/"
    m = re.sub("_+", "_", m).replace(" ", "")
    e = re.sub(r"\S*\{(\w+)\}", r"\1", b.replace("=", "")); e = re.sub(r"\[[^\]]*\]", "_", e).replace("(y?)", "").replace(" ", "")
    if m.rstrip("_") != e.rstrip("_") or ("_" in e and "_" not in m): mal.append((hoja, n, m, e))
for x in mal: print("NO COINCIDE", x)
seg = " ".join(l for l in pal if l[0] != "@").replace("= ", "")
ps = re.findall(r"<[^>]*>|(?:\[[^\]]*\]|\{[^}]*\}|[^\s\[\]{}<>])+", seg)
sup = [p for p in ps if "[" in p and p != "[?]"]; des = [p for p in ps if "{" in p and "[" not in p]; nada = [p for p in ps if p in ("[?]", "(y?)", "<Olanda?>")]
ent = len(ps) - len(sup) - len(des) - len(nada)
r = dict(signos=tot, tapados=tap, visibles=tot - tap, visibles_sin_valor=sin, palabras=len(ps), enteras=ent, parte=round(ent / len(ps), 4), con_letras_suplidas=len(sup), con_descuido_corregido=len(des), sin_leer_o_dudosas=nada, descuidos=des, renglones_que_no_coinciden=len(mal))
(R / "resultados/recuento_palabras.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
(R / "resultados/lectura_seguida.txt").write_text(seg + "\n", encoding="utf8")
print(json.dumps({k: v for k, v in r.items()}, ensure_ascii=False, indent=1))
# la lectura puntuada tiene que llevar las mismas palabras
lc = (R / "resultados/lectura_comentada.md").read_text(encoding="utf8"); lc = re.search(r"<!-- texto -->(.*?)<!-- /texto -->", lc, re.S).group(1)
A = re.sub(r"\{\w+\}", "", seg.replace("<Duque>", "el Duque").replace("el el Duque", "el Duque").replace("Olanda?", "Olanda"))
nz = lambda s: re.sub(r"[^\w\s\[\]?()]", "", s.replace("[?]", "[X]").replace("(y?)", "(yX)")).lower().split()
a, b = nz(A), nz(lc); dif = [(i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y][:5]
print("lectura puntuada:", "igual" if a == b else ("DISTINTA", len(a), len(b), dif))
