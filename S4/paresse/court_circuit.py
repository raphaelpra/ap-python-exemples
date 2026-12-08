"""`and` et `or` n'évaluent leur droite qu'au besoin. Qu'affiche-t-on ?"""

x = 0
print(x != 0 and 10 / x > 1)
print(x == 0 or 10 / x > 1)

moves = []
print(moves or ["tout droit"])

print(10 / x > 1 and x != 0)
