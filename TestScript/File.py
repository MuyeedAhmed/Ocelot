import random



def func1(s, k,
          m=0):
    a = [[2,3, 4,1], [1, 2, 3, 4]]
    col, row = 4, 8
    arr = [[0]*8]*4 
    b = random.randint(1, 10)

        
    for _ in range(10):
        a = [[j*5 for j in i] for i in a]
        
        arr = [[j+2 for j in i] for i in arr]
        
        print(a)
        print(arr)
    return b


print(func1(8, 9))


