import pygame
import random

# Files Imports
from config import *
from ant import Ant
from obstacle import Obstacle

class World:
    def __init__(self, width:int, height:int):

        self.width = width
        self.height = height

        self.obstacles = []
        self.spawn_obstacles(OBSTACLE_COUNT)

        self.ants = []
        self.spawn_ants(ANT_COUNT)

    def spawn_obstacles(self, count):
        attempts = 0
        spawned = 0
        max_attempts = count * 100

        while spawned < count and attempts < max_attempts:
            attempts += 1 
            position = pygame.Vector2(random.uniform(OBSTACLE_SIZE, self.width-OBSTACLE_SIZE), 
                                                  random.uniform(OBSTACLE_SIZE, self.height-OBSTACLE_SIZE))

            if self.is_obstacle_position_valid(position, OBSTACLE_SIZE):
                self.obstacles.append(Obstacle(position, OBSTACLE_SIZE, OBSTACLE_COLOR))
                spawned += 1

    def is_obstacle_position_valid(self, position, radius):
        center = pygame.Vector2(self.width / 2, self.height / 2)
        if position.distance_to(center) <= SPAWN_RADIUS + radius:
            return False
        
        for obstacle in self.obstacles:
            if position.distance_to(obstacle.position) < obstacle.radius + radius:
                return False
        return True

    def spawn_ants(self, count):
        for _ in range(count):
            position = pygame.Vector2(self.width//2, self.height//2)
            rotation = pygame.Vector2(1,0).rotate(random.uniform(0, 360))
            self.ants.append(Ant(position, rotation, 
                                 ANT_SPEED, ANT_SIZE, 
                                 False, ANT_COLOR))

    def update(self, dt):
        for ant in self.ants:
            ant.update(dt, self)

    def draw(self, surface):
        pygame.draw.rect(surface, WORLD_COLOR, (0, 0, self.width, self.height), width=0)
        pygame.draw.rect(surface, WORLD_BORDER_COLOR, (0, 0, self.width, self.height), width=2)
        for obstacle in self.obstacles:
            obstacle.draw(surface)
        for ant in self.ants:
            ant.draw(surface)