import math
import pygame
from surfaces import *

#initialising constants
sqrt2 = 1.4142135623730950488016887242096980785696718753769
#math.sqrt function is inefficient, so I have a variable to hold sqrt2 so that I do not have to run it each time
 
G = 6.67 * 10 ** (-11) # gravitational constant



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

#constants which are added to the radii, used for scaling
sun_draw_radius_constant =20
satellite_draw_radius_constant =2

























class body: #this is the parent class for any object in the simulation. This can either be a "sun" or satellite
    global surfaces_list
    global zoom
    def __init__(self,myrad,myxpos,myypos,mycol,mysurf,mymass): #__init__ function is the constructor for the class which includes input validation

        try :
            self.radius = float(myrad)
            self.draw_radius = 5 + (sun_draw_radius_constant*1*10**9 + self.radius) * zoom /metres_per_pixel #draw_radius is the radius in pixels, so that it can be drawn on the surface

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
        self.draw_radius = 5+ (sun_draw_radius_constant*1*10**9 + self.radius) * zoom /metres_per_pixel

        """print("poszoom ", zoom) #this is the zoom which is used in classes.py, named differently to check consistency
        print("sun draw radius: ", self.draw_radius)
        print("sun draw x: ", self.draw_x)
        print("sun draw y: ", self.draw_y)
"""

























class satellite(body): # Class for satellites
    def __init__(self,myrad,myxpos,myypos,mycol,mysurf,mymass,my_sun,myv0,mytheta):
        super().__init__(myrad,myxpos,myypos,mycol,mysurf,mymass) # Constructor for parent class

        self.draw_radius = 2 + (satellite_draw_radius_constant*1*10**9 + self.radius) * zoom /metres_per_pixel #draw_radius is the radius in pixels, so that it can be drawn on the surface


        try:
            self.sun = my_sun # sun object which the satellite is orbiting
        except ValueError:
            print("Error: sun must be a body object")
            self.sun = None

        try:
            self.dx = float(self.sun.x) - float(self.x) # x distance between the sun and the satellite
        except ValueError:
            print("Error: sun x position must be a number")
            self.dx = 0

        try:
            self.dy = float(self.sun.y) - float(self.y)# y distance between the sun and the satellite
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


#setter
    def set_velocity(self,newv):
        try:
            self.v = float(newv) # initial velocity
        except ValueError:
            print("Error: initial velocity must be a number")
            self.v = 0

        self.vx = self.v*math.cos(self.theta)
        self.vy = self.v*math.sin(self.theta) #x and y componentsof initial velocity





#updating functions for animation

    def updatedistance(self):
        self.dx = self.sun.x - self.x
        self.dy = self.sun.y - self.y
        self.distance = math.sqrt((self.dx**2)+(self.dy**2))
        print("distance: ",self.distance)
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


    def update_drawing(self): # updates the drawing coordinates and radius of the satellite based on the current zoom level and position
        self.draw_radius = 2 + (satellite_draw_radius_constant*1*10**9 + self.radius) * zoom /metres_per_pixel

        self.draw_x = self.sun.draw_x + zoom * self.x/metres_per_pixel
        self.draw_y = self.sun.draw_y + zoom * self.y/metres_per_pixel
        #print("satellite draw radius: ", self.draw_radius)
        #print("satellite draw x: ", self.draw_x)
        #print("satellite draw y: ", self.draw_y)









#integration and maths
    def calcf(self):
        f = (G* self.sun.mass *self.mass) / self.distance*self.distance
        fx =  f * (self.dx/self.distance)
        fy = f * (self.dy/self.distance)
        print("force, ", f )
        print("force x: ", fx)
        print("force y: ", fy)
        return(fx,fy)
    # calculates the force on the satellite due to gravitational attraction to the sun




    def calcacc(self):
        fx,fy = self.calcf()
        ax = fx/self.mass
        ay = fy/self.mass
        return(ax,ay)
    #calculates acceleration of satellite using Newton's Second Law



    def euler(self, dt):
        ax,ay = self.calcacc()
        self.vx = self.vx + ax * dt
        self.vy = self.vy + ay * dt
        self.x = self.x + self.vx * dt
        self.y = self.y + self.vy * dt
        self.updatepos(self.x, self.y)
        self.updatedistance()
        #print("satellite draw_x: ", self.draw_x)
        #print("satellite draw_y: ", self.draw_y)
        #calculates the new x and y coordinates from acceleration using euler integration




    def verlet(self, dt):
        ax,ay = self.calcacc()
        self.x = self.x + self.vx*dt + 0.5 * ax * dt * dt
        self.y = self.y + self.vy*dt + 0.5 * ay * dt * dt
        self.vx = self.vx + ax * dt
        self.vy = self.vy + ay * dt
        self.updatepos(self.x, self.y)
        self.updatedistance()
        #calculates the new x and y coordinates from acceleration using euler integration




    def RK4(self):
          z = 0
    #run RK4 integrator - will need to be run once for velocity and once again for acceleration



    def circular(self):
        vcx2 = (G * self.sun.mass) / self.dx
        vcy2 = (G * self.sun.mass) / self.dy # vc is "velocity for circular", x and y are components
        vc = math.sqrt(vcx2 + vcy2)
        return(vc)
    #calculates velocity required for a circular orbit



    def escape(self):
        vc = self.circular()
        return (vc * sqrt2)
    #calculates velocity required for the satellite to escape the orbit
