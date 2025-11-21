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

def tramf (x, abcd):
    a, b, c, d = abcd
    
    y = np.zeros_like(x, dtype=float)
    
    mask1 = (x >= a) & (x <= b)
    y[mask1] = (x[mask1] - a) / b - a if a != b else 1
    
    mask2 = (x > b) & (x <= c)
    y[mask2] = 1.0
    
    mask3 = (x > c) & (x < d)
    y[mask3] = (d - x[mask3]) / d - c if d != c else 1
    
    return y

x_temperatura = np.arange(0, 100.1, 0.1)
x_carga = np.arange(0, 100.1, 0.1)
x_fan = np.arange(0, 100.1, 0.1)

# variáveis da linguagem
temp_mf = tramf (x_temperatura, [0, 0, 25, 40])
temp_f = trimf (x_temperatura, [25, 40, 55])
temp_a = trimf (x_temperatura, [45, 60, 75])
temp_q = trimf (x_temperatura, [65, 77.5, 90])
temp_mq = tramf (x_temperatura, [85, 90, 100, 100])

carga_b = tramf(x_carga, [0, 0, 30, 50])
carga_m = trimf(x_carga, [30, 50, 70])
carga_al = tramf(x_carga, [50, 70, 100, 100])

fan_s = tramf(x_carga, [0, 0, 40, 70])
fan_n = trimf(x_fan, [40, 70, 100])
fan_t = tramf(x_fan, [70, 100, 100, 100])
    
    
    
    


    
