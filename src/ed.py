def ed(f,*rs):
    t=open(f).read()
    for a,b in rs:
        assert a in t,(f,a); t=t.replace(a,b,1)
    open(f,'w').write(t)
