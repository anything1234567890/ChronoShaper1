import pygame

#intializing it
pygame.init()

#clock to control FPS
clock=pygame.time.Clock()

#display setup
screen_width=800
screen_height=600
#message font
font=pygame.font.SysFont('arial',38)#(font,size)
win_font=pygame.font.SysFont('arial',60)
message_surface=None
message_timer_start=0
message_duration=1000 #1000 milliseconds

#physics variable
gravity=0.8
player_y_velocity=0
prop_y_velocity=0
jump_height = -18
is_on_ground=True

# Color of objects
PLAYER_COLOR=(200,50,50)
DOOR_COLOR_LOCKED=(150,20,20)
DOOR_COLOR_OPEN=(20,150,20)
COLOR_CONSOLE=(200,200,255)
COLOR_BUTTON=(200,200,0)
COLOR_BUTTON_PRESSED=(150,150,0)
COLOR_PROP=(160,82,45)
COLOR_FRAGMENT=(0,255,255)

#defining player's dimension
console=pygame.Rect(340,560,120,40)
player=pygame.Rect(190,550,50,50)
prop=pygame.Rect(260,540,60,60)
door=pygame.Rect(770,500,30,100)
button=pygame.Rect(385,0,30,30)
fragment=pygame.Rect(750,350,20,10)
interaction_zone=console.inflate(20,20)#(total amount you cahnge the width by, total amount you change the height by)
#variable
player_speed=3
has_fragment=False
pressed_e=False
is_button_pressed=False
game_won=False

#creating the game window
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Chrono-Shaper")

def reset_game():
    global player_y_velocity,prop_y_velocity,has_fragment,pressed_e, is_button_pressed,is_on_ground,game_won,message_surface
    player.topleft=(190,550)
    prop.topleft=(260,540)
    player_y_velocity=0
    prop_y_velocity=0
    is_on_ground=True
    has_fragment=False
    pressed_e=False
    is_button_pressed=False
    game_won=False
    message_surface=None

running=True
while running:
    #check for every event
    for event in pygame.event.get():
        #1st defined even is clicking on the x button
        if event.type==pygame.QUIT:
            running=False

        #jump event
        if event.type==pygame.KEYDOWN:#KEYDOWN checks if key is pressed or nto
            if event.key==pygame.K_r:
                reset_game()
            if not game_won:
                if event.key==pygame.K_SPACE and is_on_ground:
                    player_y_velocity=jump_height
                    is_on_ground=False
            #console player interaction
                if event.key==pygame.K_e and has_fragment and player.colliderect(interaction_zone):
                    if not pressed_e:
                        print("player interaction successful!")
                        pressed_e=True


    if not game_won:               
    #for movement of player
        keys=pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -=player_speed
        if keys[pygame.K_RIGHT]:
            player.x +=player_speed
     
   

       # for horizontal collison
       #player with door
        if not is_button_pressed and player.colliderect(door):
            if keys[pygame.K_RIGHT]:
                player.right=door.left
        #player with console
        if player.colliderect(console):
            if keys[pygame.K_RIGHT]:
                player.right=console.left
            elif keys[pygame.K_LEFT]:
                player.left=console.right
        
        #player with prop
        if player.colliderect(prop):
            if keys[pygame.K_RIGHT]:
                prop.x+=player_speed
                #prop with console
                if prop.colliderect(console):
                   prop.right=console.left
                   player.right=prop.left

            elif keys[pygame.K_LEFT]:
                prop.x-=player_speed
                if prop.left<0:
                    prop.left=0
                    player.left=prop.right
        #player with fragment
        if not has_fragment and player.colliderect(fragment):
            has_fragment=True
            message_surface=font.render("Antigravity Fragment Acquired!",True,(255,255,255))
            message_timer_start=pygame.time.get_ticks()#get the time since the game has started 
    
    
      
    

    
        #setting boundaries
        #variable_name.left is an attribute given by pygame that tells the left hand xcoordiinate 
        #of the variable
        #for player
        if player.left<0:
            player.left=0
        if player.right>screen_width:
            player.right=screen_width
    
      #for prop
        if prop.right>screen_width:
           prop.right=screen_width
    
    
    
        #floor collision and verticle collison
        if not pressed_e:
           player_y_velocity+=gravity
           player.y+=player_y_velocity

        else:
            antigravity=-0.2
            player_y_velocity+=antigravity
            prop_y_velocity+=antigravity
            if keys[pygame.K_UP]:
                player_y_velocity-=0.4
            if keys[pygame.K_DOWN]:
                player_y_velocity+=0.4
        
            player.y+=player_y_velocity
            prop.y+=prop_y_velocity

        is_on_ground=False
        #player with door
        if player.colliderect(door):
            if player_y_velocity>0:
                player.bottom=door.top

                is_on_ground=True
                player_y_velocity=0
                #a useless statement for my case
            elif player_y_velocity<0:
                player.top=door.bottom
                player_y_velocity=0
    
        #playere with console
        if player.colliderect(console):
            if player_y_velocity>0:
                player.bottom=console.top

                is_on_ground=True
                player_y_velocity=0
         #playere with prop
        if not pressed_e:
            if player.colliderect(prop):
                if player_y_velocity>0:
                    player.bottom=prop.top
                    is_on_ground=True
                    player_y_velocity=0
        else:
            if player.colliderect(prop):
                if player_y_velocity<0:
                    prop.y-=0.4
                    if prop.top==0:
                        player.top=prop.bottom
                        player_y_velocity=0
                elif player_y_velocity>0:
                    prop.y+=0.4
                 
        
        
    
        #collison of player with bottom
        if player.bottom>screen_height:
            player.bottom=screen_height
            player_y_velocity=0
            is_on_ground=True
        #collison of player with top
        if player.top<0:
            player.top=0
            player_y_velocity=0
        #collison of prop with top
        if prop.top<0:
            prop.top=0
            prop_y_velocity=0
        #--------------------------------------------------------
        #button and prop logic to push the button
        if prop.colliderect(button):
            is_button_pressed=True
            prop.top=button.bottom-20
            prop_y_velocity=0
        else:
            is_button_pressed=False

        if is_button_pressed and player.colliderect(door):
            if player.right > door.left:
                game_won=True
        

    #drawing
    screen.fill((0,0,0))
    if game_won:
        win_message_surface=win_font.render("You Win!",True,(255,255,255))
        win_message_rect=win_message_surface.get_rect(center=(screen_width//2,screen_height//2))
        screen.blit(win_message_surface,win_message_rect)
    else:
        pygame.draw.rect(screen,COLOR_CONSOLE,console)
        pygame.draw.rect(screen,PLAYER_COLOR,player)
        pygame.draw.rect(screen,COLOR_PROP,prop)
        door_color=DOOR_COLOR_OPEN if is_button_pressed else DOOR_COLOR_LOCKED
        pygame.draw.rect(screen,door_color,door)
        if is_button_pressed:
            pressed_button=pygame.Rect(button.x,button.y,button.width,button.height-20)
            pygame.draw.rect(screen,COLOR_BUTTON_PRESSED,pressed_button)
        else:
            pygame.draw.rect(screen,COLOR_BUTTON,button)

        if has_fragment==False:
            pygame.draw.rect(screen,COLOR_FRAGMENT,fragment)
        if message_surface:
            current_time=pygame.time.get_ticks()
            if current_time-message_timer_start < message_duration:
                message_rect=message_surface.get_rect(center=(screen_width//2,30))
                screen.blit(message_surface,message_rect)
            else:
                message_surface=None
    pygame.display.flip()  

    clock.tick(60)


#quit the game 
pygame.quit()
