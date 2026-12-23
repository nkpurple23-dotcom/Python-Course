import pygame
import random
pygame.init()
SCREEN_WIDTH=500
SCREEN_HEIGHT=500
MOVEMENT_SPEED=10
FONT_SIZE=30
background_img=pygame.transform.scale(pygame.image.load("images.jpg"), (SCREEN_WIDTH,SCREEN_HEIGHT))
font=pygame.font.SysFont("Times New Roman", FONT_SIZE)
class Sprite (pygame.sprite.Sprite):
    def __init__(self,height,width,color):
        super().__init__()
        self.height=height
        self.width=width
        self.color=color
        self.image=pygame.Surface([width,height])
        self.image.fill(pygame.Color("dodgerblue"))
        pygame.draw.rect(self.image, color, pygame.Rect(0,0,width,height))
        self.rect=self.image.get_rect()
    def move(self,x,y):
        self.rect.x=min(max(0,self.rect.x+x),SCREEN_WIDTH-self.width)
        self.rect.y=min(max(0,self.rect.y+y),SCREEN_HEIGHT-self.height)
screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("Collision Game")
all_sprites=pygame.sprite.Group()
sprite1=Sprite(20,30,pygame.Color("black"))
sprite1.rect.x=50
sprite1.rect.y=50
sprite2=Sprite(20,30,pygame.Color("red"))
sprite2.rect.x=random.randint(100, SCREEN_WIDTH - sprite2.width)
sprite2.rect.y=random.randint(100, SCREEN_HEIGHT - sprite2.height)
all_sprites.add(sprite1)
all_sprites.add(sprite2)
running=True
won=False
clock=pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT or (event.type==pygame.KEYDOWN and event.key==pygame.K_x):
            running=False
        if not won:
            key=pygame.key.get_pressed()
            x_change=(key[pygame.K_RIGHT]-key[pygame.K_LEFT])*MOVEMENT_SPEED
            y_change=(key[pygame.K_DOWN]-key[pygame.K_UP])*MOVEMENT_SPEED
            sprite1.move(x_change,y_change)
            if sprite1.rect.colliderect(sprite2.rect):
                all_sprites.remove(sprite2)
                won=True
        screen.blit(background_img,(0,0))
        all_sprites.draw(screen)
        if won:
            win_text=font.render("You win!",True,pygame.Color('black'))
            screen.blit(win_text,((SCREEN_WIDTH-win_text.get_width())//2,(SCREEN_HEIGHT-win_text.get_height())//2))
        pygame.display.flip()
        clock.tick(90)
pygame.quit()