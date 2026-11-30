"""Пробный рисунок к заданию «Картинка на выставку».

Образец: Практика программирования на Python, МФТИ, CC BY.
https://web.archive.org/web/20210904205844/http://cs.mipt.ru/python/images/lab4/angry_smile.png
"""

import argparse
from io import BytesIO
from pathlib import Path

import pygame


def draw_angry_face(surface):
    surface.fill((217, 217, 217))
    black = (0, 0, 0)
    pygame.draw.circle(surface, (255, 255, 0), (200, 200), 100)
    pygame.draw.circle(surface, black, (200, 200), 100, 1)
    for center, radius in [((150, 180), 20), ((250, 180), 15)]:
        pygame.draw.circle(surface, (255, 0, 0), center, radius)
        pygame.draw.circle(surface, black, center, radius, 1)
        pygame.draw.circle(surface, black, center, 8)
    pygame.draw.polygon(surface, black, [(103, 117), (183, 166), (177, 175), (98, 126)])
    pygame.draw.polygon(surface, black, [(219, 166), (299, 136), (302, 145), (223, 175)])
    pygame.draw.rect(surface, black, (150, 250, 100, 20))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--save", metavar="PNG", help="Сохранить рисунок в PNG без открытия окна")
    args = parser.parse_args()
    if args.save:
        surface = pygame.Surface((400, 400))
        draw_angry_face(surface)
        output = Path(args.save)
        with BytesIO() as png:
            pygame.image.save(surface, png, "image.png")
            output.write_bytes(png.getvalue())
        return
    pygame.init()
    try:
        screen = pygame.display.set_mode((400, 400))
        pygame.display.set_caption("Злой смайлик")
        draw_angry_face(screen)
        pygame.display.flip()
        while pygame.event.wait().type != pygame.QUIT:
            pass
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
