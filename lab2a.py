import numpy as np
import matplotlib.pyplot as plt
points = []
#points.append([1.25, 4.82835])
#points.append([1.27, 4.84418])
#points.append([1.29, 4.85989])
#points.append([1.31, 4.87523])
#points.append([1.33, 4.86331])

#points.append([0.441, 2.76058])
#points.append([0.445, 2.78612])
#points.append([0.449, 2.91190])
#points.append([0.453, 3.39502])
#points.append([0.457, 3.86226])
for i in range(4):
    val = 2+i
    points.append([val, val**2])
y0 = points[0][1]
y1 = points[1][1]
y2 = points[2][1]
y3 = points[3][1]

y = [y0, y1, y2, y3]

x0 = points[0][0]
x1 = points[1][0]
x2 = points[2][0]
x3 = points[3][0]

x = [x0, x1, x2, x3]

h = x1-x0
print("h = ", h)

def fstDerivative0(points):
    return (-11*y0 + 18*y1 - 9*y2 + 2*y3)/(6*h)
def fstDerivative1(points):
    return (-2*y0 - 3*y1 + 6*y2 - y3)/(6*h)
def fstDerivative2(points):
    return (y0 - 6*y1 + 3*y2 + 2*y3)/(6*h)
def fstDerivative3(points):
    return (-2*y0 + 9*y1 - 18*y2 + 11*y3)/(6*h)

def sndDerivative0(points):
    return (2*y0 - 5*y1 + 4*y2 -y3)/h**2
def sndDerivative1(poinst):
    return (y0 - 2*y1 + y2)/h**2
def sndDerivative2(poinst):
    return (y1 - 2*y2 + y3)/h**2
def sndDerivative3(poinst):
    return (-y0 + 4*y1 - 5*y2 + 2*y3)/h**2
fstDers = [fstDerivative0(points), fstDerivative1(points), fstDerivative2(points), fstDerivative3(points)]
sndDers = [sndDerivative0(points), sndDerivative1(points), sndDerivative2(points), sndDerivative3(points)]

for i in range(4):
    print("1st derivative: ", fstDers[i], "2nd derivative: ", sndDers[i])

fig, ax = plt.subplots()
ax.plot(x, y)
ax.plot(x, fstDers)
ax.plot(x, sndDers)
plt.show()
