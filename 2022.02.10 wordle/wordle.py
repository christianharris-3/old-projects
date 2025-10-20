import pygame,random
pygame.init()
screen = pygame.display.set_mode((550, 650))
done = False
clock = pygame.time.Clock()

fl = open('full word list.txt','r')
words = fl.read().split('\n')
fl.close()

fl = open('used words.txt','r')
usedwords = fl.read().split('","')
random.shuffle(usedwords)
fl.close()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    return [TextSurf, TextRect]
    
left = 1073741904
right = 1073741903

class Wordle:
    def __init__(self,x,y,scale,wordlen,maxguesses,usedwords,allwords):
        self.x = x
        self.y = y
        self.scale = scale
        self.wordlen = wordlen
        self.maxguesses = maxguesses
        self.allwords = allwords
        self.selected = [0,0]
        self.answer = usedwords[random.randint(0,len(usedwords)-1)]
        self.guesses = [['' for a in range(wordlen)] for b in range(maxguesses)]
        self.drawguesses = [[[0] for a in range(wordlen)] for b in range(maxguesses)]
        self.realwordtick = 0
        self.wintick = 0
    def draw(self):
        pygame.draw.rect(screen,(100,100,255),pygame.Rect(self.x,self.y,self.scale*self.wordlen,self.scale*self.maxguesses))
        cols = [(255,255,255),(0,200,0),(200,100,0)]
        for word in range(self.maxguesses):
            for letter in range(self.wordlen):
                pygame.draw.rect(screen,cols[self.drawguesses[word][letter][0]],pygame.Rect(self.x+self.scale*letter+(self.scale*0.1),self.y+self.scale*word+(self.scale*0.1),self.scale*0.8,self.scale*0.8))
        pygame.draw.rect(screen,(100,200,50),pygame.Rect(self.x+self.scale*self.selected[0]+(self.scale*0.1),self.y+self.scale*self.selected[1]+(self.scale*0.1),self.scale*0.8,self.scale*0.8),2)
        for a in range(len(self.drawguesses)):
            for b in range(len(self.drawguesses[a])):
                if self.drawguesses[a][b] != [0]:
                    screen.blit(self.drawguesses[a][b][1][0],self.drawguesses[a][b][1][1])
        self.realwordtick-=1
        if self.realwordtick > 0:
            pygame.draw.rect(screen,(0,0,250),pygame.Rect(self.x+self.scale*0.1*self.wordlen,self.y+self.scale*2.5,self.scale*0.8*self.wordlen,self.scale*1))
            pygame.draw.rect(screen,(0,100,150),pygame.Rect(self.x+self.scale*0.1*self.wordlen,self.y+self.scale*2.5,self.scale*0.8*self.wordlen,self.scale*1),3)
            temp = write(self.x+self.scale*0.5*self.wordlen,self.y+self.scale*3,'Not a real word',(0,0,0),int(self.scale*0.6),screen)
            screen.blit(temp[0],temp[1])
        if self.wintick > 0:
            pygame.draw.rect(screen,(0,0,250),pygame.Rect(self.x+self.scale*0.1*self.wordlen,self.y+self.scale*2.5,self.scale*0.8*self.wordlen,self.scale*1))
            pygame.draw.rect(screen,(0,100,150),pygame.Rect(self.x+self.scale*0.1*self.wordlen,self.y+self.scale*2.5,self.scale*0.8*self.wordlen,self.scale*1),3)
            temp = write(self.x+self.scale*0.5*self.wordlen,self.y+self.scale*3,'You Won',(0,0,0),int(self.scale*0.6),screen)
            screen.blit(temp[0],temp[1])
    def type(self,event):
        if event.type == pygame.KEYDOWN:
            if event.key == 1073741904:
                if self.selected[0] == 0:
                    self.selected[0] = self.wordlen-1
                else:
                    self.selected[0]-=1
            elif event.key == 1073741903:
                if self.selected[0] == self.wordlen-1:
                    self.selected[0] = 0
                else:
                    self.selected[0]+=1
            block = [13,8,127,1073741912]
            if event.unicode != '' and not(event.key in block):
                try:
                    fail = int(event.unicode)
                except:
                    self.guesses[self.selected[1]][self.selected[0]] = event.unicode
                    self.drawguesses[self.selected[1]][self.selected[0]] = [0,write(int(self.x+self.scale*self.selected[0]+self.scale*0.5),int(self.y+self.scale*self.selected[1]+self.scale*0.5),event.unicode,(0,0,0),int(self.scale*0.6),screen)]
                    if self.selected[0] != self.wordlen-1:
                        self.selected[0]+=1
            elif event.key == 8 or event.key == 127:
                self.guesses[self.selected[1]][self.selected[0]] = ''
                self.drawguesses[self.selected[1]][self.selected[0]] = [0]
                if self.selected[0] != 0 and event.key == 8:
                    self.selected[0]-=1
            elif event.key == 13:
                self.guess = ''
                for a in range(self.wordlen):
                    if self.guesses[self.selected[1]][a] != '':
                        self.guess = self.guess+self.guesses[self.selected[1]][a]
                    else:
                        self.guess = ''
                        break
                self.guess = self.guess.lower()
                if self.guess != '':
                    if self.guess in self.allwords:
                        self.check()
                    else:
                        self.realwordtick = 100
    def check(self):
        if self.guess == self.answer:
            self.wintick = 100
        self.guess = list(self.guess)
        self.answercopy = list(self.answer)
        for a in range(len(self.guess)):
            if self.answercopy[a] == self.guess[a]:
                self.guess[a] = ''
                self.answercopy[a] = '-'
                self.drawguesses[self.selected[1]][a][0] = 1
        for a in range(len(self.guess)):
            if self.guess[a] in self.answercopy:
                self.drawguesses[self.selected[1]][a][0] = 2
        self.selected[1]+=1
        self.selected[0] = 0
            


wordle = Wordle(20,20,100,5,6,usedwords,words)
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        wordle.type(event)
    screen.fill((0, 0, 0))
    wordle.draw()
    pygame.display.flip()
    clock.tick(60)
        


    
