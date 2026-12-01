import pygame
import random
import math

# Files Imports
from config import *

class Ant():
    sprite_cache = {}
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
        self.move(dt, world)

    def move(self, dt, world):
        distance = self.speed * dt
        steps = max(1, math.ceil(distance / ANT_MAX_STEP))
        step_distance = distance / steps

        for _ in range(steps):
            next_position = self.position + self.direction * step_distance

            if world.is_circle_walkable(next_position, self.size):
                self.position = next_position
            else:
                normal = world.get_collision_normal(next_position, self.size)

                if normal is not None and self.direction.dot(normal) < 0:
                    self.direction = self.direction.reflect(normal)
                else:
                    self.direction = self.direction.rotate(random.uniform(90, 270))

    def generate_sprite(self, angle):
        scale = ANT_SPRITE_SCALE
        radius = self.size * scale
        side = math.ceil(radius * 2 + scale * 2)
        sprite = pygame.Surface((side, side),pygame.SRCALPHA)
        center = pygame.Vector2(side / 2, side / 2)

        def point(x, y):
            return (
                round(center.x + x * radius),
                round(center.y + y * radius)
            )

        color = self.color
        line_width = max(1, round(radius * 0.17))

        for side_sign in [-1, 1]:
            for x in [-0.3, 0, 0.3]:
                pygame.draw.lines(
                    sprite,
                    color,
                    False,
                    [
                        point(x, 0),
                        point(x - 0.15, 0.6 * side_sign),
                        point(x + 0.15, 0.9 * side_sign)
                    ],
                    line_width
                )

        for side_sign in [-1, 1]:
            pygame.draw.lines(
                sprite,
                color,
                False,
                [
                    point(0.65, 0),
                    point(0.85, 0.35 * side_sign),
                    point(1.0, 0.5 * side_sign)
                ],
                line_width
            )

        pygame.draw.circle(
            sprite,
            color,
            point(-0.55, 0),
            radius * 0.45
        )

        pygame.draw.circle(
            sprite,
            color,
            point(0.1, 0),
            radius * 0.28
        )

        pygame.draw.circle(
            sprite,
            color,
            point(0.65, 0),
            radius * 0.32
        )

        return pygame.transform.rotozoom(
            sprite,
            -angle,
            1 / scale
        )

    def draw(self, surface):
        angle = self.direction.as_polar()[1]

        angle = (
            round(angle / ANT_ROTATION_STEP)
            * ANT_ROTATION_STEP
        ) % 360

        key = (self.size, self.color, angle)

        if key not in Ant.sprite_cache:
            Ant.sprite_cache[key] = self.generate_sprite(angle)

        sprite = Ant.sprite_cache[key]

        rect = sprite.get_rect(
            center=(
                round(self.position.x),
                round(self.position.y)
            )
        )

        surface.blit(sprite, rect)
        
    def wander(self):
        self.direction = self.direction.rotate(random.uniform(-ANT_WANDER_ANGLE, ANT_WANDER_ANGLE))
  
    def grab_food(self):
        pass