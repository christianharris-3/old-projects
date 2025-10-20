import pygame,math,time,random,copy
pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
clock = pygame.time.Clock()

class partical:
    def __init__(self):
        self.x = random.randint(100,700)
        self.y = random.randint(350,450)
        self.xc = random.randint(-20,20)
        self.yc = random.randint(-20,-10)
    def moaw(self):
        self.x+=self.xc
        self.y+=self.yc
        self.yc+=1
        self.xc*=0.95
        pygame.draw.circle(screen,(255,255,255),(round(self.x),self.y),5)
        

        
def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.Font('freesansbold.ttf',size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

def slider(h,m,num,minnum,maxnum,name):
    mx = pygame.mouse.get_pos()
    if maxnum-minnum>300:
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(minnum-30,h-30,maxnum+30-minnum+30,90))
        pygame.draw.rect(screen,(0,0,255),pygame.Rect(minnum-30,h-30,maxnum+30-minnum+30,90),5)
    else:
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(250,h-30,300,90))
        pygame.draw.rect(screen,(0,0,255),pygame.Rect(250,h-30,300,90),5)
    pygame.draw.line(screen,(0,255,0),(minnum,h),(maxnum,h),10)
    if type(num) == int:
        tnum = num
    else:
        if num:
            tnum = 2
        else:
            tnum = 0
    if not m:
        pygame.draw.circle(screen,(0,150,0),(minnum+tnum*20,h),20)
    else:
        pygame.draw.circle(screen,(0,200,0),(minnum+tnum*20,h),20)
    if not pygame.mouse.get_pressed()[0]:
        m = False
    if m:
        if mx[0]>minnum and mx[0]<maxnum:
            if type(num)==int:
                num = round((mx[0]-minnum)/20)
            else:
                if mx[0]>400:
                    num = True
                else:
                    num = False
    write(400,h+35,(name+str(num)),(0,255,0),25)
    if mx[0]>minnum-20+num*20 and mx[0]<minnum+20+num*20 and mx[1]>h-20 and mx[1]<h+20:
        m = True
    return m,num

def game(stacks,sticks,players,first,button_d):
    done = False
    array = []
    if first:
        player = 1
    else:
        player = 2
    for x in range(stacks):
        array.append([])
        for y in range(sticks):
            array[x].append(1)
        sticks+=1
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        screen.fill((255, 255, 255))
        if player == 1:
            for x in range(len(array)):
                for y in range(len(array[x])):
                    mx = pygame.mouse.get_pos()
                    if mx[0]>x*(800/len(array)) and mx[0]<x*(800/len(array))+(800/len(array)) and mx[1]>800-y*20-20 and mx[1]<800-y*20:
                        y2 = y
                        while 1:
                            try:
                                array[x][y2] = 2
                                y2+=1
                            except:
                                break
                        if pygame.mouse.get_pressed()[0] and not button_d:
                            button_d = True
                            while 1:
                                try:
                                    del array[x][y]
                                except:
                                    break
                            count = 0
                            for a in array:
                                if a!=[]:
                                    count+=1
                                    break
                            if count == 0:
                                done = True
                            else:
                                player+=1
                                if player == players+1:
                                    player = 1
        else:
            x,y = ai_move(array)
            print(x,y)
            for a in range(y):
                del array[x][0]
            count = 0
            for a in array:
                if a!=[]:
                    count+=1
                    break
            if count == 0:
                done = True
            else:
                player+=1
                if player == players+1:
                    player = 1

            
        pygame.draw.rect(screen,(round(255/player),player*50,0),pygame.Rect(0,0,800,100))
        pygame.draw.line(screen,(0,0,200),(0,100),(800,100),5)
        write(400,50,('Player '+str(player)),(0,0,200),80)
        
        for x in range(len(array)):
            for y in range(len(array[x])):
                if array[x][y] == 1:
                    pygame.draw.line(screen,(0,100,0),(round(x*(800/len(array))+(800/len(array)*(7/8))),800-y*20-10),(round(x*(800/len(array))+(800/len(array)*(1/8))),800-y*20-10),5)
                else:
                    pygame.draw.line(screen,(250,0,0),(round(x*(800/len(array))+(800/len(array)*(7/8))),800-y*20-10),(round(x*(800/len(array))+(800/len(array)*(1/8))),800-y*20-10),5)
        narr = []
        for x in range(len(array)):
            narr.append([])
            for y in range(len(array[x])):
                narr[x].append(1)
        array = narr.copy()
        if button_d:
            pre = pygame.mouse.get_pressed()
            if not pre[0]:
                button_d = False
        pygame.display.flip()
        clock.tick(60)
    time.sleep(0.3)
    particals = []
    for q in range(20):
        particals.append(partical())
    for a in range(1000):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        pygame.draw.rect(screen,(round(255/player),player*50,0),pygame.Rect(0,0,800,800))
        particals.append(partical())
        for t in particals:
            t.moaw()
        if particals[0].y>800:
            del particals[0]
        write(400,400,('Player '+str(player)+' Wins'),(0,0,200),100)
        pygame.display.update()
        clock.tick(60)

def ai_move(array):
    nar = copy.deepcopy(array)
    x = 0
    while array[x] == []:
        x+=1
    y = 0
    while True:
        try:
            del nar[x][0]
            powers = calc_cals(copy.deepcopy(nar))
            cancel = Canceled(powers)
            if cancel:
                return x,y+1
            y+=1
            if y>len(array[x])-1:
                x+=1
                while x<len(array) and array[x] == []:
                    x+=1
                if x>=len(array):
                    x2 = random.randint(0,len(array)-1)
                    while len(array[x2])==0:
                        x2 = random.randint(0,len(array)-1)
                    return x2,random.randint(1,len(array[x2])-1)
                y=0
                nar = copy.deepcopy(array)
        except:
            x2 = random.randint(0,len(array)-1)
            while len(array[x2])==0:
                x2 = random.randint(0,len(array)-1)
            return x2,random.randint(0,len(array[x2])-1)+1
        


def calc_cals(arr):
    stuf = []
    for a in range(len(arr)):
        for b in range(10,-1,-1):
            if b == -1:
                if len(arr[a])==1:
                   del arr[a][0]
                   stuf.append(0)
            else:
                if len(arr[a])>=2**b:
                    for c in range(2**b):
                        del arr[a][0]
                    stuf.append(2**b)
    return stuf
def Canceled(stuf):
    nums = [0 for x in range(0,11)]
    for a in range(0,11):
        for b in range(len(stuf)):
            if stuf[b] == 2**a:
                nums[a]+=1
    canceled = True
    for c in nums:
        if c%2 != 0:
            canceled = False
    return canceled
                    
            
            
        
        



moving1 = False
moving2 = False
moving3 = False
moving4 = False
stacks = 5
sticks = 1
players = 2
first = True
button_d = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen,(255,0,0),pygame.Rect(150,120,500,120))
    pygame.draw.rect(screen,(0,0,255),pygame.Rect(150,120,500,120),5)
    write(400,185,'NIM',(0,255,0),100)
    
    moving1,stacks = slider(300,moving1,stacks,200,600,'Number Of Stacks: ')
    moving2,sticks = slider(400,moving2,sticks,50,750,'Number Of Sticks: ')
    moving4,first = slider(500,moving4,first,380,420,'Start First: ')
    
    mx = pygame.mouse.get_pos()
    if mx[0]>300 and mx[0]<500 and mx[1]>680 and mx[1]<780:
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(300,680,200,100))
        pre = pygame.mouse.get_pressed()
        if pre[0] and not button_d:
            button_d = True
            game(stacks,sticks,players,first,button_d)
            button_d = False
    else:
        pygame.draw.rect(screen,(205,0,0),pygame.Rect(300,680,200,100))
    pygame.draw.rect(screen,(0,0,255),pygame.Rect(300,680,200,100),5)
    write(400,735,'GO',(0,255,0),100)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
        
