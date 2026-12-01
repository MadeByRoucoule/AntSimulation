import pygame
import random

from perlin_noise import PerlinNoise
from config import *


class Nest:
    def __init__(self, position, columns, rows, tile_size, ground_texture):
        self.position = position
        self.columns = columns
        self.rows = rows
        self.tile_size = tile_size
        self.ground_texture = ground_texture

        self.seed = random.randint(1, 999999)

        self.noise = PerlinNoise(
            octaves=NEST_NOISE_OCTAVES,
            seed=self.seed
        )

        self.noise_grid = []
        self.grid = []

        for _ in range(50):
            self.generate_noise()
            self.generate_grid()

            if self.remove_isolated_galleries():
                self.expand_galleries(NEST_GALLERY_RADIUS)
                break

            self.seed = random.randint(1, 999999)
            self.noise = PerlinNoise(
                octaves=NEST_NOISE_OCTAVES,
                seed=self.seed
            )
        else:
            raise RuntimeError("Unable to generate a connected nest")

        self.surface = pygame.Surface((
            self.columns * self.tile_size,
            self.rows * self.tile_size
        ))
        self.rebuild_surface()

    def generate_noise(self):
        self.noise_grid = []

        for y in range(self.rows):
            row = []

            for x in range(self.columns):
                value = self.noise([
                    x / self.columns,
                    y / self.columns
                ])

                row.append(value)

            self.noise_grid.append(row)

    def get_edge_factor(self, x, y):
        distance = min(
            x,
            self.columns - 1 - x,
            self.rows - 1 - y
        )

        factor = min(1.0, distance / NEST_EDGE_MARGIN)
        factor = factor ** 2 * (3 - 2 * factor)

        return factor

    def generate_grid(self):
        self.grid = []

        for y, row in enumerate(self.noise_grid):
            new_row = []

            for x, value in enumerate(row):
                factor = self.get_edge_factor(x, y)
                threshold = NEST_NOISE_THRESHOLD * factor

                if abs(value) < threshold:
                    new_row.append(1)
                else:
                    new_row.append(0)

            self.grid.append(new_row)

    def flood_fill(self, start_x, start_y):
        visited = set()
        stack = [(start_x, start_y)]

        while stack:
            x, y = stack.pop()

            if not (0 <= x < self.columns and 0 <= y < self.rows):
                continue

            if self.grid[y][x] == 0 or (x, y) in visited:
                continue

            visited.add((x, y))

            stack.extend([
                (x + 1, y),
                (x - 1, y),
                (x, y + 1),
                (x, y - 1)
            ])

        return visited

    def remove_isolated_galleries(self):
        largest_network = set()
        explored = set()

        for x in range(self.columns):
            if self.grid[0][x] == 1 and (x, 0) not in explored:
                network = self.flood_fill(x, 0)
                explored.update(network)

                if len(network) > len(largest_network):
                    largest_network = network

        if not largest_network:
            return False

        for y in range(self.rows):
            for x in range(self.columns):
                if (x, y) not in largest_network:
                    self.grid[y][x] = 0

        return True

    def expand_galleries(self, radius):
        new_grid = [row[:] for row in self.grid]

        for y in range(self.rows):
            for x in range(self.columns):
                if self.grid[y][x] == 1:
                    for dy in range(-radius, radius + 1):
                        for dx in range(-radius, radius + 1):
                            nx = x + dx
                            ny = y + dy

                            if 1 <= nx < self.columns - 1 and 0 <= ny < self.rows - 1:
                                if dx * dx + dy * dy <= radius * radius:
                                    new_grid[ny][nx] = 1

        self.grid = new_grid

    def rebuild_surface(self):
        distances = self.generate_distance_field()

        texture = pygame.Surface(
            (self.columns, self.rows)
        )

        for y in range(self.rows):
            depth = y / max(1, self.rows - 1)

            for x in range(self.columns):
                sample = self.ground_texture.get_at((
                    x % self.ground_texture.get_width(),
                    y % self.ground_texture.get_height()
                ))

                variation = [
                    sample[i] - WORLD_COLOR[i]
                    for i in range(3)
                ]

                if self.grid[y][x] == 0:
                    base_color = NEST_WALL_COLOR
                    brightness = 1 - depth * NEST_DEPTH_DARKNESS
                else:
                    base_color = NEST_GALLERY_COLOR

                    shadow = max(
                        0,
                        1 - distances[y][x] / NEST_SHADOW_DISTANCE
                    )

                    brightness = 1 - shadow * NEST_SHADOW_STRENGTH

                color = tuple(
                    max(0, min(255, int(
                        (base_color[i] + variation[i]) * brightness
                    )))
                    for i in range(3)
                )

                texture.set_at((x, y), color)

        self.surface = texture

    def generate_distance_field(self):
        max_distance = NEST_SHADOW_DISTANCE

        distances = [
            [
                0 if self.grid[y][x] == 0 else max_distance
                for x in range(self.columns)
            ]
            for y in range(self.rows)
        ]

        # Forward pass
        for y in range(self.rows):
            for x in range(self.columns):

                if x > 0:
                    distances[y][x] = min(
                        distances[y][x],
                        distances[y][x - 1] + 1
                    )

                if y > 0:
                    distances[y][x] = min(
                        distances[y][x],
                        distances[y - 1][x] + 1
                    )

        # Backward pass
        for y in range(self.rows - 1, -1, -1):
            for x in range(self.columns - 1, -1, -1):

                if x < self.columns - 1:
                    distances[y][x] = min(
                        distances[y][x],
                        distances[y][x + 1] + 1
                    )

                if y < self.rows - 1:
                    distances[y][x] = min(
                        distances[y][x],
                        distances[y + 1][x] + 1
                    )

        return distances

    def draw(self, surface):
        surface.blit(self.surface, self.position)