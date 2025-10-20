import pygame,random,time
pygame.init()
screen = pygame.display.set_mode((680, 600))
clock = pygame.time.Clock()
images = [pygame.image.load('rock.png').convert(),pygame.image.load('paper.png').convert(),pygame.image.load('scissors.png').convert()]



def checker(player):
    check = -1
    loop1 = 0
    loop2 = 0
    found = [0,0]
    number = 0
    loop1 = (len(player)- 2)
    loop2 = loop1
    while loop1 != 0:
        while True:
            if player[check] == player[loop2]:
                loop2 -= 1
                check -= 1
                number += 1
            else:
                break
            if loop2 <= 0:
                break
        if number >= (found[0]):
            found = [int(number), (int(loop1))+ 1]

        number = 0 
        check = -1

        loop1 -= 1
        loop2 = loop1
        if loop1 == 0:
            return (found)
            







            
def text_objects(text, font, col, tog):
    if tog == 1:
        textSurface = font.render(text, True, (col,col,col))
    elif tog == 2:
        textSurface = font.render(text, True, (col,col,0))
    elif tog == 3:
        textSurface = font.render(text, True, (col,col,255))
    else:
        textSurface = font.render(text, True, (0,255,100))
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,tog):
    if tog == 2:
        largeText = pygame.font.Font('freesansbold.ttf',40)
    elif tog == 1:
        largeText = pygame.font.Font('freesansbold.ttf',80)
    elif tog == 3:
        largeText = pygame.font.Font('freesansbold.ttf',150)
    else:
        largeText = pygame.font.Font('freesansbold.ttf',60)
    TextSurf, TextRect = text_objects(text, largeText, col, tog)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

def button(h,w,t,x,y):
    mx = pygame.mouse.get_pos()
    if mx[0]>x and mx[0]<x+w and mx[1]>y and mx[1]<y+h:
        pygame.draw.rect(screen,(70,70,70),pygame.Rect(x,y,w,h))
        pre = pygame.mouse.get_pressed()
        if pre[0]:
            write(x+w/2,y+h/2,t,150,2)
            return True
    else:
        pygame.draw.rect(screen,(100,100,100),pygame.Rect(x,y,w,h))
    write(x+w/2,y+h/2,t,150,2)
    return False

class player_class:
    def __init__(self):
        self.choice = 'none'
        self.timerr = time.time()
        self.computerc = 'none'
        self.winstate = 'none'
    def buttons(self):
        if button(80,180,'Rock',50,500):
            self.choice = 'rock'
        if button(80,180,'Paper',250,500):
             self.choice = 'paper'
        if button(80,180,'Scissors',450,500):
             self.choice = 'scissors'
    def image(self,image,y):
        if image == 'rock':
            screen.blit(images[0],(250,y))
        elif image == 'paper':
            screen.blit(images[1],(250,y))
        elif image == 'scissors':
            screen.blit(images[2],(250,y))
    def timer(self,playerchoices):
        write(340,300,str(5-round(time.time()-self.timerr)),100,1)
        if 5-round(time.time()-self.timerr)<1:
            if self.choice == 'none':
                return 'lose'
            else:
                self.computer(playerchoices)
        return 'none'
    def computer(self,playerchoices):
        if len(playerchoices)>4:
            ping = checker(playerchoices)
            pred = playerchoices[ping[1]]
            if pred == 'scissors':
                self.computerc = 'rock'
            elif pred == 'rock':
                self.computerc = 'paper'
            else:
                self.computerc = 'scissors'
            self.image(self.computerc,100)
        else:
            posible = ['rock','paper','scissors']
            self.computerc = posible[random.randint(0,2)]
            self.image(self.computerc,100)    
    def win_check(self):
        if self.computerc != 'none':
            if self.computerc == 'rock' and self.choice == 'rock': self.winstate = 'draw'
            elif self.computerc == 'rock' and self.choice == 'paper': self.winstate = 'win'
            elif self.computerc == 'rock' and self.choice == 'scissors': self.winstate = 'lose'
            elif self.computerc == 'paper' and self.choice == 'rock': self.winstate = 'lose'
            elif self.computerc == 'paper' and self.choice == 'paper': self.winstate = 'draw'
            elif self.computerc == 'paper' and self.choice == 'scissors': self.winstate = 'win'
            elif self.computerc == 'scissors' and self.choice == 'rock': self.winstate = 'win'
            elif self.computerc == 'scissors' and self.choice == 'paper': self.winstate = 'lose'
            elif self.computerc == 'scissors' and self.choice == 'scissors': self.winstate = 'draw'
            return self.winstate
        return 'no'

def code(scores,playerchoices):
    done = False
    player = player_class()
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        screen.fill((255,255,255))
        player.buttons()
        player.image(player.choice,360)
        if player.timer(playerchoices) == 'lose':
            write(340,300,'lose',100,3)
            return 'lose','none'
        if player.win_check() != 'no':
            write(340,300,player.winstate,100,3)
            return player.winstate,player.choice
        write(50,300,(str(scores[0])+':'+str(scores[1])),200,2)
        pygame.display.flip()
        clock.tick(60)

playerchoices = []
scores = [0,0]
while 1:
    winner,c = code(scores,playerchoices)
    if c != 'none':
        playerchoices.append(c)
    write(50,300,(str(scores[0])+':'+str(scores[1])),200,2)
    pygame.display.update()
    if winner == 'win':
        scores[0]+=1
    elif winner == 'lose':
        scores[1]+=1
    time.sleep(3)
