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
    screen.blit(score, (x, y))
def game_over_text():
        over_text=over_font.render("GAME OVER", True, (255, 255, 255))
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
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                player_x_change=-5
            if event.key==pygame.K_RIGHT:
                player_x_change=5
            if event.key==pygame.K_SPACE:
                if BULLETSTATE=="ready":
                    BULLETX=player_x
                    fire_bullet(BULLETX, BULLETY)
        if event.type == pygame.KEYUP:
            if event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                player_x_change=0
        if event.type == pygame.QUIT:
            running=False
    screen.blit(background,(0, 0))
    player_x += player_x_change
    player_x=max(0, min(player_x, 736))
    for i in range(NUMBEROFENEMIES):
        if ENEMYY[i]>340:
            for j in range(NUMBEROFENEMIES):
                ENEMYY[j]=2000
            game_over_text()
            break
        ENEMYX[i] += ENEMYXCHANGE[i]
        if ENEMYX[i] <= 0 or ENEMYX[i] >= 736:
            ENEMYXCHANGE[i] *= -1
            ENEMYY[i] += ENEMYYCHANGE[i]
        if isCollision(ENEMYX[i], ENEMYY[i], BULLETX, BULLETY):
            BULLETY=PLAYERSTART_Y
            BULLETSTATE="ready"
            score_value += 1
            ENEMYX[i] = random.randint(0, 736)
            ENEMYY[i] = random.randint(ENEMYSTARTY_min, ENEMYSTARTY_max)
        enemy(ENEMYX[i], ENEMYY[i], i)
    if BULLETY<=0:
        BULLETY=PLAYERSTART_Y
        BULLETSTATE="ready"
    elif BULLETSTATE=="fire":
        fire_bullet(BULLETX, BULLETY)
        BULLETY-=BULLETYCHANGE
    player(player_x, player_y)
    show_score(textX, textY)
    pygame.display.update()
pygame.quit()
