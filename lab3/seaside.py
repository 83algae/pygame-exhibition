"""Два варианта морского пейзажа, нарисованные примитивами Pygame."""

import argparse
from io import BytesIO
from math import cos, pi, sin
from pathlib import Path

import pygame


SIZE = (600, 402)
SKY = (163, 242, 250)
SEA = (66, 33, 214)
SAND = (241, 250, 0)
SUN = (255, 246, 24)
CLOUD = (251, 252, 251)
CLOUD_EDGE = (130, 160, 163)


def draw_cloud(surface, x, y, ellipses):
    for dx, dy, width, height in ellipses:
        box = pygame.Rect(x + dx, y + dy, width, height)
        pygame.draw.ellipse(surface, CLOUD, box)
        pygame.draw.ellipse(surface, CLOUD_EDGE, box, 1)


def draw_sun(surface, with_rays):
    center = (534, 56) if not with_rays else (518, 64)
    if not with_rays:
        pygame.draw.circle(surface, SUN, center, 37)
        return
    points = []
    for vertex in range(120):
        angle = vertex * pi / 60
        radius = 58 if vertex % 2 == 0 else 46
        points.append((round(center[0] + radius * cos(angle)),
                       round(center[1] + radius * sin(angle))))
    pygame.draw.polygon(surface, SUN, points)


def draw_sailboat(surface, x, y, width):
    boat = pygame.Surface((240, 126), pygame.SRCALPHA)
    hull = (174, 76, 8)
    edge = (137, 71, 48)
    pygame.draw.polygon(boat, hull,
                        [(0, 95), (239, 95), (174, 124), (29, 124), (18, 122),
                         (9, 115), (3, 106)])
    pygame.draw.lines(boat, edge, True,
                      [(0, 95), (239, 95), (174, 124), (29, 124), (18, 122),
                       (9, 115), (3, 106)])
    pygame.draw.line(boat, edge, (31, 96), (31, 123))
    pygame.draw.line(boat, edge, (174, 96), (174, 123))
    pygame.draw.rect(boat, (21, 22, 19), (84, 0, 6, 96))
    sail = [(90, 1), (145, 47), (90, 94), (107, 46)]
    pygame.draw.polygon(boat, (224, 211, 146), sail)
    pygame.draw.lines(boat, (147, 145, 104), True, sail)
    pygame.draw.line(boat, (147, 145, 104), (107, 46), (144, 47))
    pygame.draw.circle(boat, (16, 14, 13), (189, 106), 9)
    pygame.draw.circle(boat, CLOUD, (189, 106), 6)
    scaled = pygame.transform.smoothscale(boat, (width, round(width * 126 / 240)))
    surface.blit(scaled, (x, y))


def draw_umbrella(surface, x, y, width, height):
    canopy = round(width * 0.22)
    radius = width // 2
    pygame.draw.line(surface, (205, 136, 25), (x, y + canopy), (x, y + height),
                     max(2, width // 21))
    pygame.draw.polygon(surface, (240, 70, 60),
                        [(x - radius, y + canopy), (x, y), (x + radius, y + canopy)])
    for fraction in (-0.72, -0.48, -0.23, 0.0, 0.23, 0.48, 0.72):
        pygame.draw.line(surface, (180, 64, 50), (x, y),
                         (x + round(radius * fraction), y + canopy))


def draw_scene(surface, expanded=False):
    surface.fill(SKY)
    pygame.draw.rect(surface, SEA, (0, 186, SIZE[0], SIZE[1] - 186))
    pygame.draw.rect(surface, SAND, (0, 280, SIZE[0], SIZE[1] - 280))
    if expanded:
        shore = [(x, round(280 - 8 * sin(x * pi / 43))) for x in range(SIZE[0])]
        pygame.draw.polygon(surface, SEA, [(0, 265), (SIZE[0] - 1, 265), *reversed(shore)])
        pygame.draw.polygon(surface, SAND, [*shore, (SIZE[0] - 1, SIZE[1]), (0, SIZE[1])])

    draw_sun(surface, expanded)
    draw_cloud(surface, 107, 36, [
        (13, 0, 28, 27), (32, 0, 28, 27), (50, 0, 28, 27),
        (0, 11, 29, 28), (20, 13, 29, 28), (40, 13, 29, 28), (56, 13, 29, 28),
    ])
    if expanded:
        draw_cloud(surface, 228, 9, [
            (20, 0, 47, 53), (56, 1, 49, 52), (87, 0, 48, 54),
            (0, 21, 47, 55), (34, 25, 48, 55), (69, 25, 47, 55),
            (99, 25, 48, 55),
        ])
        draw_cloud(surface, 47, 98, [
            (22, 0, 46, 31), (52, 0, 47, 31), (81, 0, 46, 32),
            (0, 12, 46, 30), (31, 14, 48, 31), (64, 15, 47, 30), (91, 15, 45, 30),
        ])
        draw_sailboat(surface, 173, 152, 102)

    draw_sailboat(surface, 321, 110, 240)
    draw_umbrella(surface, 95, 234, 138, 149)
    if expanded:
        draw_umbrella(surface, 206, 270, 53, 100)


def main():
    parser = argparse.ArgumentParser(description="Нарисовать морской пейзаж в Pygame.")
    parser.add_argument("version", choices=("1_1", "1_2"), help="Номер образца")
    parser.add_argument("--save", type=Path, metavar="PNG", help="Сохранить рисунок в файл")
    args = parser.parse_args()
    expanded = args.version == "1_2"
    if args.save:
        surface = pygame.Surface(SIZE)
        draw_scene(surface, expanded)
        with BytesIO() as png:
            pygame.image.save(surface, png, "image.png")
            args.save.write_bytes(png.getvalue())
        return

    pygame.init()
    try:
        screen = pygame.display.set_mode(SIZE)
        pygame.display.set_caption(f"Морской пейзаж {args.version}")
        draw_scene(screen, expanded)
        pygame.display.flip()
        while pygame.event.wait().type != pygame.QUIT:
            pass
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
