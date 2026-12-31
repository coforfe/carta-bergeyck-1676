import sys,os
raiz=sys.argv[1]; arch=sys.argv[2]
ns={}; exec(open(os.path.join(raiz,sys.argv[3] if len(sys.argv)>3 else 'analisis/tabla_representacion.py')).read(),ns); T=ns['T']
import collections; falta=collections.Counter(); tot=0
for l in open(os.path.join(raiz,arch)):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    if l[0]=='@': print('\n'+l); continue
    o=[]
    for w in l.split('|'):
        s=''
        for g in w.split('.'):
            if not g: continue
            tot+=1
            if g in T: s+=T[g]
            else: s+='<'+g+'>'; falta[g]+=1
        o.append(s)
    print(' '.join(o))
print(tot,sum(falta.values()),falta.most_common())
