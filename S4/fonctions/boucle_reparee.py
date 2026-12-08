"""Deux façons de figer la valeur au moment de la création."""

# 1. une valeur par défaut : évaluée au `def` (ou au `lambda`), comme en S1
fs = [lambda i=i: i for i in range(3)]
print([f() for f in fs])


# 2. une fabrique : chaque appel crée une nouvelle variable `w`
def times(w):
    return lambda x: w * x


gs = [times(w) for w in (1, 10, 100)]
print([g(1) for g in gs])
