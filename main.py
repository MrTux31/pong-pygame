import pygame

from paddle.ai_paddle import AIPaddle
from paddle.player_paddle import PlayerPaddle

def update_ball_position():
    global ball_rect, x_speed, y_speed
    
    if abs(x_speed) >= 17:
        if x_speed > 0: x_speed = 17
        else: x_speed = -17
    
    ball_rect.x += x_speed
    ball_rect.y += y_speed
    print(f"x speed : {x_speed}")
    print(f"y speed : {y_speed}")
    
    #Ball touches player paddle
    if player_group.sprite.rect.colliderect(ball_rect):
        #Increasing speed by 3%
        x_speed *= 1.03 * -1  #Going to the other side
        
        #Top paddle sends ball to top
        #Center sends ball to center
        #Bottom sends ball to bottom
        difference = ball_rect.centery - player_group.sprite.rect.centery
        y_speed = difference * 0.3
        
    if ai_player_group.sprite.rect.colliderect(ball_rect):
        x_speed *= 1.03 * -1 #Going to the other side
        difference = ball_rect.centery - ai_player_group.sprite.rect.centery
        y_speed = difference * 0.2
    
    #Ball touches TOP or BOTTOM of screen
    if ball_rect.top <= screen.get_rect().top or ball_rect.bottom >= screen.get_rect().bottom:
        y_speed *= -1 
        

#Pygame settings
pygame.init()
screen = pygame.display.set_mode((1000,600))
pygame.display.set_caption('Pong')
clock = pygame.time.Clock()

#Player group
player_group = pygame.sprite.GroupSingle(PlayerPaddle(50,screen.get_height()/2))
ai_player_group = pygame.sprite.GroupSingle(AIPaddle(screen.get_width() - 50,screen.get_height()/2))

#Ball
ball_surface = pygame.surface.Surface((10,10))
ball_surface.fill('white')
ball_rect = ball_surface.get_rect(center=screen.get_rect().center)
x_speed = -5
y_speed = 0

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
    screen.blit(ball_surface,ball_rect)
    update_ball_position()
    
    #Draw player
    player_group.draw(screen)
    player_group.update(screen.get_rect())
    
    #Draw AI player
    ai_player_group.draw(screen)
    ai_player_group.update(screen.get_rect(),ball_rect)
    pygame.display.update()
    clock.tick(60)