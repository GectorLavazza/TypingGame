import pygame

from settings import HEIGHT, WIDTH


class Sprite(pygame.sprite.Sprite):
    def __init__(self, *group):
        super().__init__(*group)


class Letter(Sprite):
    def __init__(self, screen, pos, symbol, line_y, *group):
        super().__init__(*group)

        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        self.image.fill('red')

        self.rect = self.image.get_rect()
        self.rect.center = pos

        self.symbol = symbol
        self.line_y = line_y
        self.line_rect = pygame.Rect(-10, line_y, WIDTH + 30, 1)

        self.screen = screen

    def update(self, dt, current_key):
        self.rect.centery += 2 * dt

        if self.rect.centery > HEIGHT + 50:
            self.kill()

        if current_key == self.symbol and self.rect.colliderect(self.line_rect):
            self.kill()

        # pygame.draw.rect(self.screen, 'yellow', self.line_rect)
