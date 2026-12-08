"""`and` et `or` n'évaluent leur droite qu'au besoin. Qu'affiche-t-on ?"""


def couteux():
    print("  calcul long...")
    return True


print(False and couteux())
print(True or couteux())

moves = []
print(moves and moves[0])
print(moves or ["tout droit"])
print(moves[0] and moves)
