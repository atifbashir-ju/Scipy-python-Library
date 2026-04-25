from scipy.optimize import root
import numpy as np  

def eqn(x):
    return x + np.cos(x)  

myroot = root(eqn, 0)
print(myroot.x)

#gives information about root
from scipy.optimize import root
import numpy as np  

def eqn(x):
    return x + np.cos(x)  

myroot = root(eqn, 0)
print(myroot)


#minimizing the fucntion or data:
from scipy.optimize import minimize

def eqn(x):
    return x**2 + 2

mymin = minimize(eqn, 0, method='BFGS')
print(mymin)