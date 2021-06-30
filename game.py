import pygame
import random
import math
from pygame import mixer

# Initialize the pygame
pygame.init()
mixer.init()

# Title and icon
pygame.display.set_caption("C:/Users/HP/PycharmProjects/pythonproject/Space Game")
icon = pygame.image.load('C:/Users/HP/PycharmProjects/pythonproject/planet.png')
# set icon
pygame.display.set_icon(icon)

# Background
background = pygame.image.load('C:/Users/HP/PycharmProjects/pythonproject/space-background.jpg')

# Create the screen for game
screen = pygame.display.set_mode((800, 600))

# Game Over text
over_font = pygame.font.Font('freesansbold.ttf', 100)


def game_over_text():
    over_font1 = over_font.render("GAME OVER", True, (255, 0, 0))
    screen.blit(over_font1, (80, 250))


# Score
Score_value = 0
font = pygame.font.Font('freesansbold.ttf', 28)

textX = 370
textY = 10


def show_score(x, y):
    score = font.render('Score : ' + str(Score_value), True, (175, 170, 200))
    screen.blit(score, (x, y))


# Player
playerImg = pygame.image.load('C:/Users/HP/PycharmProjects/pythonproject/rocket.png')
playerX = 370
playerY = 530
playerX_change = 0


def player(x, y):
    screen.blit(playerImg, (x, y))


# Enemy
no_of_enemy = 6
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []

for i in range(no_of_enemy):
    enemyImg.append(pygame.image.load('C:/Users/HP/PycharmProjects/pythonproject/enemy.png'))
    enemyX.append(random.randint(0, 735))
    enemyY.append(random.randint(0, 100))
    enemyX_change.append(0.3)
    enemyY_change.append(20)


def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))


# Bullet
# ready - You can't see the bullet at the screen
# fire - The bullet currently moving
bulletImg = pygame.image.load('C:/Users/HP/PycharmProjects/pythonproject/bullet.png')
bulletX = 0
bulletY = 530
bulletX_change = 0
bulletY_change = 1
bullet_state = 'ready'


def fire_bullet(x, y):
    global bullet_state
    bullet_state = 'fire'
    screen.blit(bulletImg, (x + 16, y + 10))


def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt(((bulletX - enemyX) ** 2) + ((bulletY - enemyY) ** 2))
    if distance < 27:
        return True
    else:
        return False


# Game loop
running = True

while running:

    # set the color of your game window
    screen.fill((0, 0, 0))
    # screen.fill((175, 170, 200))

    # Background image
    screen.blit(background, (0, 0))
    # PLayer changing position
    # playerY += 0.5
    # playerX += 0.5

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # If key is pressed then you will check whether its right or left
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change -= 0.6
            if event.key == pygame.K_RIGHT:
                playerX_change += 0.55
            if event.key == pygame.K_SPACE:
                if bullet_state == 'ready':
                    bulletX = playerX
                    fire_bullet(bulletX, bulletY)


        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0

    # Checking boundary for player
    playerX += playerX_change

    if playerX <= 0:
        playerX = 0
    elif playerX >= 735:
        playerX = 735

    # Checking boundary for Enemy
    for i in range(no_of_enemy):

        # Game Over
        if enemyY[i] > 440:
            for j in range(no_of_enemy):
                enemyY[j] = 2000
            game_over_text()
            break

        enemyX[i] += enemyX_change[i]
        if enemyX[i] <= 0:
            enemyX_change[i] = 0.2
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 735:
            enemyX_change[i] = -0.2
            enemyY[i] += enemyY_change[i]

        # Collision
        collision = isCollision(enemyX[i], enemyY[i], bulletX, bulletY)
        if collision:
            bulletY = 530
            bullet_state = "ready"
            Score_value += 1
            enemyX[i] = random.randint(0, 735)
            enemyY[i] = random.randint(0, 100)

        enemy(enemyX[i], enemyY[i], i)

    # bullet movement
    if bulletY <= 0:
        bulletY = 530
        bullet_state = 'ready'

    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    player(playerX, playerY)
    show_score(textX, textY)
    pygame.display.update()
