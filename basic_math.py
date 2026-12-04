from sympy import *
from sympy.plotting import plot3d
from math import log,exp
# Charting a linear function in Python using SymPy
x, y = symbols('x y')
f = 2*x + 1
plot(f)
# Charting an exponential function
f = x**2 + 1
plot(f)


# Summation of elements in Python
pol = [1, 2, 3, 4, 5]
len_x = len(pol)
sum_x = sum(10*pol[i] for i in range(0,len_x))
print(sum_x) 

expr = x**2/x**5
print(expr)

# Using the log function in Python
log_value = log(100, 10) # log base 10 of 100
print(log_value) # prints 2.0

# Using the exp function in Python
p =  100 # principal amount
r = 0.20 # interest rate by year 
t = 2.0  # Time by year
n = 12  # number of cycle

A = p * (1 + r/n)**(n*t) 

print(A)

# Calculating continuous interest in Python

A_continuous = p * exp(r*t)
print(A_continuous) 
