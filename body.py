import math
import pygame
sqrt2 = 1.4142135623730950488016887242096980785696718753769
G = 6.67 * 10 ** (-11)
dt =0.01

class body:
    def __init__(self,myrad,myxpos,myypos,mycol,mysurf,mymass):
        self.radius = myrad
        self.x = myxpos
        self.y = myypos
        self.colour = mycol
        self.surface = mysurf
        self.mass = mymass #initialises the body object
    
    def draw(self):
        pygame.draw.circle(self.surface,self.colour,[self.x,self.y],(self.radius)/(1*10**7))
    #draws the body as a circle on the given surface with a specific colour, scaling it down by 10^7

    def getx(self):
        return self.x
        
    def gety(self):
        return self.y

    def changecolour(self,newcol):
        colour = newcol

    def getmass(self):
        return self.mass
    
    def setmass(self,newmass):
        mass = newmass

    def updatepos(self,newx,newy):
        xposition = newx
        yposition = newy #I will have to run body.draw() after this each time when I want to animate it


class satellite(body):
    def __init__(self,mysunxpos,mysunypos,mymb,myv0,mythetas):
        super.new(self)
        self.sunxpos = mysunxpos
        self.sunypos = mysunypos
        self.mb = mymb
        self.dx = self.sunxpos - self.x
        self.dy = self.sunypos - self.y
        self.distance = math.sqrt((self.dx^2)+(self.dy^2))
        self.v = myv0
        self.thetas = mythetas
        self.vx = self.v*math.cos(self.thetas)
        self.vy = self.v*math.sin(self.thetas)

    def updatedistance(self):
        dx = self.sunxpos - self.x
        dy = self.sunypos - self.y
        distance = math.sqrt((self.dx^2)+(self.dy^2))

    def getdistance(self):
        return self.distance

    def calcf(self):
        f = (G* self.mb *self.mass) / self.distance*self.distance
        fx =  f * (self.dx/self.distance)
        fy = f * (self.dy/self.distance)
        return(fx,fy)


    def calcacc(self):
        fx,fy = self.calcf()
        ax = fx/self.mass
        ay = fy/self.mass
        return(ax,ay)


    def euler(self):
        ax,ay = self.calcacc()
        vx = vx + ax * dt
        vy = vy + ay * dt
        x = x + vx * dt
        y = y +vy * dt
        satellite.updatepos(x,y)
        satellite.updatedistance()

    def verlet(self):
        ax,ay = self.calcacc()
        x = x + vx*dt + 0.5 * ax * dt * dt
        y = y + vy*dt + 0.5 * ay * dt * dt
        vx = vx + ax * dt
        vy = vy + ay * dt
        satellite.updatepos(x,y)
        satellite.updatedistance()

    def RK4(self):
          z = 0
    #run RK4 integrator - will need to be run once for velocity and once again for acceleration
    
    def circular(self):
        vcx2 = (G * self.mb) / self.dx
        vcy2 = (G * self.mb) / self.dy
        vc = math.sqrt(vcx2 + vcy2)
        return(vc)
    
    def escape(self):
        vc = self.circular()
        return (vc * sqrt2)