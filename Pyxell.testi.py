# Piirtää ruudulle 60 satunnaista suorakulmiota

import pyxel
import random

pyxel.init(64, 64, title="Pyxel piirtämistä")
pyxel.cls(1)

random.seed()

for i in range(60):
    w = random.randrange(4, 16)
    h = random.randrange(4, 16)
    x = random.randrange(0, 64 - w)
    y = random.randrange(0, 64 - h)
    color = random.randrange(2, 15)
    pyxel.rect(x, y, w, h, color)

pyxel.show()