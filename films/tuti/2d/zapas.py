"""kadrlar.py dagi qo'shimcha buyumlar uchun belgilar"""
def parrot(loc, rz=0, sc=.8, **k): return ('parrot', dict(at=loc, rz=rz, sc=sc, **k))
def light(*a, **k): return None
def mat(*a, **k): return None
def tube(P, *a): return ('beam', P)
def box(*a, **k): return None
def wall_with_arch(*a): return ('archwall', a)
