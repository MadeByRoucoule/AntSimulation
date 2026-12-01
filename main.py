import pygame
import sys

# Files Imports
from config import *
from world import World
from ui import UI

class Game():
    def __init__(self):

        # INIT
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True

        self.world = World(WORLD_WIDTH, WORLD_HEIGHT)

        self.ui = UI()

    def reset_simulation(self):
        self.world = World(WORLD_WIDTH, WORLD_HEIGHT)

        self.ui.fps_history.clear()
        self.ui.last_fps_sample = pygame.time.get_ticks()

        # Reset the clock after world generation
        self.clock = pygame.time.Clock()

    def handle_events(self):
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False

            elif self.ui.handle_event(event) == "reset":
                self.reset_simulation()

    def run(self):
        while self.running:

            dt = min(self.clock.tick(FPS) / 1000.0, 0.1)

            self.handle_events()
            self.world.update(dt)

            self.screen.fill(BG_COLOR)
            self.world.draw(self.screen)
            self.ui.draw(self.screen, self.world, self.clock.get_fps())

            pygame.display.flip()

        pygame.quit()
        sys.exit()



if __name__ == "__main__":
    game = Game()
    game.run()