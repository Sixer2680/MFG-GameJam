import pygame
import random
from images import *

pygame.init()
screen = pygame.display.set_mode((700, 700))
clock = pygame.time.Clock()
running = True

class spinning():
    def __init__(self, x, y, id):
        self.img = pygame.transform.scale(random.choice(spinningimgs), (120, 120))
        self.id = id
        self.rect = self.img.get_rect()
        self.rect.x = x - 90
        self.rect.y = y - 85
        self.counter = 0

    def update(self):
        global dif, game, mod
        if self.counter >= 120 and self.id == 0:
            if game == None:
                gameimg = random.choice(games)
                game = games.index(gameimg)
                self.img = pygame.transform.scale(gameimg, (120, 120))
        elif self.counter >= 150 and self.id == 1:
            if dif == None:
                dif = random.randint(0 + rolls, 3 + rolls)
                dif = min(dif, 10)
                self.img = pygame.transform.scale(dificulties[dif], (120, 120))
        elif self.counter >= 180 and self.id == 2:
            if mod == None:
                modimg = random.choice(mods)
                mod = mods.index(modimg)
                self.img = pygame.transform.scale(modimg, (120, 120))
        else:
            self.img = pygame.transform.scale(random.choice(spinningimgs), (120, 120))
        self.counter += 1
        screen.blit(self.img, self.rect)

class slotmachine():
    def __init__(self, x, y):
        self.index = 0
        self.img = pygame.transform.scale(slotmachines[self.index], (500, 500))
        self.rect = self.img.get_rect()
        self.rect.x = x - 250
        self.rect.y = y - 250
        self.clicked = False
        self.counter = 0
        self.spincount = 0
        self.spinners = []

    def draw(self):
        screen.blit(self.img, self.rect)

    def update(self):
        if self.clicked == True:
            if self.counter == 3:
                self.index += 1
                if self.index >= 5:
                    self.index = 4
                self.img = pygame.transform.scale(slotmachines[self.index], (500, 500))
                self.counter = 0 
            if self.index >= 3:
                if self.spincount <= 2:
                    if self.spincount == 2:
                        self.spinners.append(spinning(235 + (247), 340, 2))
                    else: 
                        self.spinners.append(spinning(235 + (130 * self.spincount), 340, self.spincount))
                    self.spincount += 1
            self.counter += 1
        self.draw()
        for spin in self.spinners:
            spin.update()

mach = slotmachine(350, 350)

gamestate = ""
rolls = 0
game = None
dif = None
mod = None

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            if mach.rect.x <= mx <= mach.rect.x + 500 and mach.rect.y <= my <= mach.rect.y + 500:
                mach.clicked = True

    screen.fill("green")

    mach.update()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
