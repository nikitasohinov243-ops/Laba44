import pygame
from pygame import *

display = (800, 640)
bg_color = "#004400"

def main():
    pygame.init()
    screen = pygame.display.set_mode(display)
    pygame.display.set_caption("Super Gay Boy")
    bg = Surface((800,640))

    bg.fill(bg_color)

    clock = pygame.time.Clock()

    while True:
        for e in pygame.event.get():
            if e.type == QUIT:
                pygame.quit()
                return
            
        screen.blit(bg, (0,0))

        pygame.display.update()
        clock.tick(60)

if __name__ == "__main__":
    main()