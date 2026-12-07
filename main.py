import pygame
from settings import *

class game:

    def __init__(self):
        pygame.init()
        pygame.display.set_caption('TDAH')
        self.display_surface = pygame.display.set_mode((window_width, window_height))
        self.clock = pygame.time.Clock()
        self.running = True

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            while True:
                
                pygame.display.flip()
                self.clock.tick(tickSpeed)

        pygame.quit()

Game = game()
Game.run 