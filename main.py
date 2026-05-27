import pygame
from sys import exit

# pygame setup

pygame.init()
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption('Chess')
clock = pygame.time.Clock()
test_font = pygame.font.Font('font/AlteHaasGroteskBold.ttf', 50) # two arguments: font type and size, default is None and 0, which means default font and size 20


board_surf = pygame.image.load('graphics/gameboard.jpg').convert()
board_surf = pygame.transform.scale(board_surf, (600,600))
text_surf = test_font.render('My game', True, 'Black') # three arguments: text info, AA, color

queen_surf = pygame.image.load('pieces/white-queen.png').convert_alpha()
queen_surf2 = pygame.transform.scale_by(queen_surf, 0.65) # scale the image to 75% of its original size
queen_rect = queen_surf2.get_rect(midbottom = (500,700))

white_pawn_surf = pygame.image.load('pieces/white-pawn.png').convert_alpha()
white_pawn_surf2 = pygame.transform.scale_by(white_pawn_surf, 0.65) # scale the image to 75% of its original size
white_pawn_rect = white_pawn_surf2.get_rect(midbottom = (660,625))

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
    screen.blit(board_surf,(100,100)) # blit = block image transfer (surf, pos)
    screen.blit(text_surf, (0, 0))

    queen_rect.x -= 4
    if queen_rect.right < 0: 
        queen_rect.left = 800
    screen.blit(queen_surf2, queen_rect)
    screen.blit(white_pawn_surf2, white_pawn_rect)

    # RENDER YOUR GAME HERE

    # draw all of out element 
    # update everything
    pygame.display.update()

    # flip() the display to put your work on screen
    # pygame.display.flip()

    clock.tick(60)  # limits FPS to 60, no need for minimum fps, 2d game, modern pc

pygame.quit()