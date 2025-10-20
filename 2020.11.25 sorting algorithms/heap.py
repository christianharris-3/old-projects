import pygame,random,time

pygame.init()
screen = pygame.display.set_mode((2000, 800))
clock = pygame.time.Clock()
done = False

def draw(tick,hole_listt):
    if tick%1 == 0:
        screen.fill((0,0,0))
        for a in range(len(hole_listt)):
            pygame.draw.line(screen,(255,0,0),(a,800-hole_listt[a]),(a,800),1)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
    return tick+1

def swap(listt,first,second):
    temp = listt[first]
    listt[first] = listt[second]
    listt[second] = temp
    return listt

class heap:
    def __init__(s,listt,depth,place,index):
        s.index = index
        s.place = place
        s.child1 = 0
        for a in range(depth):
            s.child1+=2**a
        s.child1+=place*2+1
        s.child2 = s.child1+1
        if s.child2<len(listt)-1:
            s.child1_o = heap(listt,depth+1,((place+1)*2)-2,s.child1)
            s.child2_o = heap(listt,depth+1,((place+1)*2)-1,s.child2)
    def sort(s,listt):
        if s.child2<len(listt)-1:
            listt = s.child1_o.sort(listt)
            listt = s.child2_o.sort(listt)
        if s.child1>len(listt)-1:
            return listt
        elif s.child2>len(listt)-1:
            if listt[s.child1]>listt[s.index]: listt = swap(listt,s.child1,s.index)
        else:
            if listt[s.index]<listt[s.child1] and listt[s.index]<listt[s.child2]:
                if listt[s.child2]<listt[s.child1]: listt = swap(listt,s.child1,s.index)
                else: listt = swap(listt,s.child2,s.index)
            elif listt[s.index]<listt[s.child1]: listt = swap(listt,s.child1,s.index)
            elif listt[s.index]<listt[s.child2]: listt = swap(listt,s.child2,s.index)
        return listt
        
listt = []
for a in range(2000):
    listt.append(random.randint(0,750))

tick = 0
checks = 0
count = 800
sorted_list = []
start = time.time()
tree = heap(listt,0,0,0)
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    listt = tree.sort(listt)
    if len(listt)>0:
        sorted_list.append(listt[0])
        del listt[0]
    else:
        done = True
    hole_list = sorted_list.copy()
    for a in listt:
        hole_list.append(a)
    tick = draw(tick,hole_list)
end = time.time()   
screen.fill((0,0,0))
for a in range(len(hole_list)):
    pygame.draw.line(screen,(0,255,0),(a,800-hole_list[a]),(a,800),1)
pygame.display.update()
print('swaps: ',tick,' checks: ',checks,end-start)
