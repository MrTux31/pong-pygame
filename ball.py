import pygame

class Ball(pygame.sprite.Sprite):
    MAX_X_SPEED = 20
    def __init__(self, x, y, screen_rect : pygame.Rect ,*groups):
        super().__init__(*groups)
        self.image = pygame.surface.Surface((10,10))
        self.image.fill('white')
        self.rect = self.image.get_rect(center=(x,y))
        self.screen_rect = screen_rect
        self.x_speed = -5
        self.y_speed = 0
    
    def send_back(self, 
                  paddle : pygame.sprite.Sprite):
            self.x_speed *= 1.05* -1 
            difference = self.rect.centery - paddle.rect.centery #Computing where the ball touched
            self.y_speed = (difference * 0.25)
            
            if self.x_speed > 0: #Going right
                self.rect.left = paddle.rect.right
            else: #Going left
                self.rect.right = paddle.rect.left            
            print(f"Y speed = {self.y_speed}")
            print(f"Difference : {difference}")
            print(f"Center y raquette : {paddle.rect.centery}")
            print(f"Center y ball : {self.rect.centery}")

            
   
                        
    def bounce(self,paddle_group : pygame.sprite.Group):
        
        if abs(self.x_speed) >= self.MAX_X_SPEED:
            if self.x_speed > 0: self.x_speed = self.MAX_X_SPEED
            else: self.x_speed = - self.MAX_X_SPEED

        #Using a substep system to avoid pixel tunneling during paddle collision (if ball moves too fast)
        #The substep moves from 2px max each times
        step_size = 2
        #number of substeps
        steps = int(max(abs(self.x_speed),abs(self.y_speed))/step_size)
        if not steps : steps = 1 #Division by 0
        
        shifting_x_per_steps = self.x_speed/steps
        shifting_y_per_steps = self.y_speed/steps
        
        # print(f"x speed : {self.x_speed}")
        # print(f"y speed : {self.y_speed}")
        
        for steps in range(steps):
            #Adding the speed
            self.rect.x += shifting_x_per_steps
            self.rect.y += shifting_y_per_steps
        
            #Checking if the ball collided with one of the paddle in the group
            ball_collide = pygame.sprite.spritecollide(self,paddle_group, False)
            if ball_collide:
                paddle = ball_collide[0]
                
                #Ball comming from left
                if self.x_speed < 0:
                    self.send_back(paddle)
                    
                #Ball comming from left
                elif self.x_speed > 0:
                    self.send_back(paddle) 

                #Collision found, can end substep
                break
            
        #Ball touches TOP or BOTTOM of screen
        if self.rect.top <= self.screen_rect.top or self.rect.bottom >= self.screen_rect.bottom:
            self.y_speed *= -1
            
            #Safety measure to prevent passing through walls
            if self.y_speed < 0: #Going up
                self.rect.bottom = self.screen_rect.bottom
            else: #Going down
                self.rect.top = self.screen_rect.top

                
    
        
        
    def update(self,paddle_group : pygame.sprite.Group, *args, **kwargs):
        self.bounce(paddle_group)
        
        
       