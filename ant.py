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

    def update(self, dt):
        self.wander()
        self.move(dt)
        self.handle_collisions()

    def move(self, dt):
        move = self.direction * self.speed * dt
        self.position += move

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.position.x, self.position.y), self.size)

    def wander(self):
        self.direction = self.direction.rotate(random.uniform(-ANT_WANDER_ANGLE, ANT_WANDER_ANGLE))

    def handle_collisions(self):
        if self.position.x < self.size:
            self.position.x = self.size
            self.direction.x = abs(self.direction.x)
        if self.position.x > SCREEN_WIDTH-self.size:
            self.position.x = SCREEN_WIDTH-self.size
            self.direction.x = -abs(self.direction.x)

        if self.position.y < self.size:
            self.position.y = self.size
            self.direction.y = abs(self.direction.y)
        if self.position.y > SCREEN_HEIGHT-self.size:
            self.position.y = SCREEN_HEIGHT-self.size
            self.direction.y = -abs(self.direction.y)

        # if self.position.x < 0+self.size or self.position.x > SCREEN_WIDTH-self.size : 
        #     self.direction.x *= -1
        # if self.position.y < 0+self.size or self.position.y > SCREEN_HEIGHT-self.size : 
        #     self.direction.y *= -1

    def grab_food(self):
        pass