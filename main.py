import pygame
from sys import exit

# pygame setup

pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()
pygame.display.set_caption('Chess')

board_surface = pygame.image.load('graphics/gameboard.jpg')
board_surface = pygame.transform.scale(board_surface, (600,600))
# running = True


# while true:
while True:
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # running = False
            pygame.quit()
            exit()

    screen.fill('white')
    screen.blit(board_surface,(100,100)) # block image transfer (surface, pos)

    # RENDER YOUR GAME HERE

    # draw all of out element 
    # update everything
    pygame.display.update()

    # flip() the display to put your work on screen
    # pygame.display.flip()

    clock.tick(60)  # limits FPS to 60, no need for minimum fps, 2d game, modern pc


pygame.quit()