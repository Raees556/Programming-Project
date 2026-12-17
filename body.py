import math
import pygame
from main import surfaces

#initialising constants
sqrt2 = 1.4142135623730950488016887242096980785696718753769
#math.sqrt function is inefficient, so I have a variable to hold sqrt2 so that I do not have to run it each time
G = 6.67 * 10 ** (-11) # gravitational constant
dt =0.01 # maths timestep

class body: #this is the parent class for any object in the simulation. This can either be a "sun" or satellite
    global surfaces
    def __init__(self,myrad,myxpos,myypos,mycol,mysurf,mymass):
        try :
            self.radius = float(myrad)
        except ValueError:
            print("Error: radius must be a number")
        
        try:
            self.x = float(myxpos) #xposition
        except ValueError:
            print("Error: x position must be a number")
        
        try:
            self.y = float(myypos) #yposition
        except ValueError:
            print("Error: y position must be a number")
        
        try:
            self.mass = float(mymass) #mass of body
        except ValueError:
            print("Error: mass must be a number")

        if isinstance(mycol,list) and len(mycol) == 3:
            flag = True
            for i in mycol:
                if not isinstance(i,int):
                    flag = False
            if flag:
                self.colour = mycol
            else:
                print("Error: colour must be a list of 3 integers")
        else:
            print("Error: colour must be a list of 3 integers")

        if mysurf in surfaces:
            self.surface = mysurf #surface it will be drawn on
        else:
            print("Error: surface is not defined")
    
    def draw(self):
        pygame.draw.circle(self.surface,self.colour,[self.x,self.y],(self.radius)/(1*10**7))
    #draws the body as a circle on the given surface with a specific colour, scaling it down by 10^7



#getter and setter functions
    def getx(self):
        return self.x
        
    def gety(self):
        return self.y

    def changecolour(self,newcol):
        self.colour = newcol
    # I will need to re-draw the object after this to update the colour

    def getmass(self):
        return self.mass
    
    def setmass(self,newmass):
        self.mass = newmass

    def updatepos(self,newx,newy):
        self.x = newx
        self.y = newy #I will have to run body.draw() after this each time when I want to animate it





class satellite(body): # Class for satellites
    def __init__(self,myrad,myxpos,myypos,mycol,mysurf,mymass,mysunxpos,mysunypos,my_sun_mass,myv0,mytheta):
        super().__init__(myrad,myxpos,myypos,mycol,mysurf,mymass) # Constructor for parent class
        
        self.sunxpos = mysunxpos
        self.sunypos = mysunypos #coordinates of the satellite's sun
        
        self.mb = my_sun_mass #mb is the mass of the sun the satellite is orbiting
        self.dx = self.sunxpos - self.x

        self.dy = self.sunypos - self.y # dx and dy hold the distance in x and y coordinates from the sun
        self.distance = math.sqrt((self.dx**2)+(self.dy**2) )# distance is the distance between the sun and the satellite 
        
        self.v = myv0 # initial velocity
        self.theta = mytheta # angle of velocity - measured clockwise from the y axis of the satellite
        
        self.vx = self.v*math.cos(self.theta)
        self.vy = self.v*math.sin(self.theta) #x and y coordinates of initial velocity



    def updatedistance(self):
        self.dx = self.sunxpos - self.x
        self.dy = self.sunypos - self.y
        self.distance = math.sqrt((self.dx^2)+(self.dy^2))
        #updating distance from the sun - as this will change as the satellite moves



    def getdistance(self):
        return self.distance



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
