import pygame
import math
from classes import *
from surfaces import *
from test_body import *
import time
pygame.init()

set_zoom(1) #initial zoom level, 1 pixel = 10^9 metres

#myrad,myxpos,myypos,mycol,mysurf,mymass
# second and third arguments are the x and y coordinates of the sun in meters
sun = body(6.96*10**8, 0,0, [245, 142, 20],animation_window,1.99*10**30) 
sun.draw()

# second and third arguments are the x and y coordinates of the earth in metres, at the orbit radius away from the sun's coordinates
#myrad,myxpos,myypos,mycol,mysurf,mymass,my_sun,myv0,mytheta
earth = satellite(6.37*10**6, sun.getx() + 149.6*10**9, sun.gety(), [58, 179, 242],animation_window,5.97*10**24,sun,0,0)
earth.draw()



def test_coords():
    print(earth.distance)
    print(earth.draw_radius)
    print(sun.draw_radius)
    print(earth.draw_x)
    print(earth.draw_y)
    print(sun.draw_x)
    print(sun.draw_y)
    print(earth.getx())
    print(earth.gety())
    print(sun.getx())
    print(sun.gety())
    print("")
    print("")

#test()

def update_display():
    sun.update_drawing()
    earth.update_drawing()
    sun.draw()
    earth.draw()
    screen.blit(animation_window,(animation_window_left,animation_window_top))
    pygame.display.flip()


def euler_animate(dt):
    earth.euler(dt)
    update_display()

earth.set_velocity(29780) # setting the initial velocity of the earth to 29,780 m/s, which is the average orbital speed of the earth


dt = 0 #the physics time step
running = True
clock = pygame.time.Clock()
prev_time = time.time()



pygame.display.flip()
while running:

    clock.tick(30) # limits the FPS to 30
    now = time.time()
    dt = now - prev_time # now-prev_tiem is the time taken for the last frame in seconds
    prev_time = now

    euler_animate(dt)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


        if event.type == pygame.KEYDOWN:
            #print("key event: ", event)
            if event.key == pygame.K_UP:
                newzoom = get_zoom() * 1.1
                set_zoom(newzoom)
                print("Zoom: ", get_zoom())

            elif event.key == pygame.K_DOWN:
                newzoom = get_zoom() / 1.1
                set_zoom(newzoom)
                print("Zoom: ", get_zoom())


        if event.type == pygame.MOUSEWHEEL:
            #print("scroll event: ", event)
            if event.y>0:
                newzoom = get_zoom() * 1.1
                set_zoom(newzoom)
                print("Zoom: ", get_zoom())

            elif event.y<0:
                newzoom = get_zoom() / 1.1
                set_zoom(newzoom)
                print("Zoom: ", get_zoom())
            
            #update_display()

        
        #while clock.tick(30) !=0: #clock.tick(n) returns the milliseconds since the last frame was updated
            #check for input and validate following flowchart steps
            #process inputs
            #calculate a, v, x, y using integration
            #check if graphing method has been selected
            #if so, record values
            #update pygame graphics
            #check for collisions
            #draw satellites



            
    animation_window.fill((47,40,94))
    update_display()
    #screen.blit(animation_window,(animation_window_left,animation_window_top))
    #pygame.display.flip()
