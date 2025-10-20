import pygame,math
pygame.init()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    text_size = pygame.font.Font('freesansbold.ttf',size)
    TextSurf, TextRect = text_objects(text, text_size, col)
    screen.blit(TextSurf, (int(x),int(y)))

def line_finding(level,scale):
    lines = []
    dirs = [[0,-1],[1,0],[0,1],[-1,0]]
    line_make = [[[0,0],[scale,0]],[[scale,0],[scale,scale]],[[0,scale],[scale,scale]],[[0,0],[0,scale]]]
    for x in range(len(level)):
        for y in range(len(level[x])):
            for a in range(4):
                try:
                    if level[x][y] == 1:
                        if level[x+dirs[a][0]][y+dirs[a][1]] != 1:
                            lines.append([(x*scale+line_make[a][0][0],y*scale+line_make[a][0][1]),(x*scale+line_make[a][1][0],y*scale+line_make[a][1][1])])
                    elif level[x+dirs[a][0]][y+dirs[a][1]] == 1:
                        if level[x][y] == 1:
                            lines.append([(x*scale+line_make[a][0][0],y*scale+line_make[a][0][1]),(x*scale+line_make[a][1][0],y*scale+line_make[a][1][1])])
                except:
                    pass
    return lines

#def fill()
scale = 30
width = 900
height = 600
screen = pygame.display.set_mode((width, height))
done = False
clock = pygame.time.Clock()
level = [[0 for y in range(int(height/scale))] for x in range(int(width/scale))]
#level = [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 4, 4, 4, 4, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 4, 4, 4, 4, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 4, 4, 4, 4, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 3, 3, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 3, 3, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 3, 3, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]
click_types = ['delete','walls','grid','goal','start']
cols = [(0,0,0),(180,183,252),[(249,246,255),(231,232,253)],(181,254,181),(181,254,181)]
click_type = 1
swap_prs = False
lines = []
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((0,0,0))
    mprs = pygame.mouse.get_pressed()
    mpos = pygame.mouse.get_pos()
    if mprs[2] and not swap_prs:
        swap_prs = True
        click_type+=1
        if click_type == len(click_types):
            click_type = 0
    elif not mprs[2]:
        swap_prs = False
    if mprs[0]:
        level[int(mpos[0]/scale)][int(mpos[1]/scale)] = click_type
    if mprs[1]:
        lines = line_finding(level,scale)
    for x in range(len(level)):
        for y in range(len(level[x])):
            if level[x][y] != 2:
                pygame.draw.rect(screen,cols[level[x][y]],pygame.Rect(x*scale,y*scale,scale,scale))
            else:
                if (x+y)%2 == 0:
                    pygame.draw.rect(screen,cols[level[x][y]][0],pygame.Rect(x*scale,y*scale,scale,scale))
                else:
                    pygame.draw.rect(screen,cols[level[x][y]][1],pygame.Rect(x*scale,y*scale,scale,scale))
    for a in lines:
        pygame.draw.line(screen,(0,1,13),a[0],a[1],2)
    write(0,0,('draw type: '+click_types[click_type]),(255,0,0),30,screen)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
        
