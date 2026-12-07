import pygame
import math
from body import *

width = 1000
height = 600

pygame.init()
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()

# initialise pygame menus and buttons
menu_colour = (212, 210, 210)
menu_width = 0.4*width - width*0.2
menu_height = 0.4*height - height*0.2
menu_left = 0.6*width
menu_top = height - 0.2*height
menu_rectangle = (menu_left,menu_top),(menu_width,menu_height)




#myrad,myxpos,myypos,mycol,mysurf,mymass
sun = body(6.96*10**8, width/2,height/2, [245, 142, 20],screen,5.97*10**24)

dt = 0.01 #the physics time step

clock = pygame.time.Clock()
running = True

while running:

    

    event = pygame.event.poll()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #while clock.tick(30) !=0: #clock.tick(n) returns the milliseconds since the last frame was updated
            #check for input and validate following flowchart steps
            #process inputs
            #calculate a, v, x, y using integration
            #check if graphing method has been selected
            #if so, record values
            #update pygame graphics
            #check for collisions
            #draw satellites


    screen.fill((47,40,94))
    sun.draw()
    pygame.draw.rect(screen,menu_colour,(menu_left,menu_top,menu_width,menu_height))
    pygame.display.flip()

    clock.tick(30) # limits the FPS to 30
