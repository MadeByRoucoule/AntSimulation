import pygame
from collections import deque


class UI:
    # Colors from the original SVG
    BACKGROUND = (25, 29, 27)
    TEXT_PRIMARY = (228, 230, 223)
    TEXT_SECONDARY = (173, 181, 172)
    TEXT_MUTED = (143, 153, 144)
    TEXT_DESCRIPTION = (162, 170, 160)
    TEXT_FOOTER = (113, 125, 115)

    ACCENT = (145, 184, 148)
    DIVIDER = (56, 63, 56)
    BAR_BACKGROUND = (55, 63, 56)

    def __init__(self):
        # Original SVG: 640 × 640
        # Current window: 800 × 800
        self.scale = 800 / 640

        self.fonts = {}

        self.fps_history = deque(maxlen=20)
        self.last_fps_sample = 0

        self.reset_button = pygame.Rect(
            *self.position(425, 553),
            round(194 * self.scale),
            round(35 * self.scale)
        )

    def get_font(self, size, bold=False):
        key = (size, bold)

        if key not in self.fonts:
            self.fonts[key] = pygame.font.SysFont(
                "Arial",
                round(size * self.scale),
                bold=bold
            )

        return self.fonts[key]

    def position(self, x, y):
        return (
            round(x * self.scale),
            round(y * self.scale)
        )

    def text(self, surface, content, x, y, size,
             color, bold=False, align="left",
             spacing=0):

        font = self.get_font(size, bold)

        x, y = self.position(x, y)

        # Match SVG text baseline
        y -= font.get_ascent()

        if spacing > 0:
            spacing *= self.scale
            cursor_x = float(x)

            for character in content:
                image = font.render(
                    character, True, color
                )

                surface.blit(
                    image,
                    (round(cursor_x), y)
                )

                cursor_x += (
                    image.get_width() + spacing
                )

        else:
            image = font.render(content, True, color)

            if align == "right":
                x -= image.get_width()

            surface.blit(image, (x, y))

    def divider(self, surface, y):
        pygame.draw.line(
            surface,
            self.DIVIDER,
            self.position(425, y),
            self.position(623, y),
            1
        )

    def section_title(self, surface, content, y):
        self.text(
            surface, content,
            425, y, 10,
            self.TEXT_MUTED,
            spacing=1.7
        )

    def stat(self, surface, label, value, y):
        self.text(
            surface, label,
            425, y, 12,
            self.TEXT_SECONDARY
        )

        self.text(
            surface, str(value),
            619, y, 13,
            self.TEXT_PRIMARY,
            align="right"
        )

    def draw_population_bar(self, surface, ratio):
        x, y = self.position(425, 209)

        width = round(194 * self.scale)
        height = round(5 * self.scale)

        pygame.draw.rect(
            surface,
            self.BAR_BACKGROUND,
            (x, y, width, height),
            border_radius=height // 2
        )

        filled_width = round(width * ratio)

        if filled_width > 0:
            pygame.draw.rect(
                surface,
                self.ACCENT,
                (x, y, filled_width, height),
                border_radius=height // 2
            )

    def draw_fps_graph(self, surface, fps):
        now = pygame.time.get_ticks()

        # Sample FPS every 250 ms
        if now - self.last_fps_sample >= 250:
            self.fps_history.append(fps)
            self.last_fps_sample = now

        if len(self.fps_history) < 2:
            return

        points = []

        for i, value in enumerate(self.fps_history):
            x = 425 + i * (194 / 19)

            # Graph range: 0–120 FPS
            value = max(0, min(120, value))
            y = 513 - (value / 120) * 40

            points.append(self.position(x, y))

        pygame.draw.lines(
            surface,
            self.ACCENT,
            False,
            points,
            2
        )

    def draw(self, surface, world, fps):

        # Panel background
        pygame.draw.rect(
            surface,
            self.BACKGROUND,
            (
                world.width,
                0,
                surface.get_width() - world.width,
                surface.get_height()
            )
        )

        # Dynamic statistics
        total = len(world.ants)

        underground = sum(
            ant.position.y >= world.nest.position.y
            for ant in world.ants
        )

        outside = total - underground
        ratio = outside / total if total > 0 else 0

        # ---------- HEADER ----------

        pygame.draw.circle(
            surface,
            self.ACCENT,
            self.position(428, 33),
            round(4 * self.scale)
        )

        self.text(
            surface, "SIMULATION ACTIVE",
            440, 37, 10,
            self.ACCENT,
            spacing=2
        )

        self.text(
            surface, "Ant Simulation",
            424, 70, 23,
            self.TEXT_PRIMARY,
            bold=True
        )

        self.text(
            surface, "BUILD 0.2.0",
            425, 89, 11,
            self.TEXT_MUTED
        )

        self.divider(surface, 109)

        # ---------- COLONY OVERVIEW ----------

        self.section_title(
            surface, "COLONY OVERVIEW", 131
        )

        self.text(
            surface, str(total),
            425, 175, 38,
            self.TEXT_PRIMARY,
            bold=True
        )

        self.text(
            surface, "Total population",
            425, 193, 11,
            self.TEXT_DESCRIPTION
        )

        self.draw_population_bar(surface, ratio)

        self.stat(
            surface, "Foraging area", outside, 239
        )

        self.stat(
            surface, "Underground", underground, 263
        )

        self.divider(surface, 284)

        # ---------- ENVIRONMENT ----------

        self.section_title(
            surface, "ENVIRONMENT", 308
        )

        self.stat(
            surface, "Obstacles",
            len(world.obstacles), 336
        )

        dimensions = (
            f"{world.nest.columns} × "
            f"{world.nest.rows}"
        )

        self.stat(
            surface, "Nest dimensions",
            dimensions, 361
        )

        self.divider(surface, 385)

        # ---------- PERFORMANCE ----------

        self.section_title(
            surface, "PERFORMANCE", 409
        )

        self.text(
            surface, f"{fps:.0f}",
            425, 453, 33,
            self.ACCENT,
            bold=True
        )

        self.text(
            surface, "FPS",
            477, 453, 12,
            self.TEXT_MUTED
        )

        self.draw_fps_graph(surface, fps)

        self.draw_reset_button(surface)

        # ---------- FOOTER ----------

        self.text(
            surface, "COLONY OBSERVATION SYSTEM",
            425, 615, 10,
            self.TEXT_FOOTER,
            spacing=1
        )

    def draw_reset_button(self, surface):
        hovered = self.reset_button.collidepoint(
            pygame.mouse.get_pos()
        )

        background = (55, 63, 56) if hovered else (39, 47, 41)

        # Background
        pygame.draw.rect(
            surface,
            background,
            self.reset_button,
            border_radius=5
        )

        # Border
        pygame.draw.rect(
            surface,
            self.ACCENT,
            self.reset_button,
            width=1,
            border_radius=5
        )

        # Text
        font = self.get_font(11, bold=True)

        text = font.render(
            "RESET SIMULATION",
            True,
            self.ACCENT
        )

        text_rect = text.get_rect(
            center=self.reset_button.center
        )

        surface.blit(text, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.reset_button.collidepoint(event.pos):
                    return "reset"

        return None