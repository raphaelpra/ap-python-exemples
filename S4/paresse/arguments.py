"""Une fonction « si ». Qu'affiche-t-on ?"""


def choose(cond, a, b):
    if cond:
        return a
    return b


x = 0
print(0 if x == 0 else 10 / x)
print(choose(x == 0, 0, 10 / x))
