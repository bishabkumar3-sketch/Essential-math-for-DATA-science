# from sympy import *
# from sympy.plotting import plot3d

# x = symbols('x')
# f = x**2 + 1
# plot(f)

# Declaring a function with two independent variables in python


from sympy import *
from sympy.plotting import plot3d
x, y = symbols('x y')
f = 2*x + 3*y
plot3d(f)