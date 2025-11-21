import numpy as np
import matplotlib as plt

def trimf (x, abc):
    """Função Triangular: a= início, b = pico, c = fim"""
    a, b, c = abc
    
    y = np.zeros_like(x, dtype=float)
    
    mask1 = (x >= a) & (x <= b)    
    y[mask1] = (x[mask1] - a) / (b - a) if b != a else 1
    
    mask2 = (x > b) & (x <= c)
    y[mask2] = (c - x[mask2]) / (c - b) if c != b else 1
    
    return y


    
    


    
