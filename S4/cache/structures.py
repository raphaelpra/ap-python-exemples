"""Hashable, itérable, indexable : on essaie, et on regarde qui proteste."""

from collections import deque

values = {
    "tuple": (3, 1, 2),
    "list": [3, 1, 2],
    "str": "312",
    "dict": {3: "a", 1: "b", 2: "c"},
    "set": {3, 1, 2},
    "frozenset": frozenset({3, 1, 2}),
    "deque": deque([3, 1, 2]),
}


def works(action):
    try:
        action()
        return "oui"
    except TypeError:
        return "—"


print(f"{'':10} {'hashable':>9} {'itérable':>9} {'indexable':>9}")
for name, v in values.items():
    hashable = works(lambda: hash(v))  # peut servir de clé, ou d'argument à @cache
    iterable = works(lambda: [x for x in v])  # for x in v
    indexable = works(lambda: v[0] if name != "dict" else v[3])  # v[...]
    print(f"{name:10} {hashable:>9} {iterable:>9} {indexable:>9}")
