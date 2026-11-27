import random
import matplotlib.pyplot as plot


class GameLife:
    NEIGHBORS = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))
    def __init__(self, x=50, y=50, grid=None):
        self.width = x
        self.height = y
        self.grid = grid if grid else [[random.choice([True, False]) for _ in range(x)] for _ in range(y)]
        self.time = 0
    def tick(self):
        newgrid = [[False] * self.width for _ in range(self.height)]
        alive = dead = born = 0
        for y in range(self.height):
            for x in range(self.width):
                near = sum(
                    int(self._check(x+i, y+j))
                    for i, j in self.NEIGHBORS
                )
                if near == 3: #born/alive
                    newgrid[y][x] = True
                    if not self.grid[y][x]:
                        born += 1
                elif near == 2: #alive
                    newgrid[y][x] = self.grid[y][x]
                else: #dead
                    if self.grid[y][x]:
                        dead += 1
                if newgrid[y][x]:
                    alive += 1
        self.grid = newgrid
        self.time += 1
        return alive, born, dead
    def ticks(self, count):
        alive = born = dead = 0
        for _ in range(count):
            alive, born_new, dead_new = self.tick()
            born += born_new
            dead += dead_new
        return alive, born, dead
    def _check(self, x, y):
        if x >= 0 and y >= 0 and x < self.width and y < self.height:
            return self.grid[y][x]
        return False

def render(game, timeout=0.1):
    plot.ion()
    fig, ax = plot.subplots()
    img = ax.imshow(game.grid, cmap='binary')
    while plot.fignum_exists(fig.number):
        alive, born, dead = game.tick()
        img.set_data(game.grid)
        ax.set_title(f"Generation: {game.time}\nAlive: {alive}\nBorn: {born}\nDead: {dead}")
        plot.pause(timeout)
        if born == 0 and dead == 0:
            break
    plot.ioff()
    plot.show()
