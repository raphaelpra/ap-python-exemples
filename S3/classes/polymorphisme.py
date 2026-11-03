# Le même appel, un code différent : c'est l'objet qui décide.


class Snake:
    def move(self):
        print("le serpent avance d'une case")


class Boid:
    def move(self):
        print("le boid vole")


class Rock:
    pass


def move_all(things):
    for thing in things:
        thing.move()


move_all([Snake(), Boid(), Snake()])
move_all([Rock()])
