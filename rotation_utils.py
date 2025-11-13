import numpy as np
import math

def polar_to_cartesian(r, theta):
    """
    the output is in 3d cartesian
    """
    return np.array([r*math.cos(theta), 
                     r*math.sin(theta),
                     0.0])