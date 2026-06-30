import pygame

from paddle.paddle import Paddle

class PlayerPaddle(Paddle):
    def __init__(self, x, y, *groups):
        super().__init__(x, y,*groups)
        
    def handle_move(self, screen_rect: pygame.Rect):
        keys = pygame.key.get_pressed()
        #Up
        if keys[pygame.K_z]: # z pressed
            self.rect.y -= Paddle.PADDLE_SPEED #Moving 
            if self.rect.top <= screen_rect.top: #If it's beyond the top
                self.rect.top = screen_rect.top #replacing the player
        #Down
        elif keys[pygame.K_s]: # s pressed
            self.rect.y += Paddle.PADDLE_SPEED
            if self.rect.bottom >= screen_rect.bottom:
                self.rect.bottom = screen_rect.bottom

    def update(self, screen_rect: pygame.Rect):
        self.handle_move(screen_rect)
        