import pygame

from ball import Ball
from paddle.ai_paddle import AIPaddle
from paddle.player_paddle import PlayerPaddle

def display_sore():
    score_player_surface = game_font.render(str(player_score), False, 'white')
    score_ai_surface = game_font.render(str(ai_score), False, 'white')
    rect_score_player = score_player_surface.get_rect(center = (screen.get_width() / 4, 50))
    rect_score_ai = score_ai_surface.get_rect(center = (screen.get_width() - (screen.get_width() / 4), 50))
    screen.blit(score_player_surface,rect_score_player)
    screen.blit(score_ai_surface,rect_score_ai)

def reset_ball():
    global ball
    ball.rect.center = screen.get_rect().center
    ball.x_speed = -5
    ball.y_speed = 0

def check_scores() -> bool:
    global ai_score,player_score
    #Ball at left or beyond
    if ball.rect.right < 0:
        ai_score += 1
        return True
    #Ball at right or beyond
    elif ball.rect.left > screen.get_width():
        player_score += 1
        return True
    return False
#Pygame settings
pygame.init()
screen = pygame.display.set_mode((1000,600))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()
game_font = pygame.font.Font('font/pong-score.ttf',50)

#Scores 
player_score = 0
ai_score = 0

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
    
    #Display scores
    display_sore()
    
    #Check if scored
    scored = check_scores()
    
    if scored:
        reset_ball()
    
    pygame.display.update()
    clock.tick(60)