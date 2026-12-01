import pygame
import random
import math


class Obstacle:
    def __init__(self, position, radius, color):
        self.position = position
        self.radius = radius
        self.color = color

        # Graine stable pour que chaque pierre garde toujours la même forme
        seed = (
            int(position.x * 73856093)
            ^ int(position.y * 19349663)
            ^ int(radius * 83492791)
        )
        self.rng = random.Random(seed)

        self.sprite = self.generate_sprite()

    def _clamp_color(self, color):
        return tuple(max(0, min(255, int(c))) for c in color)

    def _make_darker(self, color, amount):
        return self._clamp_color(tuple(c * (1 - amount) for c in color))

    def _make_lighter(self, color, amount):
        return self._clamp_color(tuple(c + (255 - c) * amount for c in color))

    def generate_sprite(self):
        scale = 4
        base_radius = self.radius * scale

        padding = math.ceil(base_radius * 0.6)
        side = math.ceil(base_radius * 2 + padding * 2)

        sprite = pygame.Surface((side, side), pygame.SRCALPHA)
        center = pygame.Vector2(side / 2, side / 2)

        base_color = self.color
        shadow_color = (0, 0, 0, 55)
        dark_color = self._make_darker(base_color, 0.18)
        darker_color = self._make_darker(base_color, 0.28)
        light_color = self._make_lighter(base_color, 0.18)
        spot_color = self._make_darker(base_color, 0.10)

        # -------- forme principale irrégulière --------
        point_count = self.rng.randint(10, 14)
        raw_points = []

        for i in range(point_count):
            angle = (i / point_count) * math.tau
            angle += math.radians(self.rng.uniform(-8, 8))

            # On garde la forme dans le rayon pour rester cohérent avec la collision circulaire
            local_radius = base_radius * self.rng.uniform(0.78, 0.98)

            x = center.x + math.cos(angle) * local_radius
            y = center.y + math.sin(angle) * local_radius
            raw_points.append((x, y))

        # -------- ombre portée --------
        shadow_offset = pygame.Vector2(base_radius * 0.12, base_radius * 0.12)
        shadow_points = [
            (x + shadow_offset.x, y + shadow_offset.y)
            for x, y in raw_points
        ]
        pygame.draw.polygon(sprite, shadow_color, shadow_points)

        # -------- pierre principale --------
        pygame.draw.polygon(sprite, base_color, raw_points)

        # contour léger
        pygame.draw.polygon(sprite, dark_color, raw_points, width=max(1, scale // 2))

        # -------- relief : ombre interne bas-droite --------
        inner_shadow = []
        for x, y in raw_points:
            vx = x - center.x
            vy = y - center.y
            inner_shadow.append((
                center.x + vx * 0.88 + base_radius * 0.05,
                center.y + vy * 0.88 + base_radius * 0.05
            ))
        pygame.draw.polygon(sprite, darker_color, inner_shadow)

        # -------- highlight haut-gauche --------
        highlight = []
        for x, y in raw_points:
            vx = x - center.x
            vy = y - center.y
            highlight.append((
                center.x + vx * 0.72 - base_radius * 0.10,
                center.y + vy * 0.72 - base_radius * 0.10
            ))
        pygame.draw.polygon(sprite, light_color, highlight)

        # -------- petites taches pour casser l'aspect trop propre --------
        for _ in range(self.rng.randint(2, 4)):
            angle = self.rng.uniform(0, math.tau)
            dist = self.rng.uniform(0, base_radius * 0.35)

            spot_center = pygame.Vector2(
                center.x + math.cos(angle) * dist - base_radius * 0.08,
                center.y + math.sin(angle) * dist - base_radius * 0.08
            )

            spot_radius = self.rng.uniform(base_radius * 0.08, base_radius * 0.16)

            pygame.draw.circle(
                sprite,
                spot_color,
                (round(spot_center.x), round(spot_center.y)),
                round(spot_radius)
            )

        return pygame.transform.smoothscale(
            sprite,
            (round(side / scale), round(side / scale))
        )

    def draw(self, surface):
        rect = self.sprite.get_rect(
            center=(round(self.position.x), round(self.position.y))
        )
        surface.blit(self.sprite, rect)