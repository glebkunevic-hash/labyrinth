from pygame import *


height = 500
width = 700

window = display.set_mode((width, height))
display.set_caption("Лабиринт")

background = transform.scale(image.load("background.jpg"), (width, height))

clock = time.Clock()
game = True
FPS = 60

mixer.init()
mixer.music.load("jungles.ogg")
mixer.music.play()


class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


player = GameSprite("hero.png", 5, height - 80, 4)
monster = GameSprite("cyborg.png", width - 80, 280, 5)
final = GameSprite("treasure.png", width - 120, height - 80, 0)


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    
    window.blit(background, (0, 0))
    player.reset()
    monster.reset()
    final.reset()

    display.update()
    clock.tick(FPS)
