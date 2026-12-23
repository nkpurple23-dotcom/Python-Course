import pygame
import random
pygame.init()
SPRITE_COLOR_CHANGE_EVENT=pygame.USEREVENT+1
BACKGROUND_COLOR_CHANGE_EVENT=pygame.USEREVENT+2
BLUE=pygame.Color("blue")
LIGHTBLUE=pygame.Color("lightblue")
DARKBLUE=pygame.Color("darkblue")
YELLOW=pygame.Color("yellow")
MAGENTA=pygame.Color("magenta")
ORANGE=pygame.Color("orange")
WHITE=pygame.Color("white")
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
            self.velocity[0]=-self.velocity[0]
            boundary=True
        if self.rect.top<=0 or self.rect.bottom>=400:
            self.velocity[1]=-self.velocity[1]
            boundary=True
        if boundary:
            pygame.event.post(pygame.event.Event(SPRITE_COLOR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOR_CHANGE_EVENT))
    def change_color(self):
        self.image.fill(random.choice([YELLOW,MAGENTA,ORANGE,WHITE]))
    def change_background_color(self):
        global bg_color
        bg_color=random.choice([BLUE,LIGHTBLUE,DARKBLUE])
all_sprites_list=pygame.sprite.Group()
sp1=Sprite(100,200,"green")
sp1.rect.x = random.randint(10, 290) 
sp1.rect.y = random.randint(10, 290)
sp1.add(all_sprites_list)
window=pygame.display.set_mode((500,400))
pygame.display.set_caption("Boundary Sprite")
bg_color=BLUE
window.fill(bg_color)
exit=False
clock=pygame.time.Clock()
while not exit:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            exit=True
        elif event.type==SPRITE_COLOR_CHANGE_EVENT:
            sp1.change_color()
        elif event.type==BACKGROUND_COLOR_CHANGE_EVENT:
            sp1.change_background_color()
    all_sprites_list.update()
    window.fill(bg_color)
    all_sprites_list.draw(window)
    pygame.display.flip()
    clock.tick(240)
pygame.quit()