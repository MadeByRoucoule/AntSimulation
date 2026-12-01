import pygame
import random
import math

# Files Imports
from config import *
from ant import Ant
from obstacle import Obstacle
from nest import Nest

class World:
    def __init__(self, width:int, height:int):

        self.width = width
        self.height = height

        self.world_surface = self.generate_world_surface()

        self.obstacles = []
        self.spawn_obstacles(OBSTACLE_COUNT)

        self.nest = Nest(
            pygame.Vector2(0, self.height),
            NEST_COLUMNS,
            NEST_ROWS,
            NEST_TILE_SIZE,
            self.world_surface
        )

        self.generate_collision_grid()

        self.ants = []
        self.spawn_ants(ANT_COUNT)

    def generate_collision_grid(self):
        self.collision_grid = [[1 for _ in range(self.width)] for _ in range(self.height + self.nest.rows)]

        for obstacle in self.obstacles:
            min_x = max(0, math.floor(obstacle.position.x - obstacle.radius))
            max_x = min(self.width, math.ceil(obstacle.position.x + obstacle.radius))

            min_y = max(0, math.floor(obstacle.position.y - obstacle.radius))
            max_y = min(self.height, math.ceil(obstacle.position.y + obstacle.radius))

            for y in range(min_y, max_y):
                for x in range(min_x, max_x):
                    cell_center = pygame.Vector2(x + 0.5, y + 0.5)
                    if cell_center.distance_squared_to(obstacle.position) <= obstacle.radius ** 2:
                        self.collision_grid[y][x] = 0

        for y in range(self.nest.rows):
            for x in range(self.nest.columns):
                global_x = x + int(self.nest.position.x)
                global_y = y + int(self.nest.position.y)

                self.collision_grid[global_y][global_x] = self.nest.grid[y][x]
            
    def is_walkable(self, position):
        if 0 <= position.x < len(self.collision_grid[0]) and 0 <= position.y < len(self.collision_grid):
            return self.collision_grid[int(position.y)][int(position.x)] == 1

        return False

    def is_circle_walkable(self, position, radius):
        if not self.is_walkable(position):
            return False

        for angle in range(0, 360, 45):

            offset = pygame.Vector2(radius, 0).rotate(angle)
            point = position + offset

            if not self.is_walkable(point):
                return False

        return True

    def get_collision_normal(self, position, radius):
        normal = pygame.Vector2(0, 0)

        for angle in range(0, 360, 45):
            offset = pygame.Vector2(radius, 0).rotate(angle)
            point = position + offset

            if not self.is_walkable(point):
                normal -= offset

        if normal.length_squared() > 0.000001:
            return normal.normalize()
        
        return None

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

    def generate_world_surface(self):
        surface = pygame.Surface((self.width, self.height))
        surface.fill(WORLD_COLOR)

        rng = random.Random()

        for _ in range(WORLD_PATCH_COUNT):
            color = rng.choice([WORLD_PATCH_COLOR, WORLD_PATCH_COLOR_2])

            patch_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)

            center = pygame.Vector2(
                rng.uniform(0, self.width),
                rng.uniform(0, self.height)
            )

            width = rng.randint(40, 110)
            height = rng.randint(25, 70)

            rect = pygame.Rect(0, 0, width, height)
            rect.center = (round(center.x), round(center.y))

            pygame.draw.ellipse(
                patch_surface,
                (*color, rng.randint(18, 28)),
                rect
            )

            surface.blit(patch_surface, (0, 0))

        for _ in range(WORLD_DOT_COUNT):
            color = rng.choice([WORLD_DOT_COLOR, WORLD_DOT_COLOR_2])

            x = rng.randint(0, self.width - 1)
            y = rng.randint(0, self.height - 1)
            radius = rng.randint(1, 2)

            pygame.draw.circle(surface, color, (x, y), radius)

        return surface

    def update(self, dt):
        for ant in self.ants:
            ant.update(dt, self)

    def draw(self, surface):
        # World
        surface.blit(self.world_surface, (0, 0))
        # Obstacles
        for obstacle in self.obstacles:
            obstacle.draw(surface)
        # Nest
        self.nest.draw(surface)
        # Ants
        for ant in self.ants:
            ant.draw(surface)