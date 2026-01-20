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


clock=pygame.time.Clock()
font= pygame.font.SysFont(None,55)

def text_screen(text,color,x,y):
    screen_text= font.render(text,True,color)
    gamewindow.blit(screen_text,[x,y])
def plot_snake(gamewindow,color,snk_list,snake_size):
    for x,y in snk_list:
        pygame.draw.rect(gamewindow,color,[ x,y,snake_size,snake_size])
    

# Game Loop
def gameloop():
        # Game Specific variables
    exit_game=False
    game_over=False
    init_velocity=5
    score=0
    snake_x=45
    snake_y=45
    with open("C:\\Users\\Administrator\\Desktop\\Tanim for python\\Gameproject\\hiscore.txt", "r") as f:

        hiscore=f.read()



    food_x=random.randint(20,int(apple_pos_x))
    food_y=random.randint(20,int(apple_pos_y))
    snake_velocity_x=0
    snake_velocity_y=0
    snake_size=30
    fps=60 
    snk_list=[]
    snk_length=1
    while not exit_game:
        if game_over:
            with open("C:\\Users\\Administrator\\Desktop\\Tanim for python\\Gameproject\\hiscore.txt", "w") as f:
                f.write(str(hiscore))
            gamewindow.fill(white)
            text_screen("Game Over! Press Enter to Continue",red, 100,250)
            for event in pygame.event.get():
                
                if event.type==pygame.QUIT:
                    exit_game = True

                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_RETURN:
                        gameloop()    

        else:  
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
                score+=10 
                food_x=random.randint(0,screen_width)
                food_y=random.randint(0,screen_height)
                snk_length+=5
                if score>int(hiscore):
                    hiscore=score

            gamewindow.fill(white)
            text_screen("Score: " + str(score) + " Hiscore: "+ str(hiscore), red, 5, 5)
            pygame.draw.rect(gamewindow,red,[food_x,food_y,snake_size,snake_size])

            head=[]
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)
            
            if len(snk_list)>snk_length:
                del snk_list[0]

            if head in snk_list[:-1]:
                game_over=True

            if snake_x<0 or snake_x>screen_width or snake_y<0 or snake_y>screen_height:
                game_over=True
                print("Game Over-->Tanim")

            #pygame.draw.rect(gamewindow,black,[snake_x,snake_y,snake_size,snake_size])
            plot_snake(gamewindow,black,snk_list,snake_size)
        pygame.display.update()
        clock.tick(fps)


    pygame.quit()
    quit()  


gameloop()    