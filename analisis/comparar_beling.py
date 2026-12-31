"""Compara la tabla cerrada (v2) con los 30 valores publicados por Andrew Beling. Uso: python3 -I analisis/comparar_beling.py . expanded_1678_key.tsv"""
import sys
from pathlib import Path
R = Path(sys.argv[1]); ns = {}; exec((R / "analisis/tabla_representacion.py").read_text(encoding="utf8"), ns); T = ns["T"]
f = [l.split("\t")[:2] for l in Path(sys.argv[2]).read_text(encoding="utf8").splitlines()[1:] if l.strip()]
ig = [g for g, v in f if T.get(g) == v]; di = [(g, v, T.get(g)) for g, v in f if T.get(g) != v]
print(len(f), "valores;", len(ig), "iguales; distintos (signo, Beling, aquí):", di)
