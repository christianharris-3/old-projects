import pygame, time,random
pygame.init()
screen = pygame.display.set_mode((960, 640))
done = False
xl = 0
yl = 0

screen.fill((255,255,255))
for y in range(640):
    for x in range(960):
        xl = (((x/320-2)+2)/1)-2#+1.2535015738
        yl = (((y/320-1)+1)/1)-1#+0.90150002
        b = yl
        a = xl
        stop = False
        trys = 0
        while not stop and trys<100:
            c = (a**2)-(b**2)+xl
            d = (2*(a*b))+yl
            if (abs((a**2)-(b**2)))>4:
                stop = True
            b = d
            a = c
            trys+=1
        if trys == 100:
            col = 255
        else:
            col = int(trys*2.5)
        if col == 255:
            pygame.draw.rect(screen,(0,100,200),pygame.Rect(x,y,1,1))
        else:
            red = 100
            blue = 0
            green = col
            pygame.draw.rect(screen,(red,green,blue),pygame.Rect(x,y,1,1))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
    pygame.display.flip()
pygame.display.flip()
#pygame.quit()
