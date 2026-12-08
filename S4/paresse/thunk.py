"""Retarder un calcul : on passe une fonction sans argument (un *thunk*)."""


def choose(cond, a, b):
    if cond:
        return a()
    return b()


x = 0
print(choose(x == 0, lambda: 0, lambda: 10 / x))


def expensive():
    print("  … je calcule …")
    return 42


def log(debug, message):
    if debug:
        print("log :", message())


log(False, lambda: expensive())
log(True, lambda: expensive())
