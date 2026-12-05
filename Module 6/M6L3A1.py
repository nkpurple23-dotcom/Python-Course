import pygame
import random
pygame.init()
BLUE=pygame.color("blue")
LIGHTBLUE=pygame.color("lightblue")
DARKBLUE=pygame.color("darkblue")
YELLOW=pygame.color("yellow")
MAGENTA=pygame.color("magenta")
ORANGE=pygame.color("orange")
WHITE=pygame.color("white")
class Sprite(pygame.sprite.Sprite):
    def __init__(self,height,width,color):
        super().__init__()
        self.height=height
        self.width=width
        self.color=color
        self.image=pygame.Surface([width,height])
        self.image.fill(color)
        self.rect=self.image.get_rect()
        self.velocity=[random.choice([-1,1]),random.choice([-1,1])]
    def update(self):
        self.rect.move_ip(self.velocity)
        boundary=False
        if self.rect.left<=0 or self.rect.right>=500:
            self.velocity=-self.velocity
            boundary=True
        elif self.rect.up>=400 or self.rect.down<=0:
            self.velocity=-self.velocity
            boundary=True
        if boundary:
            pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))
    def change_color(self):
        self.image.fill(random.choice(YELLOW,MAGENTA,ORANGE,WHITE))
    def change_background_color(self):
        global bg_color
        bg_color=random.choice(BLUE,LIGHTBLUE,DARKBLUE)
all_sprites_list=pygame.sprite.Group()
sp1=Sprite(100,200,"green")
sp1.add(all_sprites_list)