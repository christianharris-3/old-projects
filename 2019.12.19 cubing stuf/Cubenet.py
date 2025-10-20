## Cube Net - drawis a cube net at coordinates x, y
## with a list containing the scramble
## and with scale ratio = 1 to 10

import pygame

class Cubenet:
    def __init__(self, x, y, scramble, ratio):
        self.x = x
        self.y = y
        self.scramble = scramble
        self.ratio = ratio
        self.yellow = [0,0,0,0,0,0,0,0,0]
        self.orange = [1,1,1,1,1,1,1,1,1]
        self.white = [2,2,2,2,2,2,2,2,2]
        self.green = [3,3,3,3,3,3,3,3,3]
        self.blue = [4,4,4,4,4,4,4,4,4]
        self.red = [5,5,5,5,5,5,5,5,5]
        self.cube = [self.yellow, self.orange, self.white, self.green, self.blue, self.red]

        self.yellow = (255,242,0)
        self.orange = (255,127,39)
        self.white = (255,255,255)
        self.green = (0,255,0)
        self.blue = (0,0,255)
        self.red = (255,0,0)

        self.colors = [self.yellow, self.orange, self.white, self.green, self.blue, self.red]

    def r(self, temp):
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("R")
        for i in range(3):
            spot = (i*3) + 2
            spam[3][spot] = temp[0][spot]
            spam[2][spot] = temp[3][spot]
            spam[0][spot] = temp[4][(2-i)*3]
            spam[4][(2-i)*3] = temp[2][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[5][sides[i+2]] = temp[5][sides[i]]
        return spam

    def r2(self, temp):
        return self.r(self.r(temp))

    def r_(self, temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("R'")
        for i in range(3):
            spot = (i*3) + 2
            spam[3][spot] = temp[2][spot]
            spam[2][spot] = temp[4][(2-i)*3]
            spam[0][spot] = temp[3][spot]
            spam[4][(2-i)*3] = temp[0][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[5][sides[i]] = temp[5][sides[i+2]]
        return spam


    def l(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("L")
        for i in range(3):
            spot = (i*3)
            spam[2][spot] = temp[4][(2-i)*3+2]
            spam[3][spot] = temp[2][spot]
            spam[0][spot] = temp[3][spot]
            spam[4][(2-i)*3+2] = temp[0][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[1][sides[i+2]] = temp[1][sides[i]]
        return spam

    def l2(self,temp):
        return self.l(self.l(temp))

    def l_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("L'")
        for i in range(3):
            spot = (i*3)
            spam[4][(2-i)*3+2] = temp[2][spot]
            spam[2][spot] = temp[3][spot]
            spam[3][spot] = temp[0][spot]
            spam[0][spot] = temp[4][(2-i)*3+2]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[1][sides[i]] = temp[1][sides[i+2]]
        return spam

    def u(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("U")
        for i in range(3):
            spot = i
            spam[1][spot] = temp[3][spot]
            spam[4][spot] = temp[1][spot]
            spam[5][spot] = temp[4][spot]
            spam[3][spot] = temp[5][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[2][sides[i+2]] = temp[2][sides[i]]
        return spam

    def u2(self,temp):
        return self.u(self.u(temp))

    def u_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("U'")
        for i in range(3):
            spot = i
            spam[5][spot] = temp[3][spot]
            spam[3][spot] = temp[1][spot]
            spam[1][spot] = temp[4][spot]
            spam[4][spot] = temp[5][spot]

        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[2][sides[i]] = temp[2][sides[i+2]]
        return spam

    def d(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("D")
        for i in range(3):
            spot = i+6
            spam[5][spot] = temp[3][spot]
            spam[3][spot] = temp[1][spot]
            spam[1][spot] = temp[4][spot]
            spam[4][spot] = temp[5][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[0][sides[i+2]] = temp[0][sides[i]]
        return spam

    def d2(self,temp):
        return self.d(self.d(temp))

    def d_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("D'")
        for i in range(3):
            spot = i+6
            spam[1][spot] = temp[3][spot]
            spam[4][spot] = temp[1][spot]
            spam[5][spot] = temp[4][spot]
            spam[3][spot] = temp[5][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[0][sides[i]] = temp[0][sides[i+2]]
        return spam

    def f(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("F")
        for i in range(3):
            spam[5][i*3] = temp[2][i+6]
            spam[1][(i*3)+2] = temp[0][i]
            spam[2][8-i] = temp[1][(i*3)+2]
            spam[0][2-i] = temp[5][i*3]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[3][sides[i+2]] = temp[3][sides[i]]
        return spam

    def f2(self,temp):
        return self.f(self.f(temp))

    def f_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("F'")
        for i in range(3):
            spam[1][(i*3)+2] = temp[2][8-i]
            spam[5][i*3] = temp[0][2-i]
            spam[2][i+6] = temp[5][i*3]
            spam[0][i] = temp[1][(i*3)+2]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[3][sides[i]] = temp[3][sides[i+2]]
        return spam

    def b(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("B")
        for i in range(3):
            spam[5][(i*3)+2] = temp[0][8-i]
            spam[1][i*3] = temp[2][2-i]
            spam[2][i] = temp[5][(i*3)+2]
            spam[0][i+6] = temp[1][i*3]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[4][sides[i+2]] = temp[4][sides[i]]
        return spam

    def b2(self,temp):
        return self.b(self.b(temp))

    def b_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        print("B'")
        for i in range(3):
            spam[1][i*3] = temp[0][i+6]
            spam[5][(i*3)+2] = temp[2][i]
            spam[2][2-i] = temp[1][i*3]
            spam[0][8-i] = temp[5][(i*3)+2]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[4][sides[i]] = temp[4][sides[i+2]]
        return spam

    def printout(self,temp):
        for j in range(6):
            for i in range(3):
                 print(temp[j][(i*3)],temp[j][(i*3)+1],temp[j][(i*3)+2])
            print()

    def draw(self, temp):
        x = self.x
        y = self.y
        ss = self.ratio
        ff = int(ss/10)
        color = (255,255,255)
        pos = [[3,6], [0,3], [3,0], [3,3], [9,3], [6,3]]
        for i in range(6):
            for j in range(3):
                for k in range(3):
                    pygame.draw.rect(screen, self.colors[temp[i][(j*3)+k]], ( x+((ss+ff)*pos[i][0])+((ss+ff)*k), y+((ss+ff)*pos[i][1])+((ss+ff)*j), ss, ss) )
        print("Drawing")
        


screen = pygame.display.set_mode((1000, 700))
pygame.display.set_caption("Timer")
pygame.init()
moves = [0,5,3,13,11,3,10,7,1,9,15,14,2]
net = Cubenet(100, 100, moves, 30)


for i in range(len(net.scramble)):
    if moves[i] == 0: net.cube = net.u(net.cube)
    elif moves[i] == 1: net.cube = net.u_(net.cube)
    elif moves[i] == 2: net.cube = net.u2(net.cube)
    elif moves[i] == 3: net.cube = net.r(net.cube)
    elif moves[i] == 4: net.cube = net.r_(net.cube)
    elif moves[i] == 5: net.cube = net.r2(net.cube)
    elif moves[i] == 6: net.cube = net.l(net.cube)
    elif moves[i] == 7: net.cube = net.l_(net.cube)
    elif moves[i] == 8: net.cube = net.l2(net.cube)
    elif moves[i] == 9: net.cube = net.f(net.cube)
    elif moves[i] == 10: net.cube = net.f_(net.cube)
    elif moves[i] == 11: net.cube = net.f2(net.cube)
    elif moves[i] == 12: net.cube = net.d(net.cube)
    elif moves[i] == 13: net.cube = net.d_(net.cube)
    elif moves[i] == 14: net.cube = net.d2(net.cube)
    elif moves[i] == 15: net.cube = net.b(net.cube)
    elif moves[i] == 16: net.cube = net.b_(net.cube)
    elif moves[i] == 17: net.cube = net.b2(net.cube)
    
#net.printout(net.cube)

net.draw(net.cube)
pygame.display.update()

     
