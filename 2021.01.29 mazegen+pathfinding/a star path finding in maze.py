import pygame,math,random
pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
clock = pygame.time.Clock()




###################################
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
    lis = split(lis,0,0,width-1,height-1,(0,0),'v',0,scale,pygame,random,clock,done,screen)
    #draw_m(lis,rx,ry,rw,rh,scale,pygame,random,clock,done,screen)
    return lis
##    while not done:
##        draw(lis,0,0,0,0,pygame,random,clock,done,screen)

def draw_m(lis,rx,ry,rw,rh,scale,pygame,random,clock,done,screen):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    screen.fill((255,255,255))
    for y in range(len(lis)):
        for x in range(len(lis[y])):
            if lis[y][x] != 0:
                pygame.draw.rect(screen,(0,0,0),pygame.Rect(x*scale,y*scale,scale,scale))
    pygame.display.flip()
    clock.tick(1000)
    
def split(lis,rx,ry,rw,rh,cords,angle,depth,scale,pygame,random,clock,done,screen):
    if rw>=rh:
        angle = 'v'
    else:
        angle = 'h'
    if rw>2 and rh>2:
        loop_size = 0
        draw_m(lis,rx,ry,rw,rh,scale,pygame,random,clock,done,screen)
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
                nlis = split(nlis,rx,ry,place-rx,rh,deleted,'h',depth+1,scale,pygame,random,clock,done,screen)
            if rh>2 and rw-(place-rx)>2:
                nlis = split(nlis,place,ry,rw-(place-rx),rh,deleted,'h',depth+1,scale,pygame,random,clock,done,screen)
        else:
            if rw>2 and place-ry>2:
                nlis = split(nlis,rx,ry,rw,place-ry,deleted,'v',depth+1,scale,pygame,random,clock,done,screen)
            if rw>2 and rh-(place-ry):
                nlis = split(nlis,rx,place,rw,rh-(place-ry),deleted,'v',depth+1,scale,pygame,random,clock,done,screen)
        return nlis
    return lis

###########################






def draw(lis,items,nodes,path,start,target,scale):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    screen.fill((255,255,255))
    for y in range(len(lis)):
        for x in range(len(lis[y])):
            if lis[y][x] != 0:
                pygame.draw.rect(screen,(0,0,0),pygame.Rect(x*scale,y*scale,scale,scale))
    for a in items:
        pygame.draw.rect(screen,(0,0,255),pygame.Rect(a[0]*scale,a[1]*scale,scale,scale))
    for a in nodes:
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(a[0]*scale,a[1]*scale,scale,scale))
    pygame.draw.rect(screen,(100,0,50),pygame.Rect(start[0]*scale,start[1]*scale,scale,scale))
    pygame.draw.rect(screen,(0,100,0),pygame.Rect(target[0]*scale,target[1]*scale,scale,scale)) 
    if path != 'found':
        for a in path:
            pygame.draw.rect(screen,(0,255,0),pygame.Rect(a[0]*scale,a[1]*scale,scale,scale))
    else:
        pygame.draw.line(screen,(255,0,0),(0,0),(screen.get_width(),screen.get_height()),30)
    pygame.display.flip()
    clock.tick(1000)
    
def gen_grid():
    width = 51
    height = 31
    scale = 20
    return make_maze(width,height,scale),scale

def search(searched,nodes,lis,target):
    searchout = 0
    #print(nodes)
    val = nodes[0][3]
    for a in range(len(nodes)):
        if nodes[a][3]<val:
            val = nodes[a][3]
            searchout = a
    di = [[0,-1],[1,0],[0,1],[-1,0]]
    for i in range(4):
        if not([nodes[searchout][0]+di[i][0],nodes[searchout][1]+di[i][1]] in searched) and lis[nodes[searchout][1]+di[i][1]][nodes[searchout][0]+di[i][0]] == 0:
            temp = nodes[searchout][2].copy()
            temp.append(di[i])
            nodes.append([nodes[searchout][0]+di[i][0],nodes[searchout][1]+di[i][1],temp,(target[0]-(nodes[searchout][0]+di[i][0]))+(target[1]-(nodes[searchout][1]+di[i][1]))])
            searched.append([nodes[searchout][0]+di[i][0],nodes[searchout][1]+di[i][1]])
            if [nodes[-1][0],nodes[-1][1]] == target:
                return searched,nodes,temp
    del nodes[searchout]
    return searched,nodes,0

start = [1,1]  
lis,scale = gen_grid()
target = [len(lis[0])-1,len(lis)-2]
searched = [[start[0],start[1],]]
nodes = [[start[0],start[1],[],100000]]
path = []
found = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    draw(lis,searched,nodes,path,start,target,scale)
    if not found:
        if len(nodes)>0:
            searched,nodes,found = search(searched,nodes,lis,target)
        else:
            found = 'no path found'
        if found != 0:
            if found == 'no path found':
                print(found)
                path = 'found'
            else:
                path = [[start[0],start[1]]]
                for a in found:
                    path.append([path[-1][0]+a[0],path[-1][1]+a[1]])
            found = True
    pygame.display.flip()
    clock.tick(600)
pygame.quit()
