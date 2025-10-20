import os
def get_new_num():
    n=1
    while True:
        try:
            with open(f'{os.getcwd()}\\Data\\{n}.txt','r') as t:
                pass
        except:
            return n
        n+=1

def add_data(data):
    n = get_new_num()
    with open(f'{os.getcwd()}\\Data\\{n}.txt.','w') as d:
        d.write(f'{data[0]}:{data[1]}')

def read_data(n):
    with open(f'{os.getcwd()}\\Data\\{n}.txt','r') as f:
        vals = f.read()
    return vals

def get_data():
    vals = []
    for x in range(1,get_new_num()):
        vals.append(read_data(x))
    return vals

if __name__ == '__main__':
    for x in range(10):
        add_data(['584','charris','10'])
    print(get_data())
