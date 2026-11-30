import pygame
import sys

# Files Imports
from config import *
from world import World

class Game():
    def __init__(self):

        # INIT
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True

        self.world = World(WORLD_WIDTH, WORLD_HEIGHT)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def run(self):
        while self.running:

            dt = min(self.clock.tick(FPS) / 1000.0, 0.1)

            self.handle_events()
            self.world.update(dt)
            self.screen.fill(BG_COLOR)
            self.world.draw(self.screen)
            pygame.display.flip()

        pygame.quit()
        sys.exit()



if __name__ == "__main__":
    game = Game()
    game.run()