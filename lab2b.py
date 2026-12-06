# this lab is about numerical calculating of integrals

points = []
points.append([1.25, 4.82835])
points.append([1.27, 4.84418])
points.append([1.29, 4.85989])
points.append([1.31, 4.87523])
points.append([1.33, 4.86331])
y0 = points[0][1]
y1 = points[1][1]
y2 = points[2][1]
y3 = points[3][1]
y4 = points[4][1]
y = [y0, y1, y2, y3]
x0 = points[0][0]
x1 = points[1][0]
x2 = points[2][0]
x3 = points[3][0]
x4 = points[4][0]
x = [x0, x1, x2, x3]
h = x1-x0

def cotex():
    a = x0
    b = x4
    c0 = 7*(b-a)/90
    c4 = c0
    c1 = 16*(b-a)/45
    c3 = c1
    c2 = 2*(b-a)/15
    return y0*c0+y1*c1+y2*c2+y3*c3+y4*c4

def simpson():
    return h*(y0+y4+4*(y1+y2)+2*y3)/3
def trap():
    I = 0;
    for i in range(4):
        I = I + (points[i][1]+points[i+1][1])*h/2
    return I
print("trap:    ", trap())
print("cotex:   ", cotex())
print("simpson: ", simpson())
