"""python3 -I analisis/leer.py ARCHIVO : pasa la tabla cerrada por una copia. Mayusculas = trozo en claro; <x> = signo sin valor."""
import sys, os, importlib.util
aqui = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("t", os.path.join(aqui, sys.argv[2] if len(sys.argv) > 2 else "tabla_bergeyck.py"))
t = importlib.util.module_from_spec(sp); sp.loader.exec_module(t)
n = con = 0
for l in open(sys.argv[1], encoding="utf-8"):
    l = l.rstrip("\n")
    if not l or l[0] in "#@": print(l); continue
    if l.startswith("claro:"): print("   {" + l[6:].strip() + "}"); continue
    s = []
    for x in l.split():
        if x == "[..]": s.append("[..]"); continue
        if x.startswith("="): s.append(x[1:]); continue
        d = x.rstrip("?"); n += 1
        if d in t.TABLA: con += 1; s.append((t.TABLA[d] or "·") + ("?" if x != d else ""))
        else: s.append("<" + d + ">")
    print("  ", " ".join(s))
print("signos", n, "con valor", con, round(100 * con / max(n, 1), 1), "%")
