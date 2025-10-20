import pygame,time,random
pygame.init()
w = 800
h = 450
screen = pygame.display.set_mode((w, h))
done = False
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface

def write(text,col,size):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf = text_objects(text, largeText, col)
    return TextSurf

data = [[29,(0,102,177)],[20,(0,166,80)],[14,(237,27,35)],[9,(88,45,145)],[8,(246,133,30)],[7.8,(34,30,31)],[4.6,(255,209,4)],[3.5,(146,146,145)],[2.6,(236,237,237)],[1.5,(93,45,2)]]
#data = [[27,(92,45,3)],[19,(253,211,5)],[14,(250,134,25)],[11,(148,148,148)],[8.9,(86,45,151)],[5.5,(240,26,34)],[4.2,(30,30,30)],[4.2,(238,236,237)],[4,(0,168,77)],[3.4,(0,103,185)]]

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    screen.fill((255,255,255))
    for a in range(len(data)):
        pygame.draw.rect(screen,data[a][1],pygame.Rect(20+a*((w-40)/len(data))+3,h-20-((h-40)/(data[0][0]+1)*data[a][0]),(w-40)/len(data)-6,(h-40)/(data[0][0]+1)*data[a][0]))
    pygame.draw.line(screen,(0,0,0),(15,20),(15,h-20),4)
    pygame.draw.line(screen,(0,0,0),(15,h-20),(w-20,h-20),4)
    screen.blit(write('Favourite Colours',(0,0,0),50),(w*0.3,h/5))
    pygame.display.flip()
    clock.tick(60)
    pygame.image.save(screen,'graph.png')
