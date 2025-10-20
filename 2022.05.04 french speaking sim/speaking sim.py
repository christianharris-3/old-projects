import pygame,random 
pygame.init()
screen = pygame.display.set_mode((800,800))
done = False
screen_size = 20
clock = pygame.time.Clock()

questions = [[["Ou vas-tu en vacances, d’habitude"],["A ton avis quelle sera la plus grande menace pour la planète dans l’avenir? pourquoi?"],["Ou habites-tu?","Qu’est-ce qu’il y a dans ta région?","Quels sont les avantages et les inconvénients de ta région?","Qu’est-ce que tu as fait récemment dans ta ville?","Qu’est-ce que tu aimerais changer dans ta ville? Pourquoi?"]],
             [["Qu’est-ce que tu pendant ton temps libre?"],["Quel est ton repas préfère?"],["Quelle est ta personnalité?","Décris ton amie.","As-tu des projet ce week-end avec ton meilleur ami?","Parle-moi de ta famille.","Tu t’entends bien avec ta famille? pourquoi?","Est-ce que tu es sortie récemment avec ta famille/tes amis?","Comment étais-tu quand tu étais plus jeune?","Qui est ton modelé?"]],
             [["Qu’est-ce que tes parents font comme travail?"],["Fais-moi une description de ton collège.","Quelle est ton prof et ta matière préférée? pourquoi?","Tu voudrais étudier quelles matières l’année prochaine?","Parle-moi dû une journée type au collège.","Parle-moi du règlement de ton collège","Tu fais partie d’un club au collège ? pourquoi?"]]]

replies = [[["Je déteste les vacances, je préfère rester dans ma ville parce que c’est familier."],
            ["Selon moi, il y a beaucoup de menaces pour la planète. Par Example, dans ma ville, il y a beaucoup de sans-abri et ma ville est importante pour moi."],
            ["J’habite à Heswall, dans le Wirral, dans le nord-ouest de l’Angleterre. J’aime Heswell parce il y a au ciné et un parc.",
             "Dans ma région Il y a aux grandes plages. J’aime ma plage, c’est ludique et assez relaxant. Cependant, il n’y a pas de piscine. Je voudrais une piscine.",
             "J’adore ma région parce est très près de Liverpool et chester. Cependant je déteste la pluie parce c’est froid.","Le weekend dernier, je suis aller au centre commercial, c’était amusant parce que j’ai mangé au gâteau.",
             "Il n’y a pas de gare. Je déteste ça parce j’aime les trains. Aussi je voudrais une piscine."]],
           
             [["Je passe mon temps libre avec ma famille et mes amis, je pense que mes amis sont assez gentils. J’aime penser que j'ai une personnalité amusante."],
              ["Je ne fais pas attention à ma repas parce que j'aime plus mes amis. J'aime aussi manger avec ma famille parce qu'ils sont vraiment amusants."],
              ["Personnellement, je pense que je suis agréable, mais très impatient. Mes amis, dirais que ludique.",
              "Mon meilleur ami s'appelle John. Il est assez grand avec les cheveux bruns, selon moi il est très chouette, nous sommes inséparables.",
              "Oui, nous allons faire une balade à vélo. Selon moi que ce sera bien. Il y aura quatre personnes.",
              "Dans ma famille, il y a quatre personnes. J’ai une sœur qui est ennuyeux mon mère et père est très ludique.",
              "Je m’entends très bien avec mes parents parce ils sont très gentils je ne m’entends pas bien avec ma sœur, elle est affreuse.",
              "Oui, c’était mon anniversaire le weekend dernier, je suis allé dans un restaurant, c’était très bon.",
              "Quand j’étais plus jeune j’étais assez calme, je pense que j’étais amusant. Je l’adorais.",
                                                                                                                                                                                                                                                                                                                      "Mon modelé est mon père, selon moi il est motivé et fait de l’exercice. Il est généal."]],
             [["Mes deux parents travaillent comme enseignants. Ma mère fait des maths et mon père fait des sciences. J’aime l'école parce qu'apprendre est amusant et j'aime tous mes professeurs."],
              ["Mon college s’appelle Wirral grammar school. J'adore mon collège parce j’adore les matières. Cependant, je déteste l’anglais car il assez ennuyeux.",
               "Mon prof préfère est mon prof de maths parce il est très amusant. Je pense que ma matière préfère est la physique car je suis fort en physique.",
               "L’année prochaine je vais étudier les maths, la physique et l’informatique. j'aimerais faire de l'informatique à l'avenir si j'ai de bonnes notes",
               "Normalement, je vais à l'école à neuf heures, il y a cinq leçons dans la journée. Nous mangeons déjeune à une heures. Après l'école, je rentre à la maison et fais devoirs.",
               "Mon scolaire est assez stricte,Je pense qu'il y a beaucoup de règles ennuyeuses cependant selon moi, le règlement sur l’uniforme est très bien.",
                "Oui ! régulièrement, je vais a club d’échecs et le club de Rubik’s cube. Jaime club d’échecs parce est très intéressante. J’adore faire des Rubik’s cube car que c’est difficile."]]]


def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    return [TextSurf, TextRect]

def display(x,y,w,text,col,size,screen):
    writing = []
    textsplit = text.split()
    d = False
    line = 0
    while not d:
        lenn = 0
        word = 1
        while True:
            ntext = ""
            for a in range(word):
                ntext = ntext+" "+textsplit[a]
            temptext = write(x,y+line,ntext,col,size,screen)
            lenn = temptext[1].width
            word+=1
            if lenn>w:
                word-=1
                break
            if word > len(textsplit):
                d = True
                break
        ntext = ""
        for a in range(word-1):
                ntext = ntext+" "+textsplit[a]
        writing.append(write(x,y+line,ntext,col,size,screen))
        textsplit = textsplit[(word-1):]
        line+=size
    for a in writing:
        screen.blit(a[0],a[1])


def que_gen(questions,replies):
    asking = []
    ran = random.randint(0,2)
    if ran != 2: asking.append([questions[0][ran][0],replies[0][ran][0].split()])
    for a in range(len(questions[0][2])):
        asking.append([questions[0][2][a],replies[0][2][a].split()])
    
    rand = random.randint(1,2)
    rand = 1
    if rand == 2:
        ran = random.randint(0,1)
        if ran != 1: asking.append([questions[rand][ran][0],replies[rand][ran][0].split()])
        ran = 1
    else:
        ran = random.randint(0,2)
        if ran != 2: asking.append([questions[rand][ran][0],replies[rand][ran][0].split()])
        ran = 2
    for a in range(len(questions[rand][ran])):
        asking.append([questions[rand][ran][a],replies[rand][ran][a].split()])
    return asking

asking = que_gen(questions,replies)
point = 0
button_d = False
answers = 0
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            point+=1
            answers = 0
            if point>len(asking):
                screen.fill((210,208,185))
                display(400,50,800,"Done",(200,100,40),40,screen)
                pygame.display.flip()
                done = True
    screen.fill((210,208,185))
    display(400,50,800,asking[point][0],(200,100,40),60,screen)
    if answers>0:
        answerp = ""
        for a in range(answers):
            answerp = answerp+" "+asking[point][1][a]
        display(400,300,800,answerp,(150,100,200),60,screen)
    
    mx = pygame.mouse.get_pos()
    if mx[0]>300 and mx[0]<500 and mx[1]>680 and mx[1]<780:
        pygame.draw.rect(screen,(200,200,50),pygame.Rect(300,680,200,100))
        pre = pygame.mouse.get_pressed()
        if (pre[0] and not button_d) or pre[2]:
            button_d = True
            if answers != len(asking[point][1]):
                answers+=1
        elif not pre[0]:
            button_d = False
    else:
        pygame.draw.rect(screen,(150,150,50),pygame.Rect(300,680,200,100))
    pygame.draw.rect(screen,(150,100,50),pygame.Rect(300,680,200,100),5)
    temp = write(400,735,'REVEAL',(100,100,50),60,screen)
    screen.blit(temp[0],temp[1])
    pygame.display.flip()
    clock.tick(60)
