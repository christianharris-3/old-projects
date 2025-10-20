import pygame,random,copy
pygame.init()
screen = pygame.display.set_mode((1200,1300))
done = False
screen_size = 20
clock = pygame.time.Clock()

def rec(x,y,w,h,col):
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(x-1,y-1,w+2,h+2))
    pygame.draw.rect(screen, col, pygame.Rect(x+1,y+1,w-2,h-2))
def pol(points,col):
    pts = str(points)
    pts = pts.replace('[','')
    pts = pts.replace(']','')
    st = 'pygame.draw.polygon(screen,col,'+pts+')'
    pygame.draw.polygon(screen,col,points)
allcords = [[40,40],[40,1080],[120,1075]]
scale = 1
orthf = [[10,0,20,10,(171,101,41)],[0,10,10,30,(171,101,41)],[10,10,20,30,(171,101,41)],[30,10,10,30,(171,101,41)],[0,40,40,5,(165,161,149)],[10,45,20,5,(165,161,149)],[10,50,20,30,(171,101,41)],[0,45,10,145,(171,101,41)],[30,45,10,145,(171,101,41)],[10,160,20,30,(171,101,41)]]
ortht = [[0,0,10,1000,(171,101,41)],[10,0,20,20,(171,101,41)],[30,0,10,1000,(171,101,41)],[10,70,20,20,(171,101,41)],[10,92,20,6,(171,101,41)],[10,98,20,20,(171,101,41)],[10,850,20,30,(171,101,41)],[10,880,20,20,(171,101,41)],[10,900,20,100,(171,101,41)],[14,800,12,50,(106,106,101)],[10,780,20,20,(171,101,41)]]
orths = [[0,15,1000,30,(171,101,41)],[0,45,20,130,(171,101,41)],[70,45,20,130,(171,101,41)],[850,0,30,15,(171,101,41)],[900,45,100,5,(165,161,149)],[900,50,100,5,(165,161,149)],
         ['e',[[1,176],[101,176],[121,46],[139,46],[114,194],[1,194]],(171,101,41),[[-1,174],[99,174],[119,44],[141,44],[116,196],[-1,196]]],
         ['e',[[851,46],[879,46],[879,56],[998,56],[969,84],[881,84],[851,54]],(171,101,41),[[849,44],[881,44],[881,54],[1003,54],[971,86],[880,86],[849,55]]]]
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
            
    screen.fill((255,255,255))
    for a in ortht:
        rec(allcords[0][0]+a[0]*scale,allcords[0][1]+a[1]*scale,a[2]*scale,a[3]*scale,a[4])
    for a in orthf:
        rec(allcords[1][0]+a[0]*scale,allcords[1][1]+a[1]*scale,a[2]*scale,a[3]*scale,a[4])
    for a in orths:
        if a[0] == 'e':
            b = copy.deepcopy(a)
            for c in b[1]:
                c[0]+=allcords[2][0]
                c[1]+=allcords[2][1]
            for c in b[3]:
                c[0]+=allcords[2][0]
                c[1]+=allcords[2][1]
            pol(b[3],(0,0,0))
            pol(b[1],a[2])
        else:
            rec(allcords[2][0]+a[0]*scale,allcords[2][1]+a[1]*scale,a[2]*scale,a[3]*scale,a[4])
    
    pygame.display.flip()
    clock.tick(20)
    pygame.image.save(screen,'orth.png')
    break
