import random
import pygame
import math

SW=800
SH=500
PSX=370
PSY=380
ESY_min=50
ESY_max=150
ESX=4
ESY=40
BSY=12
CD=27

pygame.init()

screen=pygame.display.set_mode((SW,SH))

background=pygame.image.load('background.png')

pygame.display.set_caption('Space Invader')
icon=pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

playerImg=pygame.image.load('player.png')
playerx=PSX
playery=PSY
playerexchange=0

enemyImg= []
enemyx= []
enemyy= []
enemyexchangex= []
enemyexchangey= []
enemycount=10

for i in range(enemycount):
    enemyImg.append(pygame.image.load('enemy.png'))
    enemyx.append(random.randint(0,SW-64))
    enemyy.append(random.randint(ESY_min,ESY_max))
    enemyexchangex.append(ESX)
    enemyexchangey.append(ESY)

bulletImg=pygame.image.load('bullet.png')
bulletx=0
bullety=PSY
bulletexchangex=0
bulletexchangey=BSY
bulletstate='ready'

score=0
font=pygame.font.Font('freesansbold.ttf',32)
textx=10
texty=10

overfont=pygame.font.Font('freesansbold.ttf',64)

def showscore(x,y):
    scorevalue=font.render('Score: '+str(score),True,(255,255,255))
    screen.blit(scorevalue,(x,y))

def gameovertext():
    overtext=overfont.render('GAME OVER',True,(255,255,255))
    screen.blit(overtext,(200,250))

def player(x,y):
    screen.blit(playerImg,(x,y))

def enemy(x,y,i):
    screen.blit(enemyImg[i],(x,y))

def firebullet(x,y):
    global bulletstate
    bulletstate='fire'
    screen.blit(bulletImg,(x+16,y+10))

def iscollision(enemyx,enemyy,bulletx,bullety):
    distance=math.sqrt((enemyx-bulletx)**2 + (enemyy-bullety)**2)
    return distance<CD

running=True
while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                playerexchange=-5
            if event.key==pygame.K_RIGHT:
                playerexchange=5
            if event.key==pygame.K_SPACE and bulletstate=='ready':
                    bulletx=playerx
                    firebullet(bulletx,bullety)
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT or event.key==pygame.K_RIGHT:
                playerexchange=0

    playerx+=playerexchange
    playerx=max(0,min(playerx,SW-64))


    for i in range(enemycount):
        if enemyy[i]>340:
            for j in range(enemycount):
                enemyy[j]=2000
            gameovertext()
            break

        enemyx[i]+=enemyexchangex[i]
        if enemyx[i]<=0 or enemyx[i]>=SW-64:
            enemyexchangex[i]*=-1
            enemyy[i]+=enemyexchangey[i]

       
        if iscollision(enemyx[i],enemyy[i],bulletx,bullety):
            bullety=PSY
            bulletstate='ready'
            score+=1
            enemyx[i]=random.randint(0,SW-64)
            enemyy[i]=random.randint(ESY_min,ESY_max)

        enemy(enemyx[i],enemyy[i],i)

    if bullety<=0:
        bullety=PSY
        bulletstate='ready'
    elif bulletstate=='fire':
        firebullet(bulletx,bullety)
        bullety-=bulletexchangey

    player(playerx,playery)
    showscore(textx,texty) 
    pygame.display.update()