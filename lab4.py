# this lab is about equation systems solving

epsilon = 1e-3
########### part (a) ###########
def part_a():
    def first():
        return 0.32*x1-0.23*x2+0.41*x3-0.06*x4+0.67
    def second():
        return 0.18*x1+0.12*x2-0.33*x3-0.88
    def third():
        return 0.12*x1+0.32*x2-0.05*x3+0.67*x4-0.18
    def fourth():
        return 0.05*x1-0.11*x2+0.09*x3-0.12*x4+1.44
    x0 = [0.67, 0.88, -0.18, 1.44]
    
    x1 = x0[0]
    x2 = x0[1]
    x3 = x0[2]
    x4 = x0[3]
    
    xn = x0
    max_precision = 1
    cnt = 1
    def mod(x):
        if(x>0):
            return x
        else:
            return -x
    while(not max_precision<epsilon):
        x0 = xn
    
        x1 = x0[0]
        x2 = x0[1]
        x3 = x0[2]
        x4 = x0[3]
    
        xn = [first(),
              second(),
              third(),
              fourth()]
        max_precision = 0
        print("iter ", cnt, ": ", xn)
        cnt+=1
        for i in range(4):
            val = mod(xn[i] - x0[i])
            if(val>max_precision):
                max_precision = val
        print("max precision: ", max_precision)
    print("result: ", xn)
    
    x1 = xn[0]
    x2 = xn[1]
    x3 = xn[2]
    x4 = xn[3]
    print("check:\n -does first() == x1? \n -", (first()-x1)<epsilon)

############## part (b) ###############
def part_b():
    cnt = 0
    def first():
        return   0.2*x0[0] - 0.29*x0[1]   - 0.14*x0[2] + 2.8
    def second():
        return 0.065*x0[1] - 0.04*x0[0]   + 0.25*x0[2] + 0.085
    def third():
        return   0.1*x0[0] + 0.1625*x0[1] + 0.2*x0[2]  + 0.8125
    x0 = [2.8, 0.1, 0.8]
    max_precision = 10
    def mod(x):
        if(x>0):
            return x
        else:
            return -x
    while(not max_precision<epsilon):
        val = first()
        max_precision = mod(val-x0[0])
        x0[0] = val

        val = second()
        precision = mod(val-x0[1])
        if(precision>max_precision):
            max_precision = precision
        x0[1] = val

        val = third()
        precision = mod(val-x0[2])
        if(precision>max_precision):
            max_precision = precision
        x0[2] = val

        cnt +=1
    print("result: ", x0, ", cnt: ", cnt)
    print("check: ", mod(x0[0]-first())<epsilon)


part = 'a'
while(1):
    print("enter the part of lab4 (a/b): ")
    part = input()
    print("\r")
    if(part == 'a' or part == 'b'):
        break
    else:
        print("got strange input: \"", part, "\", try again, ")
        continue
if(part == 'a'):
    part_a()
else:
    part_b()

