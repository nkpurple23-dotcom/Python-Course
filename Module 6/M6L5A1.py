# 1) Import required modules:

# a) Import `math` to calculate distance for collision detection.
import math
# b) Import `random` to generate random enemy positions.
import random
# c) Import `pygame` to create the game window, load images, and handle events.
import pygame
# 2) Create constants to control game settings:

# a) Screen size, player start position, enemy start range.
SCREEN_HEIGHT=500
SCREEN_WIDTH=500
PLAYER_START_X=250
PLAYER_START_Y=5
ENEMY_START_Y_MAX=150
ENEMY_START_Y_MIN=50
# b) Enemy movement speed (X and Y), bullet speed, collision distance threshold.
ENEMY_MOVEMENT_SPEED_X=5
ENEMY_MOVEMENT_SPEED_Y=50
BULLET_SPEED=20
COLLISION_DISTANCE=25
# 3) Initialize pygame using `pygame.init()`.
pygame.init()
# 4) Create the game window (screen) using `pygame.display.set_mode(...)`.
window=pygame.display.set_mode(SCREEN_HEIGHT,SCREEN_WIDTH)
# 5) Load background image using `pygame.image.load('background.png')`.
background_img=pygame.image.load("spaceback.jpg")
# 6) Set the game title and icon:

# a) Use `pygame.display.set_caption("Space Invader")`.
caption=pygame.display.set_caption("Space Invader")
# b) Load icon image `ufo.png` and apply using `pygame.display.set_icon(icon)`.
img=pygame.display.load("UFO-10.png")
pygame.display.set_icon(img)
# 7) Setup the player:

# a) Load the player image `player.png`.
player_img_img=pygame.display.load("spacecraft.jpg")
# b) Set initial player position using `playerX` and `playerY`.
playerX=PLAYER_START_X
playerY=PLAYER_START_Y
# c) Create `playerX_change = 0` to control horizontal movement.
playerX_change=0
# 8) Setup enemies using lists (multiple enemies):

# a) Create empty lists for enemy image, x/y positions, and x/y movement changes.
enemy_img=[]
y_positions=[]
x_positions=[]
y_movement_changes=[]
x_movement_changes=[]
# b) Set `num_of_enemies = 6`.
num_of_enemies=6
# 9) Use a loop to create each enemy:
for i in range(num_of_enemies):
# a) Load enemy image `enemy.png` and append it to `enemyImg`.
    enemy_img.append(pygame.image.load('UFO-10.png'))
# b) Set random starting X position within the screen width.
    x_positions.append(random.randint(0,SCREEN_WIDTH-64))
# c) Set random starting Y position between ENEMY_START_Y_MIN and ENEMY_START_Y_MAX.
    y_positions.append(random.randint(ENEMY_START_Y_MIN,ENEMY_START_Y_MAX))
# d) Set initial X speed (ENEMY_SPEED_X) and Y drop speed (ENEMY_SPEED_Y).
    x_movement_changes.append(ENEMY_MOVEMENT_SPEED_X)
    y_movement_changes.append(ENEMY_MOVEMENT_SPEED_Y)
# 10) Setup bullet:

# a) Load bullet image `bullet.png`.
bullet=pygame.image.load('bullet.jpg')
# b) Set bullet starting positions and movement speed.
BULLET_START_X=PLAYER_START_X
BULLET_START_Y=PLAYER_START_Y
BULLET_MOVEMENT_SPEED_X=ENEMY_MOVEMENT_SPEED_X
BULLET_MOVEMENT_SPEED_Y=ENEMY_MOVEMENT_SPEED_Y
# c) Use `bullet_state = "ready"` to track if bullet can be fired or is already moving.
bullet_state="ready"
# 11) Setup score display:

# a) Initialize `score_value = 0`.
score_value=0
# b) Load a font using `pygame.font.Font(...)`.
pygame.font.Font('Arial')
# c) Set score text position (textX, textY).
textX=100
textY=100
# 12) Setup game-over text font using a larger font size.
pygame.font.Font('Arial',32)
# 13) Define helper functions:

# a) `show_score(x, y)` to render and display the score on the screen.

def show_score(x,y):
    score=pygame.font.render(f"Score: {score_value}",True,(0,255,0))
    window.blit(score,(x,y))
# b) `game_over_text()` to display "GAME OVER" on the screen.
def game_over_text(x,y):
    done=pygame.font.render("GAME OVER",True,(255,255,255))
    window.blit(done,(x,y))
# c) `player(x, y)` to draw the player image at (x, y).
def player(x,y):
    window.blit(player_img_img,(x,y))
# d) `enemy(x, y, i)` to draw the i-th enemy at (x, y).
def enemy(x,y,i):
    window.blit(enemy_img[i],(x,y))
# e) `fire_bullet(x, y)`:
def fire_bullet(x,y):
# - Set `bullet_state` to "fire"
    bullet_state="fire"
# - Draw the bullet slightly offset from the player position.
    window.blit(bullet,(x+16,y+16))
# f) `isCollision(enemyX, enemyY, bulletX, bulletY)`:
global bulletY
def isCollision(enemyX,enemyY,bulletX,bulletY):
# - Calculate distance between enemy and bullet using the distance formula.
    distance=math.sqrt((enemyX-bulletX)**2+(enemyY-bulletY)**2)
# - Return True if distance is less than COLLISION_DISTANCE.
    if distance<COLLISION_DISTANCE:
        return True
# 14) Start the main game loop with `running = True`.
running=True
while running:
# 15) Every frame inside the loop:

# a) Clear the screen and draw the background image.
    window.fill((0,0,0))
    window.blit(background_img,(0,0))
# 16) Handle events (keyboard and quit):

# a) If `pygame.QUIT`, stop the loop.
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
# b) If a key is pressed (`pygame.KEYDOWN`):
        if event.type==pygame.KEYDOWN:
# - LEFT arrow sets `playerX_change = -5`.
            if event.type==pygame.K_LEFT:
                playerX_change=-5
# - RIGHT arrow sets `playerX_change = 5`.
            elif event.type==pygame.K_RIGHT:
                playerX_change=5
# - SPACE fires the bullet only if `bullet_state` is "ready":
            elif event.type==pygame.K_SPACE and bullet_state=="ready":
# i) Set `bulletX = playerX`
                bulletX=playerX
                bulletY=playerY
# ii) Call `fire_bullet(bulletX, bulletY)`
                fire_bullet(bulletX,bulletY)
# c) If key is released (`pygame.KEYUP`) for LEFT/RIGHT:
        elif event.type==pygame.KEYUP:
# - Set `playerX_change = 0` to stop movement.
            playerX_change=0
# 17) Update player movement:

# a) Add `playerX_change` to `playerX`.
    playerX+=playerX_change
# b) Clamp player position so it stays inside the screen boundaries.
    playerX=max(0,min(playerX,SCREEN_WIDTH-64))
# 18) Update enemy movement for each enemy:

# a) If any enemy goes below Y > 340:

# - Move all enemies off-screen (enemyY = 2000)

# - Display "GAME OVER"

# - Break out of enemy loop.

# b) Move enemy horizontally using `enemyX_change[i]`.

# c) If enemy hits left/right edge:

# - Reverse direction by multiplying speed by -1.

# - Move enemy downward by adding `enemyY_change[i]`.

# d) Check collision between the enemy and bullet:

# - If collision occurs:

# i) Reset bullet position and set bullet_state back to "ready".

# ii) Increase score by 1.

# iii) Respawn enemy at a new random position.

# e) Draw the enemy on the screen.

# 19) Update bullet movement:

# a) If bullet goes off the top of the screen (`bulletY <= 0`):

# - Reset bulletY and set `bullet_state = "ready"`.

# b) If bullet_state is "fire":

# - Draw the bullet.

# - Move the bullet upward by decreasing `bulletY`.

# 20) Draw the player, show the score, and update the display:

# a) Draw player at (playerX, playerY).

# b) Display score using `show_score(textX, textY)`.

# c) Refresh the screen using `pygame.display.update()`.