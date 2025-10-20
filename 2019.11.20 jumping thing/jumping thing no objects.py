
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
is_blue = True
x = 30
y = 30
clock = pygame.time.Clock()
size = 100

##def col_box(x,y):
##        a(x,y.x1,x2,y1,y2)
##        if (x>x1-60 and x<x2) and (y<y1-60 and y>y2):
##            x = 0
##            y = 0
##                       
##def a(x,y,x1,x2,y1,y2):
##        x1 = 0
##        x2 = 800
##        y1 = 100
##        y2 = 120
##        pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(x1, y2, x2-x1, y2-y1))
##        return (x1,x2,y1,y2)
##           
while not done:
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        done = True
        screen.fill((0, 0, 0))
        mu=0
        mr=0
        ml=0
        md=0
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_UP]:
                y -= 5
                mu = 1
        if pressed[pygame.K_DOWN]:
                y += 5
                md = 1
        if pressed[pygame.K_LEFT]:
                x -= 5
                ml = 1
        if pressed[pygame.K_RIGHT]:
                x += 5
                mr = 1
        if pressed[pygame.K_SPACE]:
                sizec = 25
                size = 0
                for w in range(0,25):
                        screen.fill((0, 0, 0))
                        #a(x,y)
                        pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x-size, y-size, 60+(size*2), 60+(size*2)))
                        sizec-=2
                        size += sizec
                        x -= (ml*5-mr*5)
                        y -= (mu*5-md*5)
                        
                        pygame.display.flip()
                        clock.tick(60)
        #col_box(x,y)
        if x>740:
            x = 740
        if x<0:
            x = 0
        if y>740:
            y = 740
        if y<0:
            y = 0
       
        pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x, y, 60, 60))
        
        pygame.display.flip()
        clock.tick(60)
