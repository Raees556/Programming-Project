import pygame
from classes import *
from surfaces import *

# myrad,myxpos,myypos,mycol,mysurf,mymass
# mysunxpos,mysunypos,my_sun_mass,myv0,mytheta

def test():
    testsatellite = satellite(6.37*10**6, animation_window_width/2 + 50,animation_window_height/2+ 50, [58, 179, 242],animation_window,5.97*10**24,animation_window_width/2,animation_window_height/2,1.99*10**30,0,0)
    print("x: ", testsatellite.getx())
    print("y: ", testsatellite.gety())
    print("mass: ", testsatellite.getmass())
    print("colour: ", testsatellite.colour)
    print("surface: ", testsatellite.surface)
    print("radius: ", testsatellite.radius)
    print("draw radius: ", testsatellite.draw_radius)
    print("sun x position: ", testsatellite.sunxpos)
    print("sun y position: ", testsatellite.sunypos)
    print("sun mass: ", testsatellite.mb)
    print("initial velocity: ", testsatellite.v)
    print("initial angle: ", testsatellite.theta)
    print("distance from sun: ", testsatellite.distance)
    
    testsatellite.changecolour([1,2,3])
    print("colour: ", testsatellite.colour)
    testsatellite.setmass(8)
    print("mass: ", testsatellite.getmass())
    testsatellite.updatepos(5,6)
    print("new x: ", testsatellite.getx())
    print("new y: ", testsatellite.gety())
    print("new distance from sun: ", testsatellite.distance)