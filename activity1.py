import pygame
import random
import math
ENEMYSTARTY_min=50
ENEMYSTARTY_max=150
ENEMYSPEEDX=4
ENEMYSPEEDY=40
BULLETSPEEDY=10
COLLISIONDISTANCE=27
PLAYERSTART_X=370
PLAYERSTART_Y=380
pygame.init()
background = pygame.image.load("download.png")
screen = pygame.display.set_mode((800,500))
pygame.display.set_caption("Space Invaders")
icon=pygame.image.load("ufo.png")
pygame.display.set_icon(icon)
player_image=pygame.image.load("player.png")
player_x=PLAYERSTART_X
player_y=PLAYERSTART_Y
player_x_change=0
player_y_change=0
ENEMYIMAGE=[]
ENEMYX=[]
ENEMYY=[]
ENEMYXCHANGE=[]
ENEMYYCHANGE=[]
NUMBEROFENEMIES=6
for i in range(NUMBEROFENEMIES):
    ENEMYIMAGE.append(pygame.image.load("enemy.png"))
    ENEMYX.append(random.randint(0, 736))
    ENEMYY.append(random.randint(ENEMYSTARTY_min, ENEMYSTARTY_max))
    ENEMYXCHANGE.append(ENEMYSPEEDX)
    ENEMYYCHANGE.append(ENEMYSPEEDY)
bullet_image = pygame.image.load("bullet.png")
BULLETX=0
BULLETY=PLAYERSTART_Y
BULLETXCHANGE=0
BULLETYCHANGE=BULLETSPEEDY
BULLETSTATE="ready"
score_value=0
font=pygame.font.Font("freesansbold.ttf",32)
textX=10
textY=10
over_font=pygame.font.Font("freesansbold.ttf",64)
def show_score(x, y):
    score = font.render("Score:"+str(score_value), True, (255, 255, 255))
    over_text=over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(score, (x, y))
    screen.blit(over_text, (200, 250))
def player(x, y):
    screen.blit(player_image, (x, y))
def enemy(x, y, i):
    screen.blit(ENEMYIMAGE[i], (x, y))
def fire_bullet(x, y):
    global BULLETSTATE
    BULLETSTATE="fire"
    screen.blit(bullet_image, (x+16, y+10))
def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance=math.sqrt(math.pow(enemyX-bulletX,2)+math.pow(enemyY-bulletY,2))
    return distance<COLLISIONDISTANCE
running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
    screen.blit(background,(0, 0))
    player(player_x, player_y)
    show_score(textX, textY)
    pygame.display.update()
pygame.quit()