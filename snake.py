import pygame
import sys
import random

pygame.init()

SW, SH = 800, 800

BLOCK_SIZE = 50
FONT = pygame.font.SysFont("Arial", BLOCK_SIZE*2)

screen = pygame.display.set_mode((SW, SH))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

def boas_vindas():
    print("Bem-vindo ao Snake Game! :)")


class Cobra:
    def __init__(self):
        self.x, self.y = BLOCK_SIZE, BLOCK_SIZE
        self.xdir = 1
        self.ydir = 0
        self.head = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
        self.body = [pygame.Rect(self.x-BLOCK_SIZE, self.y, BLOCK_SIZE, BLOCK_SIZE)]
        self.dead = False


    def update(self):
        global maca

        for quadrado in self.body:
            if self.head.x == quadrado.x and self.head.y == quadrado.y:
                self.dead = True
            if self.head.x not in range(0, SW) or self.head.y not in range(0, SH):
                self.dead = True

        if self.dead:
            self.x, self.y = BLOCK_SIZE, BLOCK_SIZE
            self.head = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
            self.body = [pygame.Rect(self.x-BLOCK_SIZE, self.y, BLOCK_SIZE, BLOCK_SIZE)]
            self.xdir = 1
            self.ydir = 0
            self.dead = False
            maca = Maca()

        self.body.append(self.head)
        for i in range(len(self.body)-1):
            self.body[i].x, self.body[i].y = self.body[i+1].x, self.body[i+1].y
        self.head.x += self.xdir * BLOCK_SIZE
        self.head.y += self.ydir * BLOCK_SIZE
        self.body.remove(self.head)

class Maca:
    def __init__(self):
        self.x = int(random.randint(0, SW)/BLOCK_SIZE) * BLOCK_SIZE
        self.y = int(random.randint(0, SH)/BLOCK_SIZE) * BLOCK_SIZE
        self.rect = pygame.Rect(self.x, self.y, BLOCK_SIZE, BLOCK_SIZE)
    
    def update(self):
        pygame.draw.rect(screen, "red", self.rect)

def malha():
    for x in range(0, SW, BLOCK_SIZE):
        for y in range(0, SH, BLOCK_SIZE):
            rect = pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE)
            pygame.draw.rect(screen, "#3c3c3b", rect, 1)

pontuacao = FONT.render("1", True, "white")
pontuacao_rect = pontuacao.get_rect(center=(SW/2, SH/20))

malha()

cobra = Cobra()

maca = Maca()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                cobra.ydir = 1
                cobra.xdir = 0
            if event.key == pygame.K_UP:
                cobra.ydir = -1
                cobra.xdir = 0
            if event.key == pygame.K_LEFT:
                cobra.ydir = 0
                cobra.xdir = -1
            if event.key == pygame.K_RIGHT:
                cobra.ydir = 0
                cobra.xdir = 1

    cobra.update()

    screen.fill("black")
    malha()

    maca.update()

    pontuacao = FONT.render(f"{len(cobra.body) + 1}", True, "white")

    pygame.draw.rect(screen, "green", cobra.head)

    for quadrado in cobra.body:
        pygame.draw.rect(screen, "green", quadrado)

    screen.blit(pontuacao, pontuacao_rect)

    if cobra.head.x == maca.x and cobra.head.y == maca.y:
        cobra.body.append(pygame.Rect(quadrado.x, quadrado.y, BLOCK_SIZE, BLOCK_SIZE))
        maca = Maca()

    pygame.display.update()
    clock.tick(10)


