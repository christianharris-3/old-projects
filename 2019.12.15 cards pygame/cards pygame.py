
import pygame, random, time

pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
clock = pygame.time.Clock()
car = [] 
cards = []
ac = []
total_val = []
go_b = False
go_t = False
go_s = False


suits = ['Hearts','Spades','Clubs','Diamonds']
for i in suits:
    cards.append([[2],[i],[2]])
    cards.append([[3],[i],[3]])
    cards.append([[4],[i],[4]])
    cards.append([[5],[i],[5]])
    cards.append([[6],[i],[6]])
    cards.append([[7],[i],[7]])
    cards.append([[8],[i],[8]])
    cards.append([[9],[i],[9]])
    cards.append([['J'],[i],[10]])
    cards.append([['Q'],[i],[10]])
    cards.append([['K'],[i],[10]])
    cards.append([['A'],[i],[11]])

def deal(car,hand):
    ran = random.randint(0,11)
    ras = random.randint(0,3)
    ran = cards[ran][0]
    ran = str(ran[round (len(ran)/2)]) 
    c = card(50,100,suits[ras],ran, len(car), False)
    if ran == 'A':
        ran = 11
    elif ran == 'J' or ran == 'Q' or ran == 'K':
        ran = 10
    else:
        ran = ran[0]
    if hand:
        total_val.append(ran)
    car.append(c)
    return car
        

def calc(total_val):
    total = 0
    for i in total_val:
        i = int(i)
        total += i
    total = str(total)
    return total        

def text_objects(text, font, col, tog):
    if tog == 1:
        textSurface = font.render(text, True, (col,col,col))
    elif tog == 2:
        textSurface = font.render(text, True, (col,0,0))
    else:
        textSurface = font.render(text, True, (0,255,100))
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,tog):
    str(text)
    if tog == 2:
        largeText = pygame.font.Font('freesansbold.ttf',50)
    elif tog == 1:
        largeText = pygame.font.Font('freesansbold.ttf',18)
    else:
        largeText = pygame.font.Font('freesansbold.ttf',100)
    TextSurf, TextRect = text_objects(text, largeText, col, tog)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

def Hearts(x,y):
    pygame.draw.polygon(screen, (255,0,0), ((x,y),(x+15,y-15),(x-15,y-15)))
    pygame.draw.circle(screen, (255,0,0), (x-7,y-15), 8)
    pygame.draw.circle(screen, (255,0,0), (x+7,y-15), 8)

def Diamonds(x,y):
    pygame.draw.polygon(screen, (255,0,0), ((x,y),(x+15,y-20),(x,y-40),(x-15,y-20)))

def Clubs(x,y):
    y-=3
    pygame.draw.circle(screen, (0,0,0), (x+8,y-1), 8)
    pygame.draw.circle(screen, (0,0,0), (x-7,y-1), 8)
    pygame.draw.circle(screen, (0,0,0), (x,y-11), 8)
    pygame.draw.polygon(screen, (0,0,0), ((x,y),(x+5,y+12),(x-5,y+12)))

def Spades(x,y):
    y-=5
    pygame.draw.polygon(screen, (0,0,0), ((x,y-25),(x+17,y),(x-17,y)))
    pygame.draw.circle(screen, (0,0,0), (x-8,y), 8)
    pygame.draw.circle(screen, (0,0,0), (x+9,y), 8)
    pygame.draw.polygon(screen, (0,0,0), ((x,y),(x+5,y+12),(x-5,y+12)))


def tog(toggled):
    if toggled == True:
        return '1'
    else:
        return'11'

def twist(car, go):
    if int(calc(total_val))<22:
        mx = pygame.mouse.get_pos()
        pre = pygame.mouse.get_pressed()
        if pre[0] == False:
            go = True
        if 60<mx[0] and 200>mx[0] and 350<mx[1] and 390>mx[1]:
            if pre[0] and go == True:
                car = (deal(car,True))
                go = False
            pygame.draw.rect(screen, (50,50,50), pygame.Rect(60,350,140,40))
            write(130,370,('Twist'),140, 1)
        else:
            pygame.draw.rect(screen, (100,100,100), pygame.Rect(60,350,140,40))   
            write(130,370,('Twist'),140,1)
        return go
    else:
        pygame.draw.rect(screen, (30,30,30), pygame.Rect(60,350,140,40))   
        write(130,370,('Twist'),140, 1)
        

def bust(total_val,go):
    if int(calc(total_val))>21:       
        mx = pygame.mouse.get_pos()
        pre = pygame.mouse.get_pressed()
        if pre[0] == False:
            go = True
        if 330<mx[0] and 470>mx[0] and 350<mx[1] and 390>mx[1]:
            if pre[0] and go == True:
                print('end')
                return (4)
            pygame.draw.rect(screen, (50,50,50), pygame.Rect(330,350,140,40))
            write(400,370,('Bust'),140, 1)
        else:
            pygame.draw.rect(screen, (100,100,100), pygame.Rect(330,350,140,40))   
            write(400,370,('Bust'),140, 1)
        return go
    else:
        pygame.draw.rect(screen, (30,30,30), pygame.Rect(330,350,140,40))   
        write(400,370,('Bust'),140, 1)
        
def stick(total_val,go):
    if int(calc(total_val))<22 and int(calc(total_val))>15:       
        mx = pygame.mouse.get_pos()
        pre = pygame.mouse.get_pressed()
        if pre[0] == False:
            go = True
        if 600<mx[0] and 740>mx[0] and 350<mx[1] and 390>mx[1]:
            if pre[0] and go == True:
                print('end stick')
                return (4)
            pygame.draw.rect(screen, (50,50,50), pygame.Rect(600,350,140,40))
            write(670,370,('Stick'),140, 1)
        else:
            pygame.draw.rect(screen, (100,100,100), pygame.Rect(600,350,140,40))   
            write(670,370,('Stick'),140, 1)
        return go
    else:
        pygame.draw.rect(screen, (30,30,30), pygame.Rect(600,350,140,40))   
        write(670,370,('Stick'),140, 1)

def dhandcal(dehand):
    total = 0
    for y in range(len(dehand)):
        if dehand[y].num == 'A':
            add = 11
        elif dehand[y].num == 'J' or dehand[y].num == 'Q' or dehand[y].num == 'K':
            add = 10
        else:
            add = dehand[y].num
        add = int(add)
        total += add
    return total

def dealercalc(total_val):
    dealer_hand = []
    for i in range (2):
        dealer_hand = deal(dealer_hand,False)
    while dhandcal(dealer_hand)<20:
        if dhandcal(dealer_hand) < 17:
            dealer_hand = deal(dealer_hand,False)
        else:
            if random.randint(0,1) == 1:
                dealer_hand = deal(dealer_hand,False)
    while dealer_hand[0].adone == False:
        for i in range(2):
            pygame.draw.rect(screen, (0,0,0), pygame.Rect(20,20,760,250))
            for i in range(len(dealer_hand)):
                dealer_hand[i].dloc()
                dealer_hand[i].draw()
            for a in range(len(car)):
                car[a].draw()
                car[a].loc()
            pygame.display.flip()
        write(400,300,('The dealers total is '+str(dhandcal(dealer_hand))),255,2)
        pygame.display.flip()
    time.sleep(4)
    screen.fill((0,0,0))
    de = int(dhandcal(dealer_hand))
    ha = int(calc(total_val))
    if de > 21 or ha > 21:
        if ha > 21:
            write(400,400, 'You Have Lost',255,2)
        elif de > 21 and ha < 22:
            write(400,400, 'You Have Won',255,2)            
    elif ha<=de:
        write(400,400, 'You Have Lost',255,2)
    else:
        write(400,400, 'You Have Won',255,2)

def s_button(s):    
    mx = pygame.mouse.get_pos()
    pre = pygame.mouse.get_pressed()
    if 330<mx[0] and 470>mx[0] and 400<mx[1] and 440>mx[1]:
        if pre[0]:
            return True
        pygame.draw.rect(screen, (50,50,50), pygame.Rect(330,400,140,40))
        write(400,420,('Start'),140, 1)
        return False
    else:
        pygame.draw.rect(screen, (100,100,100), pygame.Rect(330,400,140,40))   
        write(400,420,('Start'),140, 1)
        return False

    



class ace:
    def __init__(self,x,y,toggled,go,num):
        self.x = x
        self.y = y
        self.toggled = toggled
        self.go = go
        self.num = num
        
    def clicked(self):
        mx = pygame.mouse.get_pos()
        pre = pygame.mouse.get_pressed()
        if pre[0] == False:
            self.go = False
        if self.x+70>mx[0] and self.x-70<mx[0] and self.y+220<mx[1] and self.y+260>mx[1]:
            if pre[0] and self.go == False:
                if self.toggled == True: 
                    self.toggled = False
                    self.go = True
                    total_val[self.num] += 10
                else:
                    self.toggled = True
                    self.go = True
                    total_val[self.num] -= 10
            pygame.draw.rect(screen, (50,50,50), pygame.Rect(self.x-70,self.y+220,140,40))
            write(self.x,self.y+240,('Swap Value: '+tog(self.toggled)),90, 1)
        else:
            pygame.draw.rect(screen, (100,100,100), pygame.Rect(self.x-70,self.y+220,140,40))    
            write(self.x,self.y+240,('Swap Value: '+tog(self.toggled)),140, 1)
class card:
    def __init__(self,x,y,suit,num,carnum,adone):
        self.x = x
        self.y = y
        self.num = num
        self.suit = suit
        self.carnum = carnum
        self.adone = adone
        
    def draw(self):
        pygame.draw.polygon(screen, (255,255,255), ((self.x-50,self.y+80),(self.x+50,self.y+80),(self.x+60,self.y+70,),(self.x+60,self.y-70),(self.x+50,self.y-80),(self.x-50,self.y-80),(self.x-60,self.y-70),(self.x-60,self.y+70)))
        pygame.draw.polygon(screen, (0,0,255), ((self.x-50,self.y+80),(self.x+50,self.y+80),(self.x+60,self.y+70,),(self.x+60,self.y-70),(self.x+50,self.y-80),(self.x-50,self.y-80),(self.x-60,self.y-70),(self.x-60,self.y+70)),4)
        if self.suit == 'Diamonds':
            write(self.x,self.y+20,self.num,255,2)
            Diamonds(self.x,self.y-20)
        elif self.suit == 'Hearts':
            write(self.x,self.y+20,self.num,255,2)
            Hearts(self.x,self.y-20)
        elif self.suit == 'Spades':
            write(self.x,self.y+20,self.num,0,2)
            Spades(self.x,self.y-20)
        else:
            write(self.x,self.y+20,self.num,0,2)
            Clubs(self.x,self.y-20)

    def loc(self):
        if self.adone == False:
            if self.x<(self.carnum*150)+100:
                self.x+=int(round((self.carnum*150)+100)/60)
            if self.y<500:
                self.y+=4
            else:
                self.x = (self.carnum*150)+100
                self.adone = True
                car[self.carnum].acee(ac)

    def acee(self,ac):
        if self.num == 'A':
            a = ace(self.x, self.y-120,False, False,self.carnum)
            ac.append(a)

    def dloc(self):
        self.x = (self.carnum*150)+100
        if self.x<(self.carnum*150)+100:
            self.x+=int(round((self.carnum*150)+100)/60)
        else:
            self.x = (self.carnum*150)+100
            self.adone = True

            
        
        
            
for i in range(2):            
    car = deal(car,True)

g_done = False
start = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (50,0,150), pygame.Rect(10,10,780,780))
    pygame.draw.rect(screen, (0,0,0), pygame.Rect(20,20,760,760))

    
    while start == False:
        start = (s_button(start))
        write(400,300,'21',255,3)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

    if car[0].adone == True:
        write(400,700,('The total value is '+calc(total_val)),255,2)
    
    for a in range(len(car)):
        car[a].draw()
        car[a].loc()
    for a in range(len(ac)):
        ac[a].clicked()

    if g_done == False:  
        go_t = twist(car, go_t)
        go_b = bust(total_val, go_b)
        go_s = stick(total_val, go_s)
        
    try:
        if bust(total_val,go_b) == 4 and car[len(car)-1].adone:
            g_done = True
        if stick(total_val,go_s) == 4:
            g_done = True     
    except:
        pass

    if g_done == True:
        dealercalc(total_val)
        done = True
        
    pygame.display.flip()
    clock.tick(60)
        
