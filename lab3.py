# this lab is about numerical equations solving

import numpy as np
import matplotlib.pyplot as plt
# ln(x)+x-2=0
def myfunc(x):
    return np.log(x)+x-2

## the following section is only for plot:
#t = np.arange(0,3,0.1)
#y = []
#for x in t:
#    y.append(myfunc(x))
#plt.plot(t, y)
#plt.grid(True)
#plt.show()
#print("the plot shows us that the root is in [1; 2]")
## 
a = 1
b = 2
epsilon = 0.0001

def dividing():
    delta = 0.0001
    a = 1
    b = 2
    c = (b+a)/2
    root = c
    precision = abs(myfunc(root))
    if(abs(myfunc(a))<delta):
        return a
    elif (abs(myfunc(b))<delta):
        return b
    else:
        if(abs(myfunc(c))<delta):
            return c
#
# |----------|-------|-------|------->
#            a       c       b       X
#
    while(precision>delta):
        if(myfunc(b)>0 and myfunc(c)>0 or myfunc(b)<0 and myfunc(c)<0):
            # the root is in [a;c]
            b = c
            c = (b+a)/2
        else:
            # the root is in [c;b]
            a = c
            c = (b+a)/2
        root = c
        precision = abs(myfunc(root))
    return root

def iterational():
    # ln(x)+x-2 = 0
    lmd = -1/2
    x0 = 1.5
    x1 = lmd*np.log(x0)+(lmd+1)*x0-2*lmd
    precision = abs(x1-x0)
    while (not precision<epsilon):
        x0 = x1
        x1 = lmd*np.log(x0)+(lmd+1)*x0-2*lmd
        precision = abs(x0-x1)
    return x1

def newton():
    x0 = 1.5
    x1 = x0-myfunc(x0)/(1/x0+1)
    precision = myfunc(x1)/1.5
    while (not precision<epsilon):
        x0 = x1
        x1 = x0-myfunc(x0)/(1/x0+1)
        precision = abs(myfunc(x1))/1.5
    return x1

def secants():
    x0 = 1.5
    x1 = 1.51
    x2 = x1-(myfunc(x1)*(x1-x0))/(myfunc(x1)-myfunc(x0))
    precision = myfunc(x2)/1.5
    while (not precision<epsilon):
        x0 = x1
        x1 = x2
        x2 = x1-(myfunc(x1)*(x1-x0))/(myfunc(x1)-myfunc(x0))
        precision = myfunc(x2)/1.5
    return x2

def chords():
    x0 = 1.5
    x1 = 1.51
    x2 = x1-myfunc(x1)*(x1-x0)/(myfunc(x1)-myfunc(x0))
    newval = myfunc(x2)
    oldval = myfunc(x0)
    precision = newval/1.5
    while (not precision<epsilon):
        x1 = x2
        x2 = x1-newval*(x1-x0)/(newval-oldval)
        newval = myfunc(x2)
        precision = abs(newval/1.5)
    return x2


print("dividing:     ", dividing())
print("iterational:  ", iterational())
print("newton:       ", newton())
print("secants:      ", secants())
print("chords:       ", chords())
