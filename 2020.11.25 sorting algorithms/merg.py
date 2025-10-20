import pygame,random,time

width = int(input('Input the width '))
pygame.init()
screen = pygame.display.set_mode((width, 800))
clock = pygame.time.Clock()
done = False

def draw(tick,listt,lenn):
    if tick%1 == 0:
        thing = lenn
        count = 0
        while thing>2:
            count+=1
            thing = round(thing/2)
        count = count
        a = listt[-1]
        if lenn>10:
            pygame.draw.rect(screen,(0,0,0),pygame.Rect(len(listt)+draw_list[count]*(lenn),0,1,800))
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(len(listt)+draw_list[count]*(lenn),a*-1,1,800))

        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
                
    return tick+1
listt = []
for a in range(width):
    listt.append(random.randint(0,750))
list22 = listt.copy()
screen.fill((0,0,0))
for a in range(len(list22)):
    pygame.draw.rect(screen,(255,0,0),pygame.Rect(a,list22[a],1,800))
pygame.display.update()

thing = len(listt)
draw_list = []
while thing>1:
    draw_list.append(0)
    thing/=2
listt.sort()

def break_up(listt,tick,checks):
    if len(listt)==1:
        checks+=1
        return listt,tick,checks
    else:
        checks+=1
        mid = round(len(listt)/2)
        list1 = []
        list2 = []
        for w in range(len(listt)):
            if w<mid:
                checks+=1
                list1.append(listt[w])
            else:
                checks+=1
                list2.append(listt[w])
        nlist1,tick,checks = break_up(list1,tick,checks)
        nlist2,tick,checks = break_up(list2,tick,checks)
        done = False
        flist = []
        while len(nlist1)!=0 and len(nlist2)!=0:
            checks+=1
            if nlist1[0]<nlist2[0]:
                checks+=1
                flist.append(nlist1[0])
                nlist1.pop(0)
            else:
                checks+=1
                flist.append(nlist2[0])
                nlist2.pop(0)
            tick = draw(tick,flist,(len(nlist1)+len(nlist2)+len(flist)))
        if len(nlist1)==0:
            checks+=1
            for q in nlist2:
                flist.append(q)
        else:
            checks+=1
            for q in nlist1:
                flist.append(q)
        thing = len(listt)
        count = 0
        while thing>2:
            count+=1
            thing = round(thing/2)
        draw_list[count]+=1
        return flist,tick,checks
        


    
tick = 0
checks = 0
count = width
while not done:
    listt,tick,checks = break_up(listt,tick,checks)
    done = True
    
screen.fill((0,0,0))
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a,800,1,listt[a]*-1))
pygame.display.update()
print('swaps: ',tick,' checks: ',checks)
