import pygame

pygame.init()
screen = pygame.display.set_mode((700, 700))

#slot machines
SLOTMACHINE1 = pygame.image.load("MFG gamejam/art/slotmachine1.png").convert_alpha()
SLOTMACHINE2 = pygame.image.load("MFG gamejam/art/slotmachine2.png").convert_alpha()
SLOTMACHINE3 = pygame.image.load("MFG gamejam/art/slotmachine3.png").convert_alpha()
SLOTMACHINE4 = pygame.image.load("MFG gamejam/art/slotmachine4.png").convert_alpha()
SLOTMACHINE5 = pygame.image.load("MFG gamejam/art/slotmachine5.png").convert_alpha()

slotmachines = [SLOTMACHINE1, SLOTMACHINE2, SLOTMACHINE3, SLOTMACHINE4, SLOTMACHINE5]

#spinning slots 208 x 202
spinning1 = pygame.image.load("MFG gamejam/art/spinningslot1.png").convert_alpha()
spinning2 = pygame.image.load("MFG gamejam/art/spinningslot2.png").convert_alpha()
spinning3 = pygame.image.load("MFG gamejam/art/spinningslot3.png").convert_alpha()
spinning4 = pygame.image.load("MFG gamejam/art/spinningslot4.png").convert_alpha()
spinning5 = pygame.image.load("MFG gamejam/art/spinningslot5.png").convert_alpha()
spinning6 = pygame.image.load("MFG gamejam/art/spinningslot6.png").convert_alpha()

spinningimgs = [spinning1, spinning2, spinning3, spinning4, spinning5, spinning6]

#dificulty slots
dif1 = pygame.image.load("MFG gamejam/art/dif1.png").convert_alpha()
dif2 = pygame.image.load("MFG gamejam/art/dif2.png").convert_alpha()
dif3 = pygame.image.load("MFG gamejam/art/dif3.png").convert_alpha()
dif4 = pygame.image.load("MFG gamejam/art/dif4.png").convert_alpha()
dif5 = pygame.image.load("MFG gamejam/art/dif5.png").convert_alpha()
dif6 = pygame.image.load("MFG gamejam/art/dif6.png").convert_alpha()
dif7 = pygame.image.load("MFG gamejam/art/dif7.png").convert_alpha()
dif8 = pygame.image.load("MFG gamejam/art/dif8.png").convert_alpha()
dif9 = pygame.image.load("MFG gamejam/art/dif9.png").convert_alpha()
dif10 = pygame.image.load("MFG gamejam/art/dif10.png").convert_alpha()
dif11 = pygame.image.load("MFG gamejam/art/dif11.png").convert_alpha()

dificulties = [dif1, dif2, dif3, dif4, dif5, dif6, dif7, dif8, dif9, dif10, dif11]

#games
game1 = pygame.image.load("MFG gamejam/art/game1.png").convert_alpha()
game2 = pygame.image.load("MFG gamejam/art/game2.png").convert_alpha()
game3 = pygame.image.load("MFG gamejam/art/game3.png").convert_alpha()
game4 = pygame.image.load("MFG gamejam/art/game4.png").convert_alpha()
game5 = pygame.image.load("MFG gamejam/art/game5.png").convert_alpha()
game6 = pygame.image.load("MFG gamejam/art/game6.png").convert_alpha()

games = [game1, game2, game3, game4, game5, game6]

#modifiers
mod1 = pygame.image.load("MFG gamejam/art/mod1.png").convert_alpha()
mod2 = pygame.image.load("MFG gamejam/art/mod2.png").convert_alpha()
mod3 = pygame.image.load("MFG gamejam/art/mod3.png").convert_alpha()
mod4 = pygame.image.load("MFG gamejam/art/mod4.png").convert_alpha()
mod5 = pygame.image.load("MFG gamejam/art/mod5.png").convert_alpha()

mods = [mod1, mod2, mod3, mod4, mod5]