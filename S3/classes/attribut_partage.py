# Le body rangé dans la classe : une seule liste, pour tous les serpents.


class Snake:
    body = []

    def grow(self, tile):
        self.body.append(tile)


snake1 = Snake()
snake2 = Snake()
snake1.grow((1, 1))
print(snake2.body)
print(vars(snake1))
