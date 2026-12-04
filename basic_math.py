from sympy import *
from sympy.plotting import plot3d
from math import log,exp

x, y = symbols('x y')
f = x**2 + 1
plot(f)


# Summation of elements in Python
pol = [1, 2, 3, 4, 5]
len_x = len(pol)
sum_x = sum(10*pol[i] for i in range(0,len_x))
print(sum_x) 

expr = x**2/x**5
print(expr)


f = 2*x**3 + 3*y**3
# Calculate the partial derivatives for x and y
dx_f = diff(f, x)
dy_f = diff(f, y)
print(dx_f) # prints 6*x**2
print(dy_f) # prints 9*y**2
# plot the function
# plot3d(f)

# Using the log function in Python

log_value = log(100, 10) # log base 10 of 100
print(log_value) # prints 2.0

# Using the exp function in Python
p = 100
r = 0.20
t = 2.0
n = 12

A = p * (1 + r/n)**(n*t)

print(A)

# Calculating continuous interest in Python

A_continuous = p * exp(r*t)
print(A_continuous)
