import pygame,random
pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
clock = pygame.time.Clock()

class line:
    def __init__(self,y):
        p = [(0,255,0),(255,0,0)]
        if random.randint(0,10)<7:
            self.t = p[0]
        else:
            self.t = p[1]
        self.x = random.randint(0,750)
        self.y = y
    def moaw(self,ys):
        pygame.draw.line(screen,self.t,(self.x,800-(self.y-ys)),(self.x+50,800-(self.y-ys)),5)

def game():
    done = False
    x = 400
    y = 400
    yc = 0
    ys = 0
    lines = []
    max_ys = 0
    for a in range(10):
        lines.append(line(random.randint(0,800)))
    line_ran = 60

    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True                
        screen.fill((255,255,255))
        if y<0:
            done = True
        print(ys)
        x = pygame.mouse.get_pos()[0]
        for b in lines:
            b.moaw(ys)
            for a in range(6):   
                if b.x+a*10<x+15 and b.x+a*10>x-15 and b.y-ys<y+15 and b.y-ys>y-15 and yc<0:
                    if b.t == (0,255,0):
                        yc = 35
                    else:
                        done = True
                    break
        pygame.draw.circle(screen,(0,0,0),(x,800-(y)),15)
        while y>650:
            y-=1
            ys+=1
            if random.randint(0,line_ran) == 0:
                line_ran = 200
                lines.append(line(ys+800))
            else:
                line_ran-=1
        if y>250 and yc>0:
            y-=round(yc/2)
            ys+=round(yc/2)
            for a in range(round(yc/2)):
                if random.randint(0,line_ran) == 0:
                    line_ran = 200
                    lines.append(line(ys+800))
                else:
                    line_ran-=1

        yc-=1
        y+=yc
        pygame.display.flip()
        clock.tick(30)
        
while 1:
    game()
