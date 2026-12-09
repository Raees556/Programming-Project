import pygame
import math
from body import *
pygame.init()

width = 1400
height = 800


screen = pygame.display.set_mode((width, height))
screen.fill((47,40,94))
clock = pygame.time.Clock()

# initialise pygame menus and buttons
#menu definition

menu_colour = (212, 210, 210)
menu_width = 0.35* width
menu_height = 0.95*height
menu_left = 0.625*width
menu_top = 0.025*height

menu = pygame.Surface((menu_width,menu_height))

menu_rectangle = pygame.Rect((0,0),(menu_width,menu_height))
#draw rectangle for menu
pygame.draw.rect(menu,menu_colour,menu_rectangle)

screen.blit(menu,(menu_left,menu_top))


#myrad,myxpos,myypos,mycol,mysurf,mymass
sun = body(6.96*10**8, width/2,height/2, [245, 142, 20],screen,5.97*10**24)

dt = 0.01 #the physics time step

clock = pygame.time.Clock()
running = True


pygame.display.flip()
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


    
    sun.draw()
    pygame.display.flip()

    clock.tick(30) # limits the FPS to 30
