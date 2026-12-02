from sympy import *
from sympy.plotting import plot3d

# x = symbols('x')
# f = x**2 + 1
# plot(f)

# Declaring a function with two independent variables in python


# x, y = symbols('x y')
# f = 2*x + 3*y
# plot3d(f)

# summation
x = [1, 2, 3, 4, 5]
len_x = len(x)
sum_x = sum(10*x[i] for i in range(0,len_x))
print(sum_x)