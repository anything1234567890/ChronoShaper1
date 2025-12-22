import pygame
pygame.init()
clock=pygame.time.Clock()

#display setup
screen_width=1000
screen_height=777
#game window
screen=pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Chrono-Shaper(Level 2)")
#objects in the game
wedge1=pygame.Rect(0,330,190,20)#player initial position
wedge2=pygame.Rect(460,330,190,20)
top_floor=pygame.Rect(485,130,140,20)
making_junction=pygame.Rect(355,700,400,20)
wedge5=pygame.Rect(840,600,160,20)
player=pygame.Rect(20,280,50,50)
reverse_fragmen1=pygame.Rect(120,290,20,10)
reverse_fragmen2=pygame.Rect(125,293,10,4)
big_box=pygame.Rect(505,465,100,100)
key=pygame.Rect(480,300,30,30)
swap_fragment1=pygame.Rect(570,280,20,10)
swap_fragment2=pygame.Rect(575,283,10,4)
mold=pygame.Rect(900,180,40,40)
prop=pygame.Rect(950,560,40,40)
kinetic_fragment1=(880,550,20,10)
kinetic_fragment2=(885,553,10,4)
#small wedges
s_wedge1=pygame.Rect(195,500,80,20)
s_wedge2=pygame.Rect(280,450,90,20)
s_wedge3=pygame.Rect(375,400,80,20)
#small wedge after fragment
s_wedge11=pygame.Rect(195,330,80,20)
s_wedge22=pygame.Rect(280,330,90,20)
s_wedge33=pygame.Rect(375,330,80,20)
#small wedge again after fragment
s_wedge111=pygame.Rect(655,330,75,20)
s_wedge222=pygame.Rect(732,280,90,20)
s_wedge333=pygame.Rect(824,230,75,20)


#color of objects
WEDGE_COLOR=(128,128,128)
PLAYER_COLOR=(255,0,0)
REVERSE_FRAGMENT_COLOR1=(50,255,50)
REVERSE_FRAGMENT_COLOR2=(200,255,200)
BIG_BOX_COLOR=(152,118,84)
KEY_COLOR=(255,215,0)
SWAP_FRAGMENT_COLOR1=(255,0,255)
SWAP_FRAGMENT_COLOR2=(255,209,255)
MOLD_COLOR=(135,206,235)
PROP_COLOR=(160,82,45)
KINETIC_FRAGMENT_COLOR1=(255,233,0)
KINETIC_FRAGMENT_COLOR2=(255,255,224)
WEDGE_COLOR_SMALL=(60,60,60)
#physics variables
gravity=0.8
player_y_velocity=0
key_y_velocity=0

#variables
player_speed=3
game_won=False
has_fragment1=False
timer_start=0
key_pressed=False
reversible_duration=3000
is_on_ground=True
is_on_top=False
has_fragment2=False
key_target=False
prop_target=False
has_fragment3=False

def reset_game():
    print("I will do it later")  #-----------do it here

running=True
while running:
    #swap
    switch_key=pygame.Rect(key.x,(key.y-10),40,40)
    switch_prop=pygame.Rect(prop.x,(prop.y+10),30,30)

    key_interaction2=key.inflate(10,10)
    prop_interaction=prop.inflate(2,2)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if not game_won:
                if event.key==pygame.K_SPACE and is_on_ground:
                    player_y_velocity=-15
                    is_on_ground=False
                if event.key==pygame.K_e and has_fragment1:
                    key_pressed=True
                    timer_start=pygame.time.get_ticks()
                if event.key==pygame.K_r and has_fragment2:
                    if player.colliderect(key_interaction2):
                        key_target=True
                    elif player.colliderect(prop_interaction):
                        prop_target=True

                    



    # player right left movement
    if not game_won:
        keys=pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x-=player_speed
        if keys[pygame.K_RIGHT]:
            player.x+=player_speed
        #gravity action
        key_interaction=key.inflate(2,2)


    #player collison with time reversing fragment
        if player.colliderect(reverse_fragmen1):
            has_fragment1=True
    #player collison with swapping fragment
        if player.colliderect(swap_fragment2):
            has_fragment2=True
    #player collision with kinetic fragment
        if player.colliderect(kinetic_fragment2):
            has_fragment3=True
           

    #player  with prop
        #horizontal
        if player.colliderect(prop):
            if keys[pygame.K_RIGHT]:
                player.right=prop.left
            elif keys[pygame.K_LEFT]:
                player.left=prop.right
                  #player horizontal collision with key

        if player.colliderect(key):
            if keys[pygame.K_RIGHT]:
                key.x+=player_speed
            elif keys[pygame.K_LEFT]:
                key.x-=player_speed
                #i still don't know why it worked in the first one but one
            

        #gravity action here to seperate the horizontal and verticle collison

        player_y_velocity+=gravity
        player.y+=player_y_velocity
        key_y_velocity+=gravity
        key.y+=key_y_velocity
      
   
    #verticle collison
        if player.colliderect(wedge1):
            if player_y_velocity>0:
               player.bottom=wedge1.top
               player_y_velocity=0
               is_on_ground=True
        if player.colliderect(wedge2):
            if player_y_velocity>0:
               player.bottom=wedge2.top
               player_y_velocity=0
               is_on_ground=True
        if player.colliderect(making_junction):
            if player_y_velocity>0:
                player.bottom=making_junction.top
                player_y_velocity=0
                is_on_ground=True
            elif player_y_velocity<0:
                player.top=making_junction.bottom
                player_y_velocity=0
        if player.colliderect(wedge5):
            if player_y_velocity>0:
                player.bottom=wedge5.top
                player_y_velocity=0
                is_on_ground=True
            if player_y_velocity<0:
                player.top=wedge5.bottom
                player_y_velocity=0
        if key_pressed:
            if player.colliderect(s_wedge11):
               player.bottom=s_wedge11.top
               is_on_ground=True
               player_y_velocity=0
            if player.colliderect(s_wedge22):
               player.bottom=s_wedge22.top
               is_on_ground=True
               player_y_velocity=0
            if player.colliderect(s_wedge33):
               player.bottom=s_wedge33.top
               player_y_velocity=0
               is_on_ground=True

        #vwrticle collision of player with prop
        if player.colliderect(prop):
            if player_y_velocity>0:
                player.bottom=prop.top
                player_y_velocity=0
                is_on_ground=True
            if player_y_velocity<0:
                player.top=prop.bottom
                player_y_velocity=0
        

        # key with player
        # I tyried it by inflate logic but it did not work
        if player.colliderect(key_interaction):
            if player_y_velocity>0:
               player.bottom=key_interaction.top
               is_on_ground=True
               player_y_velocity=0


        #verticle collision of key 
        if key.colliderect(making_junction):
            if key_y_velocity>0:
               key.bottom=making_junction.top
               key_y_velocity=0
        if key.colliderect(wedge2):
            if key_y_velocity>0:
               key.bottom=wedge2.top
               key_y_velocity=0
        

        
            
        
          
    #setting boundaries
        if player.left<0:
            player.left=0
        if player.right>screen_width:
            player.right=screen_width
           #floor collision 
        if player.bottom>screen_height:
            player.bottom=screen_height
            is_on_ground=True
            player_y_velocity=0

    #drawing
    screen.fill((0,0,0))
    pygame.draw.rect(screen,WEDGE_COLOR,wedge1)
    pygame.draw.rect(screen,WEDGE_COLOR,wedge2)
    pygame.draw.rect(screen,WEDGE_COLOR,top_floor)
    pygame.draw.rect(screen,WEDGE_COLOR,making_junction)
    pygame.draw.rect(screen,WEDGE_COLOR,wedge5)
    pygame.draw.rect(screen,PLAYER_COLOR,player)
    if not has_fragment1:
      pygame.draw.rect(screen,REVERSE_FRAGMENT_COLOR1,reverse_fragmen1)
      pygame.draw.rect(screen,REVERSE_FRAGMENT_COLOR2,reverse_fragmen2)
    pygame.draw.rect(screen,BIG_BOX_COLOR,big_box)
    if not key_target or not prop_target:
      pygame.draw.rect(screen,KEY_COLOR,key)
    if key_target:
      pygame.draw.circle(screen,PLAYER_COLOR,key.center,10,3)
    if not has_fragment2:
      pygame.draw.rect(screen,SWAP_FRAGMENT_COLOR1,swap_fragment1)
      pygame.draw.rect(screen,SWAP_FRAGMENT_COLOR2,swap_fragment2)
    pygame.draw.rect(screen,MOLD_COLOR,mold)
    if not key_target or not prop_target:
        pygame.draw.rect(screen,PROP_COLOR,prop)
    if prop_target:
        pygame.draw.circle(screen,PLAYER_COLOR,prop.center,10,3)
    if key_target and prop_target:
        pygame.draw.rect(screen,PROP_COLOR,switch_key)
        pygame.draw.rect(screen,KEY_COLOR,switch_prop)
    if not has_fragment3:
        pygame.draw.rect(screen,KINETIC_FRAGMENT_COLOR1,kinetic_fragment1)
        pygame.draw.rect(screen,KINETIC_FRAGMENT_COLOR2,kinetic_fragment2)
    if key_pressed:
        current_time=pygame.time.get_ticks()
        if current_time-timer_start<reversible_duration and abs(player.right-wedge2.right)>30:
           pygame.draw.rect(screen,WEDGE_COLOR,s_wedge11)
           pygame.draw.rect(screen,WEDGE_COLOR,s_wedge22)
           pygame.draw.rect(screen,WEDGE_COLOR,s_wedge33)
        elif current_time-timer_start<reversible_duration and abs(player.right-wedge2.right)<=30:
           pygame.draw.rect(screen,WEDGE_COLOR,s_wedge111)
           pygame.draw.rect(screen,WEDGE_COLOR,s_wedge222)
           pygame.draw.rect(screen,WEDGE_COLOR,s_wedge333)
        else:
            key_pressed=False
    else:
        pygame.draw.rect(screen,WEDGE_COLOR_SMALL,s_wedge1)
        pygame.draw.rect(screen,WEDGE_COLOR_SMALL,s_wedge2)
        pygame.draw.rect(screen,WEDGE_COLOR_SMALL,s_wedge3)
    pygame.display.flip()
    clock.tick(60)
   
    

#quitting the game
pygame.quit()
#for the wedges , rather than making the wedges you can an an if condition to them in between your logic
#and if you know the player cross that if condition , then the same wedges is berging drawn , it just their x and y position is being chnaged
#but do ask that why when you created the new object for the swap , why we still can feel box at key and key at box
#though new wedges are perfectly behaving as ghost
#and if it has something to do with infate , then key does has inflate but prop does not 
# and if itr has something to do with that all of them are not inside while loop
#then how when the player positiomn chganges , entire thing of player changes
#the player Rect is also outside the while loop