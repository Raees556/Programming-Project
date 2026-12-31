import math
import pygame
from surfaces import *

#initialising constants
sqrt2 = 1.4142135623730950488016887242096980785696718753769
#math.sqrt function is inefficient, so I have a variable to hold sqrt2 so that I do not have to run it each time
 
G = 6.67 * 10 ** (-11) # gravitational constant
dt =0.01 # maths timestep




zoom = 1 # zoom factor for drawing, 1 pixel = 10^9 metres


def set_zoom(new_zoom):
    global zoom
    try:
        zoom = float(new_zoom)
    except ValueError:
        print("Error: zoom must be a number")

def get_zoom():
    return zoom

metres_per_pixel = 1*10**9 #scaling factor for drawing, 1 pixel = 10^9 metres




























class body: #this is the parent class for any object in the simulation. This can either be a "sun" or satellite
    global surfaces_list
    global zoom
    def __init__(self,myrad,myxpos,myypos,mycol,mysurf,mymass): #__init__ function is the constructor for the class which includes input validation

        try :
            self.radius = float(myrad)
            self.draw_radius = self.radius * zoom /metres_per_pixel #draw_radius is the radius in pixels, so that it can be drawn on the surface
            if self.draw_radius < 20: #if the draw radius is less than 20 pixels, it will not be visible, so I will set it to 20 pixels
                self.draw_radius = 20
        except ValueError:
            print("Error: radius must be a number")
            self.radius = 0
            self.draw_radius = 0

        
        try:
            self.x = float(myxpos) #xposition
            self.draw_x = centre_x + zoom * self.x/metres_per_pixel #draw_x is the x position in pixels, so that it can be drawn on the surface. Shifted to the centre of the screen
        except ValueError:
            print("Error: x position must be a number")
            self.x = 0
            self.draw_x = 0

        
        try:
            self.y = float(myypos) #yposition
            self.draw_y = centre_y + zoom * self.y/metres_per_pixel #draw_y is the y position in pixels, so that it can be drawn on the surface. Shfted to the centre of the screen
        except ValueError:
            print("Error: y position must be a number")
            self.y = 0
            self.draw_y = 0

        
        try:
            self.mass = float(mymass) #mass of body
        except ValueError:
            print("Error: mass must be a number")
            self.mass = 0


        if isinstance(mycol,list) and len(mycol) == 3: #checks if colour is a list of length 3
            flag = True
            for i in mycol:
                if not isinstance(i,int): #checks if each element of the list is an integer
                    flag = False
            if flag:
                self.colour = mycol #if all checks pass, colour is set to the input list
            else:
                print("Error: colour must be a list of 3 integers")
                self.colour = [0,0,0]
        else:
            print("Error: colour must be a list of 3 integers")
            self.colour = [0,0,0]


        if mysurf in surfaces_list: #all surfaces are stored in a list, so this checks if the input surface is in that list
            self.surface = mysurf #surface it will be drawn on
        else:
            print("Error: surface is not defined")
            self.surface = None
    


    def draw(self):
        pygame.draw.circle(self.surface,self.colour,[self.draw_x,self.draw_y],(self.draw_radius))
    #draws the body as a circle on the given surface with a specific colour.






#getter and setter functions, all setter functions have input validation
    def getx(self):
        return self.x
        
    def gety(self):
        return self.y


    def changecolour(self,newcol):
        if isinstance(newcol,list) and len(newcol) == 3: #checks if colour is a list of length 3
            flag = True
            for i in newcol:
                if not isinstance(i,int): #checks if each element of the list is an integer
                    flag = False
            if flag:
                self.colour = newcol #if all checks pass, colour is set to the input list
            else:
                print("Error: colour must be a list of 3 integers")
                self.colour = [0,0,0]
        else:
            print("Error: colour must be a list of 3 integers")
            self.colour = [0,0,0]
    # I will need to re-draw the object after this to update the colour


    def getmass(self):
        return self.mass
    
    def setmass(self,newmass):
        try:
            self.mass = float(newmass)
        except ValueError:
            print("Error: mass must be a number")


    def updatepos(self,newx,newy):
        try:
            self.x = float(newx) #xposition
        except ValueError:
            print("Error: x position must be a number")
            self.x = 0

        
        try:
            self.y = float(newy) #yposition
        except ValueError:
            print("Error: y position must be a number")
            self.y = 0
        
        self.draw_x = zoom * self.x/metres_per_pixel
        self.draw_y = zoom * self.y/metres_per_pixel
#I will have to run body.draw() after this each time when I want to animate it

    def update_drawing(self):  # updates the radius of the satellite based on the current zoom level and position
        self.draw_radius = self.radius * zoom /metres_per_pixel
        if self.draw_radius < 20: #fixing minimum radius after zooming
            self.draw_radius = 20
        print("poszoom ", zoom) #this is the zoom which is used in classes.py, named differently to check consistency
        print("sun draw radius: ", self.draw_radius)
        print("sun draw x: ", self.draw_x)
        print("sun draw y: ", self.draw_y)


























class satellite(body): # Class for satellites
    def __init__(self,myrad,myxpos,myypos,mycol,mysurf,mymass,mysunxpos,mysunypos,my_sun_mass,myv0,mytheta):
        super().__init__(myrad,myxpos,myypos,mycol,mysurf,mymass) # Constructor for parent class

        self.draw_radius = self.radius * zoom /metres_per_pixel #draw_radius is the radius in pixels, so that it can be drawn on the surface
        if self.draw_radius < 5: #if the draw radius is less than 5 pixels, it will not be visible, so I will set it to 5 pixels
            self.draw_radius = 5


        try :
            self.sunxpos = float(mysunxpos) #x position of sun that it orbits
        except ValueError:
            print("Error: sun x position must be a number")
            self.sunxpos = 0
        
        try:
            self.sunypos = float(mysunypos) #y position of sun that it orbits
        except ValueError:
            print("Error: sun y position must be a number")
            self.sunypos = 0

        try:
            self.mb = float(my_sun_mass) # mass of the sun that it orbits
        except ValueError:
            print("Error: sun mass must be a number")
            self.mb = 0
        
        try:
            self.dx = float(self.sunxpos) - float(self.x) # x distance between the sun and the satellite
        except ValueError:
            print("Error: sun x position must be a number")
            self.dx = 0

        try:
            self.dy = float(self.sunypos) - float(self.y)# y distance between the sun and the satellite
        except ValueError:
            print("Error: sun y position must be a number")
            self.dy = 0

        self.distance = math.sqrt((self.dx**2)+(self.dy**2) )# distance is the distance between the sun and the satellite

        try:
            self.v = float(myv0) # initial velocity
        except ValueError:
            print("Error: initial velocity must be a number")
            self.v = 0

        try:
            self.theta = float(mytheta) # angle of velocity - measured clockwise from the y axis of the satellite
        except ValueError:
            print("Error: angle must be a number")
            self.theta = 0

        self.vx = self.v*math.cos(self.theta)
        self.vy = self.v*math.sin(self.theta) #x and y componentsof initial velocity


#getter and setter methods with input validation

    def updatedistance(self):
        self.dx = self.sunxpos - self.x
        self.dy = self.sunypos - self.y
        self.distance = math.sqrt((self.dx**2)+(self.dy**2))
        #updating distance from the sun - as this will change as the satellite moves



    def getdistance(self):
        return self.distance


    def updatepos(self,newx,newy):
        try:
            self.x = float(newx) #xposition
        except ValueError:
            print("Error: x position must be a number")
            self.x = 0

        
        try:
            self.y = float(newy) #yposition
        except ValueError:
            print("Error: y position must be a number")
            self.y = 0

        self.updatedistance()

        self.draw_x = self.sunxpos + zoom * self.x/metres_per_pixel
        self.draw_y = self.sunypos + zoom * self.y/metres_per_pixel


    def update_drawing(self): # updates the drawing coordinates and radius of the satellite based on the current zoom level and position
        self.draw_radius = self.radius * zoom /metres_per_pixel
        if self.draw_radius < 5: #fixing minimum radius after zooming
            self.draw_radius = 5
        self.draw_x = self.sunxpos + zoom * self.x/metres_per_pixel
        self.draw_y = self.sunypos + zoom * self.y/metres_per_pixel
        print("satellite draw radius: ", self.draw_radius)
        print("satellite draw x: ", self.draw_x)
        print("satellite draw y: ", self.draw_y)




#integration and maths
    def calcf(self):
        f = (G* self.mb *self.mass) / self.distance*self.distance
        fx =  f * (self.dx/self.distance)
        fy = f * (self.dy/self.distance)
        return(fx,fy)
    # calculates the force on the satellite due to gravitational attraction to the sun




    def calcacc(self):
        fx,fy = self.calcf()
        ax = fx/self.mass
        ay = fy/self.mass
        return(ax,ay)
    #calculates acceleration of satellite using Newton's Second Law



    def euler(self):
        ax,ay = self.calcacc()
        vx = vx + ax * dt
        vy = vy + ay * dt
        x = x + vx * dt
        y = y +vy * dt
        satellite.updatepos(x,y)
        satellite.updatedistance()
        #calculates the new x and y coordinates from acceleration using euler integration




    def verlet(self):
        ax,ay = self.calcacc()
        x = x + vx*dt + 0.5 * ax * dt * dt
        y = y + vy*dt + 0.5 * ay * dt * dt
        vx = vx + ax * dt
        vy = vy + ay * dt
        satellite.updatepos(x,y)
        satellite.updatedistance()
        #calculates the new x and y coordinates from acceleration using euler integration




    def RK4(self):
          z = 0
    #run RK4 integrator - will need to be run once for velocity and once again for acceleration



    def circular(self):
        vcx2 = (G * self.mb) / self.dx
        vcy2 = (G * self.mb) / self.dy # vc is "velocity for circular", x and y are components
        vc = math.sqrt(vcx2 + vcy2)
        return(vc)
    #calculates velocity required for a circular orbit



    def escape(self):
        vc = self.circular()
        return (vc * sqrt2)
    #calculates velocity required for the satellite to escape the orbit
