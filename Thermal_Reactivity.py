import numpy as np

c1 = 1.17302*10**-9
c2 = 1.51361*10**-2
c3 = 7.51886*10**-2
c4 = 4.60643*10**-3
c5 = 1.35000*10**-2
c6 = -1.06750*10**-4
c7 = 1.36600*10**-5
B_G = 34.3827
mc2 = 1124656

def thermal_reactivity(T):
    T = np.asarray(T, dtype=float)
    if np.any(T <0.2) or np.any(T > 100):
        raise ValueError("Out of bounds")
    
    theta = T/(1-(T*(c2+T*(c4+T*c6))/(1+T*(c3+T*(c5+T*c7)))))
    xi = ((B_G**2)/(4*theta))**(1/3)
    
    reactivity = c1*theta*np.sqrt(xi/(mc2*T**3))*np.exp(-3*xi)
    return(reactivity)
