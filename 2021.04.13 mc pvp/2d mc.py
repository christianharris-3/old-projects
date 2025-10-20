import pygame,math,time
from databasestuf import *
pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
clock = pygame.time.Clock()
base = pygame.image.load('base2.png').convert()



class player:
    def __init__(self,x,y,direction,colour,name):
        self.x = x
        self.y = y
        self.name = name
        self.colour = colour
        self.direction = direction
        self.done = False
        self.player_size = 1
        self.sprint = False
        self.z = 1
        self.movez = 0
        self.movex = 0
        self.movey = 0
    def main(self):
        self.click_find()
        self.draw()
        self.movement()
        packet = self.packet_make()
        return packet
    def click_find(self):
        self.mpos = pygame.mouse.get_pos()
        self.clicking = []
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.done = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                self.clicking.append(event.button)
        self.buttons = pygame.key.get_pressed()
    def draw(self):
        po = [[16.49,14.04],[8.94,26.56],[11.31,45],[11.31,135],[8.94,153.44],[16.49,165.96],[16.49,194.04],[8.94,206.56],[11.31,225],[11.31,315],[8.94,333.44],[16.49,345.96]]
        poly = []
        for b in po:
            poly.append([self.x+b[0]*math.sin(((self.direction+b[1])*math.pi)/180)*self.z,self.y+b[0]*math.cos(((self.direction+b[1])*math.pi)/180)*self.z])
        pygame.draw.polygon(screen,self.colour,poly)
        write(self.x,self.y-20*self.z,self.name,(0,0,0),int(15*self.z),screen)
    def movement(self):
        try:
            self.direction = 360-math.degrees(math.atan((self.mpos[1]-self.y)/(self.mpos[0]-self.x)))
            if self.mpos[0]<self.x:
                self.direction+=180
        except:
            pass
        if self.buttons[pygame.K_LCTRL]:
            self.sprint = True
        if self.z == 1:
            self.movex = 0
            self.movey = 0
            multiplyer = 2.3024
            multiplyersprint = 2.9931
        else:
            self.currentxm*=0.98
            self.currentym*=0.98
            self.movex = self.currentxm
            self.movey = self.currentym
            multiplyer = 1
            multiplyersprint = 1.2
        if self.buttons[pygame.K_w]:
            if not self.sprint:
                self.movex-=math.sin(((self.direction-90)*math.pi)/180)*multiplyer
                self.movey-=math.cos(((self.direction-90)*math.pi)/180)*multiplyer
            else:
                self.movex-=math.sin(((self.direction-90)*math.pi)/180)*multiplyersprint
                self.movey-=math.cos(((self.direction-90)*math.pi)/180)*multiplyersprint
        else:
            self.sprint = False
        if self.buttons[pygame.K_s]:
            self.movex-=math.sin(((self.direction+90)*math.pi)/180)*multiplyer
            self.movey-=math.cos(((self.direction+90)*math.pi)/180)*multiplyer
        if self.buttons[pygame.K_a]:
            self.movex-=math.sin(((self.direction)*math.pi)/180)*multiplyer
            self.movey-=math.cos(((self.direction)*math.pi)/180)*multiplyer
        if self.buttons[pygame.K_d]:
            self.movex-=math.sin(((self.direction+180)*math.pi)/180)*multiplyer
            self.movey-=math.cos(((self.direction+180)*math.pi)/180)*multiplyer
        if self.buttons[pygame.K_SPACE] and self.z == 1:
            self.movez = 0.12
            self.movex = 1.1*(self.movex)
            self.movey = 1.1*(self.movey)
            self.currentxm = self.movex
            self.currentym = self.movey
        self.x+=self.movex
        self.y+=self.movey
        self.movez-=0.007
        self.z+=self.movez
        if self.z<1:
            self.z = 1
            self.movez = 0
            
    def packet_make(self):
        packet = [self.x,self.y,self.z,self.direction,self.name,self.colour[0],self.colour[1],self.colour[2]]
        return packet

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    TextSurf.set_alpha(127)
    screen.blit(TextSurf, TextRect)
    
def draw_other(packets):
    #packet index =  #x#y#height#direction#name#red#green#blue
    for p in packets:
        po = po = [[16.49,14.04],[8.94,26.56],[11.31,45],[11.31,135],[8.94,153.44],[16.49,165.96],[16.49,194.04],[8.94,206.56],[11.31,225],[11.31,315],[8.94,333.44],[16.49,345.96]]
        poly = []
        for b in po:
            poly.append([p[0]+b[0]*math.sin(((p[3]+b[1])*math.pi)/180)*p[2],p[1]+b[0]*math.cos(((p[3]+b[1])*math.pi)/180)*p[2]])
        pygame.draw.polygon(screen,(p[5],p[6],p[7]),poly)
        write(p[0],p[1]-(20*p[2]),p[4],(0,0,0),15*p[2],screen)
            
        
database = database()
        
packets = [[205.1370295193883, 591.2780122100771, 1, 496.5231172795446, 'BloodeyeBob', 0, 255, 0]]
steve = player(400,400,0,[255,0,0],'LazerWolfeGod')
while not done:
    for a in range(800//32+1):
        for b in range(800//32+1):
            screen.blit(base,(a*32,b*32))
    packet = steve.main()
    draw_other(packets)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
        
