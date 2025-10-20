


def make_maze(width,height,scale):
    import pygame,random,time
    pygame.init()
    clock = pygame.time.Clock()
    done = False
    screen = pygame.display.set_mode((width*scale,height*scale))
    lis = []
    for y in range(height):
        lis.append([])
        for x in range(width):
            if (x == 0 or y == 0 or x == width-1 or y == height-1) and not ((x==0 and y==1) or (x==width-1 and y==height-2)):
                lis[y].append(1)
            else:
                lis[y].append(0)
    lis = split(lis,0,0,width-1,height-1,(0,0),'v',0,pygame,random,clock,done,screen)
    draw(lis,0,0,0,0,pygame,random,clock,done,screen)
    return lis
##    while not done:
##        draw(lis,0,0,0,0,pygame,random,clock,done,screen)

def draw(lis,rx,ry,rw,rh,pygame,random,clock,done,screen):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    screen.fill((255,255,255))
    #pygame.draw.rect(screen,(0,0,255),pygame.Rect(rx*20,ry*20,rw*20,rh*20))
    for y in range(len(lis)):
        for x in range(len(lis[y])):
            if lis[y][x] != 0:
                pygame.draw.rect(screen,(0,0,0),pygame.Rect(x*scale,y*scale,scale,scale))
    #pygame.draw.rect(screen,(0,0,255),pygame.Rect(rx*20,ry*20,rw*20,rh*20))
    pygame.display.flip()
    clock.tick(1000)
    
def split(lis,rx,ry,rw,rh,cords,angle,depth,pygame,random,clock,done,screen):
    if rw>=rh:
        angle = 'v'
    else:
        angle = 'h'
    if rw>2 and rh>2:
        loop_size = 0
        draw(lis,rx,ry,rw,rh,pygame,random,clock,done,screen)
        if angle == 'v':
            place = random.randint(rx+1,rx+rw-1)
            while (lis[ry][place] == 0 or lis[ry+rh][place] == 0) or place%2 == 1:
                place = random.randint(rx+1,rx+rw-1)
                loop_size+=1
            lines = [[place,y] for y in range(ry+1,ry+rh)]
        else:
            place = random.randint(ry+1,ry+rh-1)
            while (lis[place][rx] == 0 or lis[place][rx+rw] == 0) or place%2 == 1:
                place = random.randint(ry+1,ry+rh-1)
                loop_size+=1
            lines = [[x,place] for x in range(rx+1,rx+rw)]
        delet = random.randint(0,int((len(lines)-1)/2))*2
        deleted = lines[delet]
        #if random.randint(0,30)<28:
        del lines[delet]
        nlis = []
        for y in range(len(lis)):
            nlis.append([])
            for x in range(len(lis[0])):
                if [x,y] in lines:
                    nlis[y].append((depth*20+20,depth*20+20,depth*20+20))
                    if nlis[y][-1][0]+nlis[y][-1][1]+nlis[y][-1][2]>765:
                        del nlis[y][-1]
                        nlis[y].append((depth*10,depth*10,depth*10))
                else:
                    nlis[y].append(lis[y][x])
        if angle == 'v':
            if rh>2 and place-rx>2:
                nlis = split(nlis,rx,ry,place-rx,rh,deleted,'h',depth+1,pygame,random,clock,done,screen)
            if rh>2 and rw-(place-rx)>2:
                nlis = split(nlis,place,ry,rw-(place-rx),rh,deleted,'h',depth+1,pygame,random,clock,done,screen)
        else:
            if rw>2 and place-ry>2:
                nlis = split(nlis,rx,ry,rw,place-ry,deleted,'v',depth+1,pygame,random,clock,done,screen)
            if rw>2 and rh-(place-ry):
                nlis = split(nlis,rx,place,rw,rh-(place-ry),deleted,'v',depth+1,pygame,random,clock,done,screen)
        return nlis
    return lis

width = 101
height = 51
scale = 10
lis = make_maze(width,height,scale)
