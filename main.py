import pygame
import random
import sys

# Files Imports
from config import *
from ant import Ant

class Game():
    def __init__(self):

        # INIT
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True

        self.ants = []

        self.spawn_ants(ANT_COUNT)

    def spawn_ants(self, count):
        for ant in range(count):
            position = pygame.Vector2(SCREEN_WIDTH//2, SCREEN_HEIGHT//2) #pygame.Vector2(random.uniform(0, SCREEN_WIDTH), random.uniform(0, SCREEN_HEIGHT))
            rotation = pygame.Vector2(1,0).rotate(random.uniform(0, 360))
            self.ants.append(Ant(position, 
                                 rotation, 
                                 ANT_SPEED, 
                                 ANT_SIZE))

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def update(self, dt):
        for ant in self.ants:
            ant.update(dt)

    def draw(self):
        self.screen.fill(BG_COLOR)
        for ant in self.ants:
            ant.draw(self.screen)
        pygame.display.flip()

    def run(self):
        while self.running:

            dt = min(self.clock.tick(FPS) / 1000.0, 0.1)

            self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()
        sys.exit()



if __name__ == "__main__":
    game = Game()
    game.run()