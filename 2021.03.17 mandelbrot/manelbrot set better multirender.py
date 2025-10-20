import pygame, time,random
pygame.init()
scale = 8
screen = pygame.display.set_mode((192*scale, 128*scale))
done = False

def make_set(detail,x1,y1,zoom,colour):
    print('x = '+str(x1),'\ny = '+str(y1),'\nzoom = '+str(zoom))
    screen.fill((255,255,255))
    for y in range(128*scale):
        ye = (y*16)%(128*scale)+((y*16)//(128*scale))
        for x in range(192*scale):
            xl = ((x/(64*scale))/zoom)-2+x1
            yl = ((ye/(64*scale))/zoom)-1+y1
            b = yl
            a = xl
            stop = False
            trys = 0
            while not stop and trys<detail:
                c = (a**2)-(b**2)+xl
                d = (2*(a*b))+yl
                if (abs((a**2)-(b**2)))>4:
                    stop = True
                b = d
                a = c
                trys+=1
            colo = int((trys/detail)*len(colour))-1
            pygame.draw.rect(screen,colour[colo],pygame.Rect(x,ye,1,1))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
        pygame.display.flip()
    pygame.display.flip()
    nam = 1
    try:
        while 1:
            ting = pygame.image.load('mandelbrot'+str(nam)+'.png')
            nam+=1
    except:
        pygame.image.save(screen,'mandelbrot'+str(nam)+'.png')
    return nam

def cols(col1,col2,jump):
    r = (col1[0]-col2[0])/jump
    g = (col1[1]-col2[1])/jump
    b = (col1[2]-col2[2])/jump
    colours = []
    for q in range(jump):
        a = q+1
        colours.append((col1[0]-round(r*a),col1[1]-round(g*a),col1[2]-round(b*a)))
    return colours

detail = 500
x = 0
y = 0
zoom = 1
nam = 144

render_mode = False
render = [0,0,1]
allcols = []
colours = [(255,0,0),(0,255,0),(0,0,255)]#,(255,255,0),(255,0,255),(0,255,255),(128,0,0),(0,128,0),(0,0,128),(128,128,0),(128,0,128),(0,128,128),(192,192,192),(128,128,128),(153,153,255),(153,51,102),(255,255,204),(204,255,255),(102,0,102),(255,128,128),(0,102,204),(204,204,255),(0,0,128),(255,0,255),(255,255,0),(0,255,255)]
while detail>len(colours)*100:
    colours.append((random.randint(0,255),random.randint(0,255),random.randint(0,255)))
for q in range(len(colours)-1):
    allcols.append(cols(colours[q],colours[q+1],100))
nallcols = []
for a in allcols:
    for b in a:
        nallcols.append(b)
allcols = nallcols
skip = False
selected = 1

while 1:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    if not render_mode:
        if not skip:
            nam = make_set(detail,x,y,zoom,allcols)
            new_zoom = 10
        backing = pygame.image.load(str('mandelbrot'+str(nam)+'.PNG'))
    leave = False
    while not leave:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4:
                    new_zoom+=1
                if event.button == 5:
                    if new_zoom>1:
                        new_zoom-=1
                if event.button == 1:
                    leave = True
            print(event.type)
            if event.type == 768:
                if render_mode:
                    render_mode = False
                    for a in render:
                        nam = make_set(detail,a[0],a[1],a[2],allcols)
                else:
                    render_mode = True
                print('render is now',render_mode)
        screen.fill((255,255,255))
        screen.blit(backing,(0,0))
        mpos  = pygame.mouse.get_pos()
        pygame.draw.rect(screen,(255,255,255),pygame.Rect(mpos[0],mpos[1],192*scale/new_zoom,128*scale/new_zoom),2)
        pygame.display.flip()
    if render == False:
        print('zoom')
        x+=(mpos[0]/(192*scale)*3)/zoom
        y+=(mpos[1]/(128*scale)*2)/zoom
        zoom*=new_zoom
    else:
        render.append([x+(mpos[0]/(192*scale)*3)/zoom,y+(mpos[1]/(128*scale)*2)/zoom,zoom*new_zoom])
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(mpos[0],mpos[1],192*scale/new_zoom,128*scale/new_zoom),2)
        pygame.display.flip()
        time.sleep(0.5)
        print('added',render)
    
