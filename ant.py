import pygame
import random

# Files Imports
from config import *

class Ant():
    def __init__(self,
                 position:pygame.Vector2, 
                 direction:pygame.Vector2, 
                 speed:float = 500, 
                 size:float = 5,
                 hold_food:bool = False,
                 color:tuple = (255,0,0)):
        
        self.position = position
        if direction.length() != 0:
            self.direction = direction.normalize()
        else:
            self.direction = pygame.Vector2(1, 0)
        self.speed = speed
        self.size = size 
        self.hold_food = hold_food
        self.color = color


    def update(self, dt, world):
        self.wander()
        self.move(dt)
        self.handle_border_collisions(world)
        self.handle_obstacle_collisions(world)

    def move(self, dt):
        move = self.direction * self.speed * dt
        self.position += move

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.position.x, self.position.y), self.size)

    def wander(self):
        self.direction = self.direction.rotate(random.uniform(-ANT_WANDER_ANGLE, ANT_WANDER_ANGLE))

    def handle_border_collisions(self, world):
        if self.position.x < self.size:
            self.position.x = self.size
            self.direction.x = abs(self.direction.x)
        if self.position.x > world.width-self.size:
            self.position.x = world.width-self.size
            self.direction.x = -abs(self.direction.x)

        if self.position.y < self.size:
            self.position.y = self.size
            self.direction.y = abs(self.direction.y)
        if self.position.y > world.height-self.size:
            self.position.y = world.height-self.size
            self.direction.y = -abs(self.direction.y)

    def handle_obstacle_collisions(self, world):
        for obstacle in world.obstacles:
            if self.position.distance_to(obstacle.position) < self.size + obstacle.radius:

                normal = self.position - obstacle.position
                if normal.length_squared() > 0:
                    normal = normal.normalize()
                else: 
                    normal = pygame.Vector2(1, 0)
                
                self.position = obstacle.position + normal * (self.size + obstacle.radius)

                if self.direction.dot(normal) < 0:
                    self.direction = self.direction.reflect(normal)
                
    def grab_food(self):
        pass