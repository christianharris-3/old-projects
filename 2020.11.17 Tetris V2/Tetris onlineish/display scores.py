import pygame
import time
from filehandling import *
pygame.init()
screen=pygame.display.set_mode((600,600))
clock = pygame.time.Clock()
Scale = lambda original, new: new/original
BestScore = lambda x: x[1]

Black = (0,0,0)
Blue = (0,100,255)
White = (255,255,255)
Red = (255,0,0)

def message_display(text,XPos,YPos, col,Size):
	text_size = pygame.font.Font('freesansbold.ttf',Size)
	TextSurf, TextRect = text_objects(text, text_size, col)
	screen.blit(TextSurf, (int(XPos),int(YPos)))


def text_objects(text,font,col):
	textSurface = font.render(text, True, col)
	return textSurface, textSurface.get_rect()
    
def ReadScores():
    thing = get_data()
    Txt = [x.split(':') for x in thing]
    ReadTxt = [[(x[0].lower()).strip(),int(x[1])]for x in Txt] 
    print(ReadTxt)
    return ReadTxt
##    try:
##        filename = 'scores.txt'
##        mode = 'r'
##        fh = open(filename,mode)
##        Txt = [x.split(':') for x in (fh.read().split('\n'))]
##        ReadTxt = [[(x[1].lower()).strip(),int(x[0])]for x in Txt]
##        fh.close()
##        return (ReadTxt)
##    except:
##        print('fail')
##    finally:
##        try:
##            fh.close()
##        except:
##            pass
##    return(False)

def ReadBoard():
        return([[0 for x in range(10)] for y in range(20)])

class PygameClass:
    def __init__(self, Scores, Board):
        self.Scores = Scores
        self.Sorted = sorted(self.Scores, key= BestScore, reverse=True)
        self.screen=pygame.display.set_mode((800,600),pygame.RESIZABLE)
        self.draw()
        self.Board = Board
    def drawBoard(self):
        for XLines in range(11):
                pygame.draw.rect(self.screen,(Black),pygame.Rect(int((XLines*21+500)*self.WidthScale),int(150*self.HeightScale),int((1)*self.WidthScale), int(421*self.HeightScale)))
                
        for YLines in range(21):
                pygame.draw.rect(self.screen,(Black),pygame.Rect(int(500*self.WidthScale),int((YLines*21+150)*self.HeightScale),int((211)*self.WidthScale),int(1*self.HeightScale)))

    def drawScore(self):
        message_display("High Scores",10*self.WidthScale, 5*self.HeightScale, Red, int(70*(self.HeightScale)))
        
        pygame.draw.rect(self.screen,(Blue),pygame.Rect(int(10*self.WidthScale),int(75*self.HeightScale),int(400*self.WidthScale),int(515*self.HeightScale)))
        ting = []
        YCord = 0
        for Person in (self.Sorted):
                if not Person[0] in ting:
                        if YCord >= 20:
                                break
                        message_display((str(YCord+1)+'. '+Person[0]), 10*self.WidthScale, (YCord*25+80)*self.HeightScale, Black, 30)
                        message_display(str(Person[1]), 250*self.WidthScale, (YCord*25+80)*self.HeightScale, Black, 30)
                        YCord+=1
                        ting.append(Person[0])
        
    def draw(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.VIDEORESIZE:
                screen=pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
        self.screen.fill(White)

        self.WidthScale = Scale(800, self.screen.get_width())
        self.HeightScale = Scale(600, self.screen.get_height())

        self.drawScore()
        self.drawBoard()
             

        clock.tick(100)
        pygame.display.update()
	
    def updateScores(self,Scores):
        self.Scores = Scores
        self.Sorted = sorted(self.Scores, key= BestScore, reverse=True)

        
def main():
    ReadTxt = False
    while ReadTxt == False:
        ReadTxt = ReadScores()
        TimeSinceReadScores = time.time()
    Board = False
    while Board == False:
        Board = ReadBoard()
        TimeSinceReadBoard = time.time()
        
    PygameObj = PygameClass(ReadTxt, Board)

    while True:
        if time.time() - TimeSinceReadScores > 5:
            ReadTxt = ReadScores()
            if ReadTxt != False:
                PygameObj.updateScores(ReadTxt)
            TimeSinceReadScores = time.time()

        PygameObj.draw()
        
main()

        
        
    
    

