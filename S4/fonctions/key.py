"""Une fonction, c'est une valeur : on peut la ranger, la passer, la renvoyer."""

words = ["ccc", "a", "bb"]

print(sorted(words))
print(sorted(words, key=len))

f = len
print(f)
print(f("abcd"))
print(len())
