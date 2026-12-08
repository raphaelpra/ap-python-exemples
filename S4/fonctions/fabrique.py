"""Une fonction qui fabrique des fonctions : chaque bot se souvient de son score."""

UP, DOWN, LEFT, RIGHT = (0, -1), (0, +1), (-1, 0), (+1, 0)


def make_bot(score):
    def move(moves):
        return sorted(moves, key=score)[0]

    return move


def toward_right(d):
    return -d[0]  # plus petit = mieux : RIGHT d'abord


def toward_up(d):
    return d[1]  # UP d'abord


right_bot = make_bot(toward_right)
up_bot = make_bot(toward_up)

print(right_bot([UP, LEFT, RIGHT]))
print(up_bot([UP, LEFT, RIGHT]))
print(right_bot)
print(right_bot.__closure__[0].cell_contents)
