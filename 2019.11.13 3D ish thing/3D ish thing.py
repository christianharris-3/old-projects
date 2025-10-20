
import pygame

pygame.init()
screen = pygame.display.set_mode((600, 600))
done = False
x = 30
y = 30

clock = pygame.time.Clock()

while not done:
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        done = True
        
        normal = True
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_UP]:
            y -= 5
            normal = False
            screen.fill((0, 0, 0))
            pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(x-2, y-2, 64, 64))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x, y, 60, 30))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x, y+32, 60, 26))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+10, y+5, 10, 5))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+40, y+5, 10, 5))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+10, y+15, 40, 10))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x+20, y+15, 20, 5))
            
        if pressed[pygame.K_DOWN]:
            y += 5
            normal = False
            screen.fill((0, 0, 0))
            pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(x-2, y-2, 64, 64))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x, y+30, 60, 30))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x, y, 60, 26))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+10, y+35, 10, 5))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+40, y+35, 10, 5))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+10, y+45, 40, 10))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x+20, y+45, 20, 5))
            
        if pressed[pygame.K_LEFT]:
            x -= 5
            normal = False
            screen.fill((0, 0, 0))
            pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(x-2, y-2, 64, 64))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x, y, 30, 60))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x+32, y, 26, 60))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+5, y+10, 5, 10))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+20, y+10, 5, 10))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+5, y+30, 20, 20))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x+10, y+30, 10, 10))
            
        if pressed[pygame.K_RIGHT]:
            x += 5
            normal = False
            screen.fill((0, 0, 0))
            pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(x-2, y-2, 64, 64))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x+30, y, 32, 60))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x, y, 26, 60))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+35, y+10, 5, 10))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+50, y+10, 5, 10))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+35, y+30, 20, 20))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x+40, y+30, 10, 10))
            
        if normal == True:
            screen.fill((0, 0, 0))
            pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(x-2, y-2, 65, 64))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x, y, 60, 60))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+10, y+10, 10, 10))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+40, y+10, 10, 10))
            pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(x+10, y+30, 40, 20))
            pygame.draw.rect(screen, (0, 128, 255), pygame.Rect(x+20, y+30, 20, 10))

        if x > 540:
            x = 540
        if x < 0:
            x = 0
        if y > 540:
            y = 540
        if y < 0:
            y = 0
        
        pygame.display.flip()
        clock.tick(60)

    
