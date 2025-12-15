from pyxel import *

# Alustetaan peli
FPS = 30
init(160, 120, title="Flappy Bird, fps=30")

class Game:
    def __init__(self):
        # Alustetaan pelin muuttujat
        self.player_x = 10
        self.player_y = 60
        self.player_speed = 1
        self.wall_x = 160
        self.passage_y = 40  # Aukon sijainti seinässä
        self.passage_height = 40  # Aukon korkeus
        self.wall_width = 8
        self.wall_speed = 1
        self.score = 0

    def update(self):
        # Pelaajan ohjaus
        if btnp(KEY_SPACE):
            self.player_y -= 4
        else:
            self.player_y += self.player_speed

        # Liikutetaan seinää
        self.wall_x -= self.wall_speed

        # Tarkistetaan törmäys
        if self.player_x + 8 > self.wall_x and self.player_x < self.wall_x + self.wall_width:
            if self.player_y < self.passage_y or self.player_y + 8 > self.passage_y + self.passage_height:
                self.__init__()
            else:
                self.score += 1
                self.wall_x = 160

    def draw(self):
        # Tyhjennä ruutu
        cls(0)

        # Piirrä pelaaja
        rect(self.player_x, self.player_y, 8, 8, 7)

        # Piirrä seinä
        rect(self.wall_x, 0, self.wall_width, self.passage_y, 2)
        passage_bottom = self.passage_y + self.passage_height
        rect(self.wall_x, passage_bottom, self.wall_width, 120 - passage_bottom, 2)

        # Piirrä pisteet
        print(self.score, 2, 2, 7)

# Alusta peli
game = Game()

# Käynnistä peli käyttäen pelin päivitystä ja piirtämistä
run(game.update, game.draw)
