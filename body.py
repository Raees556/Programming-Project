import math
import pygame
sqrt2 = 1.4142135623730950488016887242096980785696718753769


class body:
	def __init__(self,myrad,myxpos,myypos,mycol,mysurf,mymass):
		self.radius = myrad
		self.x = myxpos
		self.y = myypos
		self.colour = mycol
		self.surface = mysurf
		self.mass = mymass #initialises the body object
            
    def draw(self):
        pygame.draw.circle(surface,colour,[xposition,yposition],radius)
    #draws the body as a circle on the given surface with a specific colour

	def getx():
		return x
        
	def gety():
		return y

	def changecolour(newcol):
		colour = newcol

	def getmass():
		return mass
	
	def setmass(newmass):
		mass = newmass

	def updatepos(newx,newy):
		xposition = newx
		yposition = newy #I will have to run body.draw() after this each time when I want to animate it


class satellite(body):
    def __init__(mysunxpos,mysunypos,mymb,myv0,mythetas):
        super.new()
        sunxpos = mysnuxpos
        sunypos = mysunypos
        mb = mymb
        dx = sunxpos - x
        dy = sunypos - y
        distance = math.sqrt((dx^2)+(dy^2))
        v = myv0
        thetas = mythetas
        vx = v*math.cos(thetas)
        vy = v*math.sin(thetas)
        G = 6.67 * 10 ** (-11)

    def updatedistance():
        dx = sunxpos - x
        dy = sunypos - y
        distance = math.sqrt((dx^2)+(dy^2))

    def getdistance():
        return distance

    def calcf():
        f = (G*mb*mass) / distance*distance
        fx =  f * (dx/distance)
        fy = f * (dy/distance)
        return(fx,fy)


    def calcacc():
        fx,fy = calcf()
        ax = Fx/ms
        ay = Fy/ms
        return(ax,ay)


    def euler():
        ax,ay = calcacc()
        vx = vx + ax * dt
        vy = vy + ay * dt
        x = x + vx * dt
        y = y +vy * dt
        satellite.updatepos(x,y)
        satellite.updatedistance()

    def verlet(v0,x,y,distance2,thetas,mb,ms,dt):
        ax,ay = calcacc()
        x = x + vx*dt + 0.5 * ax * dt * dt
        y = y + vy*dt + 0.5 * ay * dt * dt
        vx = vx + ax * dt
        vy = vy + ay * dt
        satellite.updatepos(x,y)
        satellite.updatedistance()

    def RK4():
          z = 0
    #run RK4 integrator - will need to be run once for velocity and once again for acceleration
    
    def circular():
        vcx2 = (G * mb) / dx
        vcy2 = (G * mb) / dy
        vc = math.sqrt(vcx2 + vcy2)

    def escape():
        vc = circular()
        return (vc * sqrt2)