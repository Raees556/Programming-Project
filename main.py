import pygame
import math
from classes import *
pygame.init()



surfaces = []
width = 1400
height = 800

running = True

screen = pygame.display.set_mode((width, height))
#screen.fill((47,40,94))
surfaces.append(screen)

clock = pygame.time.Clock()

# initialise pygame menus and buttons
#menu definition
menu_colour = (212, 210, 210)
menu_width = 0.35* width
menu_height = 0.95*height
menu_left = 0.625*width
menu_top = 0.025*height

menu = pygame.Surface((menu_width,menu_height))
surfaces.append(menu)

menu_rectangle = pygame.Rect((0,0),(menu_width,menu_height))
#draw rectangle for menu
pygame.draw.rect(menu,menu_colour,menu_rectangle)
#blit menu onto screen
screen.blit(menu,(menu_left,menu_top))


#animation window definition
animation_window_colour = (47,40,94)
animation_window_width = 0.6*width
animation_window_height  = height
animation_window_left = 0
animation_window_top =0

animation_window = pygame.Surface((animation_window_width, animation_window_height))
surfaces.append(animation_window)
animation_rectangle = pygame.Rect((animation_window_left,animation_window_top),(animation_window_width,animation_window_height))
pygame.draw.rect(animation_window,animation_window_colour,animation_rectangle)
screen.blit(animation_window,(animation_window_left,animation_window_top))


#myrad,myxpos,myypos,mycol,mysurf,mymass
#sun = body(6.96*10**8, animation_window_width/2,animation_window_height/2, [245, 142, 20],animation_window,1.99*10**30)

#test sun object
testsun = body("a","b","c","d","e","f")
print("x: ", testsun.getx())
print("y: ", testsun.gety())
print("mass: ", testsun.getmass())
print("colour: ", testsun.colour)
print("surface: ", testsun.surface)
print("radius: ", testsun.radius)
testsun.changecolour([1,2,3])
print("colour: ", testsun.colour)
testsun.setmass(8)
print("mass: ", testsun.getmass())
testsun.updatepos(5,6)
print("new x: ", testsun.getx())
print("new y: ", testsun.gety())


#earth = satellite(6.37*10**6, animation_window_width/2 + 50,animation_window_height/2+ 50, [58, 179, 242],animation_window,5.97*10**24,animation_window_width/2,animation_window_height/2,1.99*10**30,0,0)
#earth.draw()

dt = 0.01 #the physics time step

clock = pygame.time.Clock()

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
    
    screen.blit(animation_window,(animation_window_left,animation_window_top))
    pygame.display.flip()

    clock.tick(30) # limits the FPS to 30
