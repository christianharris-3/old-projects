while 1:
    import random,time
    ti = time.time()
    listt,count = [random.randint(0,600) for i in range(1,800)],0
    while count<len(listt)-1:
        while count<len(listt)-1 and listt[count]>listt[count+1]:
            del listt[count+1]
        count+=1
    print('my code',time.time()-ti)
    #draw((0,200,0),listt)
    #print(time.time()-ti)

    import random, time
    started = time.time()
    lst, a = [random.randint(0,800) for x in range(800)], 0
    while a+1 < len(lst): 
        if (lst[a] > lst[a+1]): (lst.pop(a+1))
        else:a += 1
        
        if a+1 == len(lst):
            print('chris b bad code',time.time()-started)
    
