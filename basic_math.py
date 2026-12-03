from sympy import *
from sympy.plotting import plot3d
from math import log

x, y = symbols('x y')
f = x**2 + 1
plot(f)

# Declaring a function with two independent variables in python

f = 2*x + 3*y
plot3d(f)

# Summation of elements in Python
# x = [1, 2, 3, 4, 5]
# len_x = len(x)
# sum_x = sum(10*x[i] for i in range(0,len_x))
# print(sum_x) 

expr = x**2/x**5
print(expr)


f = 2*x**3 + 3*y**3
# Calculate the partial derivatives for x and y
dx_f = diff(f, x)
dy_f = diff(f, y)
print(dx_f) # prints 6*x**2
print(dy_f) # prints 9*y**2
# plot the function
plot3d(f)

# Using the log function in Python

log_value = log(100, 10) # log base 10 of 100
print(log_value) # prints 2.0