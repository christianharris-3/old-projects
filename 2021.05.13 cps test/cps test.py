import pygame,time
pygame.init()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
def text_make(x,y,text,col,size):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    return [TextSurf,TextRect]

def button(rectt,txt,mpos,mprs,col,screen):
    if rectt.collidepoint(mpos):
        pygame.draw.rect(screen,(50,50,50),rectt)
        if mprs[0]:
            if not col: write(rectt.centerx,rectt.centery,txt,(0,250,0),45,screen)
            else: write(rectt.centerx,rectt.centery,txt,(250,50,50),45,screen)
            pygame.draw.rect(screen,(130,130,130),rectt,4)
            return True                                                                                             
    else:
        pygame.draw.rect(screen,(30,30,30),rectt)
    if not col: write(rectt.centerx,rectt.centery,txt,(0,180,0),45,screen)
    else: write(rectt.centerx,rectt.centery,txt,(180,50,50),45,screen)
    pygame.draw.rect(screen,(100,100,100),rectt,4)
    return False

def test(c_nums):
    screen = pygame.display.set_mode((800, 800))
    done = False
    clock = pygame.time.Clock()
    screen.fill((255,255,255))
    write(400,400,'LOADING',(0,0,0),100,screen)
    pygame.display.flip()
    clock.tick(1000)
    #c_nums = [text_make(400,400,str(x),(0,0,0),100) for x in range(10000)]
    t_nums = [text_make(80,40,str(x/10),(0,0,0),50) for x in range(60)]
    pygame.event.get()

    ct = 3
    while not done and not pygame.mouse.get_pressed()[ct-1]:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        screen.fill((255,255,255))
        write(400,400,'CLICK TO BEGIN',(0,0,0),100,screen)
        pygame.display.flip()
        clock.tick(1000)
    clicks = 0
    double_clicks = 0

    clicks_ot = 0

    last_click = time.time()
    start_time = time.time()
    
    frames = 0
    while not done and (int((time.time()-start_time)*10)/10<5.1):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                clicks+=1
                if time.time()-last_click<0.05:
                    double_clicks+=1
                last_click = time.time()

        screen.fill((255,255,255))
        screen.blit(t_nums[int((time.time()-start_time)*10)][0],t_nums[int((time.time()-start_time)*10)][1])
        screen.blit(c_nums[clicks][0],c_nums[clicks][1])
        pygame.display.flip()
        clock.tick(1000)
        frames+=1
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        screen.fill((255,255,255))
        write(400,150,str('cps: '+str(clicks/5)),(0,0,0),120,screen)
        write(400,300,str('clicks: '+str(clicks)),(0,0,0),50,screen)
        write(400,400,str('double clicks: '+str(double_clicks)),(0,0,0),50,screen)
        write(400,500,str('double clicks percent: '+str(int((double_clicks*2)/clicks*100))+'%'),(0,0,0),50,screen)
        if button(pygame.Rect(300,570,200,130),'RESTART',pygame.mouse.get_pos(),pygame.mouse.get_pressed(),(0,0,0),screen):
            test(c_nums)
        pygame.display.flip()
        clock.tick(1000)

    

c_nums = [text_make(400,400,str(x),(0,0,0),100) for x in range(10000)]
test(c_nums)
        
