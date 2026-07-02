import pygame

class Paddle(pygame.sprite.Sprite):
    PADDLE_SPEED = 10
    def __init__(self, x, y, *groups):
        super().__init__(*groups)
        
        self.image = pygame.surface.Surface((10,100))
        self.image.fill('white')
        self.rect = self.image.get_rect(center=(x,y))
        self.speed = self.PADDLE_SPEED