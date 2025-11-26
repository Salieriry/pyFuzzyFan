import numpy as np

def trimf (x, abc):
    """Função Triangular: a= início, b = pico, c = fim"""
    a, b, c = abc
    
    y = np.zeros_like(x, dtype=float)
    
    # parte crescente
    mask1 = (x >= a) & (x <= b)   
    y[mask1] = (x[mask1] - a) / (b - a) if b != a else 1 # equação (x-a)/(b-a)
    
    # parte decrescente
    mask2 = (x > b) & (x <= c)
    y[mask2] = (c - x[mask2]) / (c - b) if c != b else 1 # equação (c-x)/(c-b)
    
    return y

def tramf (x, abcd):
    """Função Trapezoidal: a= início, b = início do topo, c = fim do topo, d = fim"""
    a, b, c, d = abcd
    
    y = np.zeros_like(x, dtype=float)
    
    # parte crescente
    mask1 = (x >= a) & (x <= b) 
    y[mask1] = (x[mask1] - a) / (b - a) if a != b else 1 # equação (x-a)/(b-a)
    
    # parte do topo
    mask2 = (x > b) & (x <= c) 
    y[mask2] = 1.0
    
    # parte decrescente
    mask3 = (x > c) & (x < d)
    y[mask3] = (d - x[mask3]) / (d - c) if d != c else 1 # equação (d-x)/(d-c)
    
    return y

x_temperatura = np.arange(0, 100.1, 0.1)
x_carga = np.arange(0, 100.1, 0.1)
x_fan = np.arange(0, 100.1, 0.1)

# variáveis da linguagem
temp_mf = tramf (x_temperatura, [0, 0, 25, 40]) # muito frio (MF)
temp_f = trimf (x_temperatura, [25, 40, 55]) # frio (F)
temp_a = trimf (x_temperatura, [45, 60, 75]) # ambiente (A)
temp_q = trimf (x_temperatura, [65, 77.5, 90]) # quente (Q)
temp_mq = tramf (x_temperatura, [85, 90, 100, 100]) # muito quente (MQ)

carga_b = tramf(x_carga, [0, 0, 30, 50]) # baixa (B)
carga_m = trimf(x_carga, [30, 50, 70]) # média (M)
carga_al = tramf(x_carga, [50, 70, 100, 100]) # alta (AL)

fan_s = tramf(x_fan, [0, 0, 40, 70]) # silencioso (S)
fan_n = trimf(x_fan, [40, 70, 100]) # normal (N)
fan_t = tramf(x_fan, [70, 100, 100, 100]) # turbo (T)

def calcular_fuzzy(in_temp, in_load):
    
    # níveis de pertinência das entradas
    t_level_mf = np.interp(in_temp, x_temperatura, temp_mf)
    t_level_f = np.interp(in_temp, x_temperatura, temp_f)
    t_level_a = np.interp(in_temp, x_temperatura, temp_a)
    t_level_q = np.interp(in_temp, x_temperatura, temp_q)
    t_level_mq = np.interp(in_temp, x_temperatura, temp_mq)
    
    c_level_b = np.interp(in_load, x_carga, carga_b)
    c_level_m = np.interp(in_load, x_carga, carga_m)
    c_level_al = np.interp(in_load, x_carga, carga_al)
    
    # regras de inferência
    ativacoes_s = []
    ativacoes_n = []
    ativacoes_t = []
    
    # silencioso
    # MF e B, MF e M, MF e AL, F e B, F e M 
    ativacoes_s.append(np.minimum(t_level_mf, c_level_b))
    ativacoes_s.append(np.minimum(t_level_mf, c_level_m))
    ativacoes_s.append(np.minimum(t_level_f, c_level_b))
    ativacoes_s.append(np.minimum(t_level_f, c_level_m))
    ativacoes_s.append(np.minimum(t_level_a, c_level_b))
    
    # normal
    # MF e AL, F e AL, A e M, A e AL, Q e B
    ativacoes_n.append(np.minimum(t_level_mf, c_level_al))
    ativacoes_n.append(np.minimum(t_level_f, c_level_al))
    ativacoes_n.append(np.minimum(t_level_a, c_level_m))
    ativacoes_n.append(np.minimum(t_level_a, c_level_al))
    ativacoes_n.append(np.minimum(t_level_q, c_level_b))
    
    # turbo
    # Q e M, Q e AL, MQ e B, MQ e M, MQ e AL
    ativacoes_t.append(np.minimum(t_level_q, c_level_m))
    ativacoes_t.append(np.minimum(t_level_q, c_level_al))
    ativacoes_t.append(np.minimum(t_level_mq, c_level_b))
    ativacoes_t.append(np.minimum(t_level_mq, c_level_m))
    ativacoes_t.append(np.minimum(t_level_mq, c_level_al))
    
    # agregação e defuzzificação
    corte_s = np.max(ativacoes_s) if ativacoes_s else 0
    corte_n = np.max(ativacoes_n) if ativacoes_n else 0
    corte_t = np.max(ativacoes_t) if ativacoes_t else 0
    
    fan_s_ativado = np.minimum(fan_s, corte_s)
    fan_n_ativado = np.minimum(fan_n, corte_n)
    fan_t_ativado = np.minimum(fan_t, corte_t)
    
    agregacao = np.maximum(fan_s_ativado, np.maximum(fan_n_ativado, fan_t_ativado))
    
    # centro de gravidade
    numerador = np.sum(x_fan*agregacao)
    denominador = np.sum(agregacao)
    
    # evitar divisão por zero
    if denominador == 0:
        resultado = 0
    else:
        resultado = numerador/denominador
        
    return resultado, agregacao, corte_s, corte_n, corte_t
    
    
    
    
    


    
