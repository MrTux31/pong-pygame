import random

from paddle.paddle import Paddle
import pygame

class AIPaddle(Paddle):


    def __init__(self, x, y, *groups):
        super().__init__(x, y,*groups)
        self.speed = 5
    def handle_move(self, screen_rect: pygame.Rect, ball_rect: pygame.Rect):
        
        #Ball moving up
        if ball_rect.centery < (self.rect.top ): 
            self.rect.y -= self.speed #Moving up the paddle
            if self.rect.top <= screen_rect.top: #If it's beyond the top
                self.rect.top = screen_rect.top #replacing the player
        #Ball moving down
        elif ball_rect.centery > (self.rect.bottom ):
            self.rect.y += self.speed
            if self.rect.bottom >= screen_rect.bottom:
                self.rect.bottom = screen_rect.bottom

    def update(self, screen_rect: pygame.Rect, ball_rect: pygame.Rect):
        self.handle_move(screen_rect, ball_rect)
