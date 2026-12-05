import pygame
import random
pygame.init()
SCREEN_WIDTH=500
SCREEN_HEIGHT=50
MOVEMENT_SPEED=10
FONT_SIZE=30
background_img=pygame.transform.scale(pygame.image.load("images.jpg"), (SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.font.SysFont("Times New Roman", FONT_SIZE)
class Sprite (pygame.sprite.Sprite):
    def __init__(self,height,width,color):
        super().__init__()
        self.height=height
        self.width=width
        self.color=color
        self.image=pygame.Surface([width,height])
        self.image.fill(pygame.color("dodgerblue"))
        pygame.draw.rect(self.image, color, pygame.rect((0,0),width,height))
        self.rect=self.image.get_rect()
    def move(self,x,y):
        self.x=x
        self.y=y
        x=min(max(0,x),SCREEN_WIDTH-self.width)
        y=min(max(0,y),SCREEN_HEIGHT-self.height)
screen=pygame.set_mode(SCREEN_WIDTH,SCREEN_HEIGHT)
pygame.set_caption("Collision Game")
all_sprites=pygame.sprite.Group()
sprite1=Sprite(20,30,pygame.color("black"))
sprite2=Sprite(20,30,pygame.color("red"))
all_sprites.add(sprite1)
all_sprites.add(sprite2)
running=True
won=False
clk=pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT or (event.type==pygame.KEYDOWN and event.key==pygame.K_X):
            running=False
        if not won:
            key=pygame.key.get_pressed()
            x_change=(key[pygame.K_RIGHT]-key[pygame.K_LEFT])*MOVEMENT_SPEED
            y_change=(key[pygame.K_UP]-key[pygame.K_DOWN])*MOVEMENT_SPEED
            sprite1.move(x_change,y_change)
            if sprite1.rect.colliderect(sprite2.rect):
                all_sprites.remove(sprite2)
                won=True
        screen.blit(background_img,(0,0))
        all_sprites.draw(screen)
        
