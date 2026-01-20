import pygame
import random
pygame.init()
# COlor
white=(255,255,255)
red=(255,0,0)
black=(0,0,0)

# Creating Window
screen_width=900
apple_pos_x=screen_width/2
screen_height=600
apple_pos_y=screen_height/2
gamewindow=pygame.display.set_mode((screen_width,screen_height))
# Game Title
pygame.display.set_caption("Tanim's Snake Game")
pygame.display.update()

# Game Specific variables
exit_game=False
game_over=False
init_velocity=10
score=0
snake_x=45
snake_y=45
food_x=random.randint(20,int(apple_pos_x))
food_y=random.randint(20,int(apple_pos_y))
snake_velocity_x=0
snake_velocity_y=0
snake_size=30
fps=30
clock=pygame.time.Clock()

font= pygame.font.SysFont(None,55)
def text_screen(text,color,x,y):
    screen_text= font.render(text,True,color)
    gamewindow.blit(screen_text,[x,y])
def plot_snake(gamewindow,color,snk_list,snake_size):
    for x,y in snk_list:
        pygame.draw.rect(gamewindow,color,[ x,y,snake_size,snake_size])
snk_list=[]
snk_length=1    

# Game Loop
while not exit_game:
    for event in pygame.event.get():
        
        if event.type==pygame.QUIT:
            exit_game = True

        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_RIGHT:
                snake_velocity_x=init_velocity
                snake_velocity_y=0    
            
            if event.key==pygame.K_LEFT:
                snake_velocity_x= -init_velocity
                snake_velocity_y=0

            if event.key==pygame.K_UP:
                snake_velocity_y= -init_velocity
                snake_velocity_x=0

            if event.key==pygame.K_DOWN:
                snake_velocity_y= init_velocity
                snake_velocity_x=0 

    snake_x+=snake_velocity_x
    snake_y+=snake_velocity_y                   
    if abs(snake_x - food_x)<6 and abs(snake_y - food_y)<6:
        score+=1 
        food_x=random.randint(0,screen_width)
        food_y=random.randint(0,screen_height)
        snk_length+=5

    gamewindow.fill(white)
    text_screen("Score: " + str(score), red, 5, 5)
    pygame.draw.rect(gamewindow,red,[food_x,food_y,snake_size,snake_size])

    head=[]
    head.append(snake_x)
    head.append(snake_y)
    snk_list.append(head)
    
    if len(snk_list)>snk_length:
        del snk_list[0]

    #pygame.draw.rect(gamewindow,black,[snake_x,snake_y,snake_size,snake_size])
    plot_snake(gamewindow,black,snk_list,snake_size)
    pygame.display.update()
    clock.tick(fps)


pygame.quit()
quit()    



