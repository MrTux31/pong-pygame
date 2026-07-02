import pygame

from ball import Ball
from paddle.ai_paddle import AIPaddle
from paddle.player_paddle import PlayerPaddle

#Pygame settings
pygame.init()
screen = pygame.display.set_mode((1000,600))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()

#Paddles
player = PlayerPaddle(50,screen.get_height()/2)
ai_paddle = AIPaddle(screen.get_width() - 50,screen.get_height()/2)
paddle_group = pygame.sprite.Group(player, ai_paddle)

#Ball
ball = Ball(screen.get_rect().centerx, screen.get_rect().centery, screen.get_rect())
ball_group = pygame.sprite.GroupSingle(ball)

#Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
            
    #Background
    screen.fill('black')
    
    #White line
    line_rect = pygame.draw.line(screen,'white',(screen.get_width()/2, 0), (screen.get_width()/2,screen.get_height()),5)
    
    #Draw ball
    ball_group.draw(screen)
    ball_group.update(paddle_group)
    
    #Draw paddles
    paddle_group.draw(screen)
    player.update(screen.get_rect())
    ai_paddle.update(screen.get_rect(), ball.rect)
    
    pygame.display.update()
    clock.tick(60)