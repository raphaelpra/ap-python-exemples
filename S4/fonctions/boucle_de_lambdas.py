"""Trois fonctions fabriquées dans une boucle. Qu'affiche-t-on ?"""

fs = []
for i in range(3):
    fs.append(lambda: i)
print([f() for f in fs])

gs = []
for w in (1, 10, 100):
    gs.append(lambda x: w * x)
print([g(1) for g in gs])
