import numpy as np
import matplotlib.pyplot as plt

point1 = [2]
point2 = [3]
point3 = [4]
points = [point1, point2, point3]

for pnt in points:
    pnt.append(np.log(pnt[0])**(13/4))
    print(pnt)

def lagrange(x, points):
    i = 0
    ret = 0
    for pnt in points:
        ret = ret + pnt[1]*L(x, i, points)
        i +=1
    return ret

def L(x, i, points):
    j = 0
    res = 1
    for pnt in points:
        if(i != j):
            res = res*(x-pnt[0])/(points[i][0]-pnt[0])
        j +=1
    return res

print("lagrange of x = 2.5: ",lagrange(2.5, points))

def myFunc(x):
    return np.log(x)**(13/4)

def fact(n):
    if(n==0):
        return 1
    else:
        return n*fact(n-1)

def maxval (points):
    maxval: float = 0
    for pnt in points:
        val = 2/(pnt[0]**3)
        if(val>maxval):
            maxval = val
        else:
            continue
    return maxval

def precision(x, points, func):
    val = 1
    for pnt in points:
        val = val*(x-pnt[0])
        print("precision val: ", val)
    n = len(points)-1
    return maxval(points)*val/fact(n+1)

print("precision: ", precision(2.5, points, myFunc))

fig, ax = plt.subplots()
ax.plot([points[0][0], points[1][0], points[2][0]], [points[0][1], points[1][1], points[2][1]])
lagrange_points = []
for i in range(5):
    lagrange_points.append([0.5*i+2, lagrange(0.5*i+2, points)])
    print(" i: ", 0.5*i+2)
xes = []
ys = []
for pnt in lagrange_points:
    xes.append(pnt[0])
    ys.append(pnt[1])
ax.plot(xes, ys)
plt.show()
