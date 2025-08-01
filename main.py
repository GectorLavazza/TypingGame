import asyncio
from sys import exit
from time import time

import pygame

from settings import *
from sprites import Letter
from ui import Text


async def main():

    pygame.init()
    pygame.mouse.set_visible(True)

    flags = pygame.DOUBLEBUF | pygame.SCALED
    screen = pygame.display.set_mode(screen_size, flags, depth=8, vsync=1)
    pygame.display.set_caption('Some Game')

    running = 1
    clock = pygame.time.Clock()

    last_time = time()

    streak = Text(screen, 20, 'white', (CENTER[0], HEIGHT - 30), center_align=True, shade=False)
    keys_pressed = Text(screen, 20, 'white', (10, 10), shade=False)

    playing = 1

    line_y = HEIGHT - 100

    letters_g = pygame.sprite.Group()
    letter = Letter(screen, (CENTER[0], -10), 's', line_y, letters_g)

    current_key = ''
    key_timer = 0
    key_pressed = False

    while running:
        dt = time() - last_time
        dt *= 60
        last_time = time()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = 0

            elif event.type == pygame.KEYDOWN:
                if event.unicode:
                    current_key = event.unicode
                else:
                    current_key = pygame.key.name(event.key)

                key_pressed = True

        if keys_pressed:
            key_timer += dt

        if key_timer >= 20:
            key_pressed = False
            key_timer = 0
            current_key = ''

        screen.fill('black')

        letters_g.update(dt, current_key)
        letters_g.draw(screen)

        pygame.draw.line(screen, 'white', (-10, line_y), (WIDTH + 10, line_y))

        streak.update('Current: 0 Highest: 0')

        keys_pressed.update(current_key)

        pygame.display.update(pygame.Rect(0, 0, WIDTH, HEIGHT))
        clock.tick(FPS)

        await asyncio.sleep(0)

    pygame.quit()
    exit()


if __name__ == '__main__':
    asyncio.run(main())
