# this lab is about numerical equations solving

import numpy as np
import matplotlib.pyplot as plt

epsilon = 1e-4
lmd = -0.49 # constant for iterational method
# ln(x)+x-2=0
def myfunc(x):
    return np.log(x)+x-2
def myIterFunc(x):
    return lmd*np.log(x) + (lmd+1)*x - 2*lmd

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

def dividing():
    a = 1
    b = 2
    c = (b+a)/2
    root = c
    precision = abs(b-a)/2
#
# |----------|-------|-------|------->
#            a       c       b       X
#
    while(not precision<epsilon):
        if(myfunc(root) == 0):
            return root
        if(myfunc(c)>0):
            if(myfunc(a)<0):
                # the root is in [a;c]
                b = c
                c = (b+a)/2
            else:
                # the root is in [c;b]
                a = c
                c = (b+a)/2
        else:
            if(myfunc(a)>0):
                # the root is in [a;c]
                b = c
                c = (b+a)/2
            else:
                # the root is in [c;b]
                a = c
                c = (b+a)/2
        root = c
        precision = abs(b-a)/2
    return root

def iterational():
    # ln(x)+x-2 = 0
    q = 2*lmd + 1
    fac = q*(1-q);
    x0 = 1.5
    x1 = myIterFunc(x0)
    precision = fac*abs(x1-x0)
    while (not precision<epsilon):
        x0 = x1
        x1 = myIterFunc(x0)
        precision = fac*abs(x0-x1)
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
