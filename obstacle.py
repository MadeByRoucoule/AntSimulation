import pygame

class Obstacle:
    def __init__(self, position:pygame.Vector2, radius:float, color:tuple):
        self.position = position
        self.radius = radius
        self.color = color

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, self.position, self.radius)