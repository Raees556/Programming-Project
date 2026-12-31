import pygame
import math
from classes import *

surfaces_list = [] # empty list for validation


width = 1400 # width and height of whole screen, changeable
height = 800


screen = pygame.display.set_mode((width, height))
#screen.fill((47,40,94))
surfaces_list.append(screen)

#menu definition
menu_colour = (212, 210, 210)
menu_width = 0.35* width
menu_height = 0.95*height
menu_left = 0.625*width
menu_top = 0.025*height

menu = pygame.Surface((menu_width,menu_height)) # this is the actual surface which I can draw to
surfaces_list.append(menu) # I need to append every new surface to this list, for input validation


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

centre_x = animation_window_width/2
centre_y = animation_window_height/2

animation_window = pygame.Surface((animation_window_width, animation_window_height)) # animation window surface
surfaces_list.append(animation_window) #adding to surfaces list for validation

animation_rectangle = pygame.Rect((animation_window_left,animation_window_top),(animation_window_width,animation_window_height)) # making the grey rectangle on the surface

pygame.draw.rect(animation_window,animation_window_colour,animation_rectangle) # drawing the rectangle

screen.blit(animation_window,(animation_window_left,animation_window_top))

