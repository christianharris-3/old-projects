import pygame,math
pygame.init()
screen = pygame.display.set_mode((900, 900))
done = False
clock = pygame.time.Clock()

def go(x,y,s,depth):
    if depth>0:
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(x+(s/3),y+(s/3),s/3,s/3))
        locations = [[0,0],[1,0],[2,0],[2,1],[2,2],[1,2],[0,2],[0,1]]
        for a in range(8):
            go(x+(s/3)*locations[a][0],y+(s/3)*locations[a][1],s/3,depth-1)

depth = 8
size = 900
menga = pygame.image.load('mengasponge.png')
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((255,255,255))
    screen.blit(pygame.transform.scale(menga,(size,size)),(0,0))
    pygame.display.flip()
    clock.tick(60)
    size+=10
    if size == 2700:
        size = 900
pygame.quit()
        
