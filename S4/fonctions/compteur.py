"""Une closure peut aussi garder un état : chaque compteur a le sien."""


def make_counter():
    n = 0

    def count():
        nonlocal n
        n = n + 1
        return n

    return count


a = make_counter()
b = make_counter()
print(a(), a(), a())
print(b())
