"""Deux façons de figer la valeur au moment de la création."""

# 1. une valeur par défaut : évaluée au `def` (ou au `lambda`), comme en S1
fs = []
for i in range(3):
    fs.append(lambda i=i: i)
print([f() for f in fs])


# 2. une fabrique : chaque appel crée une nouvelle variable `w`
def times(w):
    return lambda x: w * x


gs = []
for w in (1, 10, 100):
    gs.append(times(w))
print([g(1) for g in gs])
