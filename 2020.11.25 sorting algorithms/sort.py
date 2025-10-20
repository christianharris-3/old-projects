import pygame,random,time
pygame.init()
width = 1200
height = 600
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
done = False

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
def draw(tick):
    if tick%1 == 0:
        screen.fill((0,0,0))
        for a in range(len(listt)):
            #print((a,800,1,listt[a]*-1))
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(a*10,listt[a],10,800))
        pygame.display.flip()
    return tick+1

def compare(alist):
    r = random.randint(0,99)
    t = r
    while t == r:
        t = random.randint(0,99)
    if t>r:
        if alist[t]<alist[r]:
            temp = alist[t]
            alist[t] = alist[r]
            alist[r] = temp
    else:
        if alist[t]>alist[r]:
            temp = alist[t]
            alist[t] = alist[r]
            alist[r] = temp

def ite(alist,ind,tick,swap,a):
    if swap:
        temp = alist[a]
        alist[a] = alist[a+ind]
        alist[a+ind] = temp
    return tick
    
artists = ['Adele','Alec Benjamin','Bastille','Billie Eilish','Boyinaband','Coldplay','Dream','Ed Sheeran','Fall Out Boys','Gary Jules','Gotye','Green Day','Hozier','Imagine Dragons','Johnny Cash','The Killers','League of Legends','Lena Raine','Lewis Capaldi','Lil Pitchy','Lovejoy',"martin O'Donnell",'Muse','Oasis','Olivia Rodrigo','OneRepublic','Owl City','Panik!At the disco','The Score','The Script','Simon & Garfunkel','TheFatRat','Tryhardninja','Tubbo','Twenty One pilots','The White Stripes','Wilber Soot','The Wombats']
music = [['Rolling in the Deep','Rumour Has It','Turning Tables','Set Fire to the Rain','Someone Like You','Hello','I Miss You','water Under the Bridge','River Lea','Love In The Dark'],['If We Have Each Other','Water Fountain','Let Me Down Slowly','Boy In The Bubble','Older','The Way You Felt',"I'm Not A Cynic"],['Pompeii'],['lovely'],['Empty','Life Is Fun'],['Something Just Like This','Hymm for the Weekend','Paradise','us Against the World','Every Teardrop is a Waterfall','Princess of china','My Universe','Politik','God Put a Smile upon Your Face','The Scientist','Clocks','Viva La vida','Fix You','Speed of Sound'],['Change My Clothes','Mask','Roadtrip'],['Castle on the Hill','Shape of You'],['Centuries','Immortals'],['Mad World'],['Somebody That i Used To Know'],['Boulevard of Broken Dreams'],['Take Me To Church'],['Believer','Radioactive','Demons','On Top Of The World','Warriors'],['Hurt'],['Mr.Brightside'],['Legends Never Die','RISE'],['Pigstep'],['Someone You Loved'],['Just For You',"Livin' for That"],['Taunt','One Day','Sex Sells','Cause for Concern','Oh Yeah, You Gonna Cry?','Model Buses','Concrete','Perfume',"You'll Understand When You're Older",'The Fall',"It's All Futile! It's All Pointless!"],['Halo'],['Butterflies and Hurricanes'],['Wonderwall','Champagne Supernova',"Don't Look Back In Anger"],['Divers license','good 4 u'],['Counting Stars'],['Shooting Star'],['Crazy = Genius','La Devotee','High Hopes','Casual Affair',"Lets Kill Tonight",'Ready to Go','The Calendar'],['On And On'],['Hall of Fame','Superheroes'],['The Sound of Silence'],['Close To The Blue','Hiding In The Blue','Let Love Win'],['Take Back the Night','Dragonhearted'],['Life By The Sea'],['Stressed Out','Ride','Heathens'],['Seven Nation Army'],['Maybe I was Boring','Saline Solution'],['Cheetah Tongue','Moving to New York']]

listt = []
for a in range(len(music)):
    for b in range(len(music[a])):
        listt.append([music[a][b],artists[a]])
random.shuffle(listt)

lista = []
for a in range(len(listt)):
    lista.append(random.randint(0,height))
random.shuffle(lista)
    
tick = 0
checks = 0
sort = round(len(listt)/2)
swaps = 0
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    for a in range(len(listt)-sort):
        while not done:
            clicked = 0
            screen.fill((255,255,255))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
                if event.type == 1025:
                    if pygame.mouse.get_pos()[0]<width/2:
                        clicked = 1
                        swaps+=1
                    else:
                        clicked = 2
                        swaps+=1
                    if lista[a]<lista[a+sort]:
                        temp = lista[a]
                        lista[a] = lista[a+sort]
                        lista[a+sort] = temp
            if pygame.mouse.get_pos()[0]<height:
                pygame.draw.rect(screen,(140,140,140),pygame.Rect(0,0,width/2,height))
            else:
                pygame.draw.rect(screen,(140,140,140),pygame.Rect(width/2,0,width/2,height))
            for c in range(len(lista)):
                pygame.draw.rect(screen,(200,200,200),pygame.Rect(c*(width/len(lista)),lista[c],width/len(lista)+1,height))
                
            pygame.draw.rect(screen,(100,150,200),pygame.Rect(a*(width/len(lista)),lista[a],width/len(lista)+1,height))
            pygame.draw.rect(screen,(100,100,200),pygame.Rect((a+sort)*(width/len(lista)),lista[a+sort],width/len(lista)+1,height))
            
            pygame.draw.line(screen,(255,0,0),(width/2,0),(width/2,width),4)
            write(width*0.25,height/3,listt[a][0],(255,0,0),50,screen)
            write(width*0.25,height/3*2,listt[a][1],(255,0,0),50,screen)
            write(width*0.75,height/3,listt[a+sort][0],(255,0,0),50,screen)
            write(width*0.75,height/3*2,listt[a+sort][1],(255,0,0),50,screen)
            write(width*0.9,height*0.9,str(swaps),(255,0,0),80,screen)
            if clicked == 1:
                tick = ite(listt,sort,tick,True,a)
                break
            elif clicked == 2:
                tick = ite(listt,sort,tick,False,a)
                break
            pygame.display.update()
    sort = round(sort*0.7)
    if sort == 0:
        sort = 1

    
screen.fill((0,0,0))
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a*10,listt[a],10,800))
pygame.display.update()
print('swaps: ',tick,' checks: ',checks)
