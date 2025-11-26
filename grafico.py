import matplotlib.pyplot as plt
import numpy as np
import fuzzy

def plotar_ponto_intersecao(ax, x_array, y_array, input_val, color, label):
    """
    Calcula e plota: bolinha, texto de altura (y) e linha tracejada horizontal.
    """
    mu = np.interp(input_val, x_array, y_array)
    
    # ativação relevante (>1% de pertinência)
    if mu > 0.01: 
        ax.plot(input_val, mu, 'o', color=color, zorder=5)
        ax.annotate(f'{mu:.2f}', xy=(input_val, mu), xytext=(5, 5), 
                    textcoords='offset points', fontsize=9, color=color, weight='bold')
        ax.hlines(y=mu, xmin=0, xmax=input_val, colors=color, linestyles='dashed', linewidth=1)

def destacar_valor_eixo_x(ax, valor, cor):
    """
    Adiciona o valor numérico exato no eixo X.
    """
    ax.annotate(f'{valor:.1f}', xy=(valor, 0), xytext=(0, -15), 
                textcoords='offset points', ha='center', va='top', 
                fontsize=10, color=cor, weight='bold',
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="gray", alpha=0.9))

def plotar_tudo(in_temp, in_carga, res_fan, curva_agregada, c_s, c_n, c_t):
    """
    Função principal que gera a janela com os 4 gráficos.
    """
    
    fig, axs = plt.subplots(2, 2, figsize=(16, 12))
    
    # definição dos eixos
    ax_temp = axs[0, 0]  # superior esquerdo
    ax_load = axs[0, 1]  # superior direito
    ax_out_base = axs[1, 0] # inferior esquerdo (referência da saída)
    ax_result = axs[1, 1]   # inferior direito (resultado da desfuzzificação)

    # temperatura (sup. esq.)
    ax_temp.plot(fuzzy.x_temperatura, fuzzy.temp_mf, 'b', label='Muito Fria')
    ax_temp.plot(fuzzy.x_temperatura, fuzzy.temp_f, 'g', label='Fria')
    ax_temp.plot(fuzzy.x_temperatura, fuzzy.temp_a, 'r', label='Ambiente')
    ax_temp.plot(fuzzy.x_temperatura, fuzzy.temp_q, 'm', label='Quente')
    ax_temp.plot(fuzzy.x_temperatura, fuzzy.temp_mq, 'k', label='Muito Quente')
    
    ax_temp.axvline(x=in_temp, color='orange', linestyle='--', linewidth=2)
    destacar_valor_eixo_x(ax_temp, in_temp, 'orange')
    
    plotar_ponto_intersecao(ax_temp, fuzzy.x_temperatura, fuzzy.temp_mf, in_temp, 'b', 'MF')
    plotar_ponto_intersecao(ax_temp, fuzzy.x_temperatura, fuzzy.temp_f, in_temp, 'g', 'F')
    plotar_ponto_intersecao(ax_temp, fuzzy.x_temperatura, fuzzy.temp_a, in_temp, 'r', 'A')
    plotar_ponto_intersecao(ax_temp, fuzzy.x_temperatura, fuzzy.temp_q, in_temp, 'm', 'Q')
    plotar_ponto_intersecao(ax_temp, fuzzy.x_temperatura, fuzzy.temp_mq, in_temp, 'k', 'MQ')

    ax_temp.set_title(f'Entrada 1: Temperatura', fontsize=12, pad=10)
    ax_temp.legend(loc='upper right', fontsize='small', framealpha=0.9)
    ax_temp.grid(True, alpha=0.3)

    # carga (sup. dir.)
    ax_load.plot(fuzzy.x_carga, fuzzy.carga_b, 'b', label='Baixa')
    ax_load.plot(fuzzy.x_carga, fuzzy.carga_m, 'g', label='Média')
    ax_load.plot(fuzzy.x_carga, fuzzy.carga_al, 'r', label='Alta')
    
    ax_load.axvline(x=in_carga, color='orange', linestyle='--', linewidth=2)
    destacar_valor_eixo_x(ax_load, in_carga, 'orange')
    
    plotar_ponto_intersecao(ax_load, fuzzy.x_carga, fuzzy.carga_b, in_carga, 'b', 'B')
    plotar_ponto_intersecao(ax_load, fuzzy.x_carga, fuzzy.carga_m, in_carga, 'g', 'M')
    plotar_ponto_intersecao(ax_load, fuzzy.x_carga, fuzzy.carga_al, in_carga, 'r', 'AL')

    ax_load.set_title(f'Entrada 2: Carga', fontsize=12, pad=10)
    ax_load.legend(loc='upper right', fontsize='small', framealpha=0.9)
    ax_load.grid(True, alpha=0.3)

    # velocidade da fan, saída base (inf. esq.)
    ax_out_base.plot(fuzzy.x_fan, fuzzy.fan_s, 'b', linewidth=2, label='Silencioso')
    ax_out_base.plot(fuzzy.x_fan, fuzzy.fan_n, 'g', linewidth=2, label='Normal')
    ax_out_base.plot(fuzzy.x_fan, fuzzy.fan_t, 'r', linewidth=2, label='Turbo')
    
    ax_out_base.set_title('Referência: Conjuntos de Saída Originais', fontsize=12, pad=10)
    ax_out_base.set_xlabel('Velocidade (%)', fontsize=10)
    ax_out_base.legend(loc='upper left', fontsize='small', framealpha=0.9)
    ax_out_base.grid(True, alpha=0.3)

    # velocidade da fan, resultado desfuzzificado (método do centroide) (inf. dir.)
    ax_result.plot(fuzzy.x_fan, fuzzy.fan_s, 'b--', linewidth=0.5, alpha=0.15)
    ax_result.plot(fuzzy.x_fan, fuzzy.fan_n, 'g--', linewidth=0.5, alpha=0.15)
    ax_result.plot(fuzzy.x_fan, fuzzy.fan_t, 'r--', linewidth=0.5, alpha=0.15)

    ax_result.fill_between(fuzzy.x_fan, np.minimum(fuzzy.fan_s, c_s), color='blue', alpha=0.3, label='Silencioso')
    ax_result.fill_between(fuzzy.x_fan, np.minimum(fuzzy.fan_n, c_n), color='green', alpha=0.3, label='Normal')
    ax_result.fill_between(fuzzy.x_fan, np.minimum(fuzzy.fan_t, c_t), color='red', alpha=0.3, label='Turbo')

    # cortes
    if c_s > 0.01:
        ax_result.hlines(c_s, 0, 100, colors='blue', linestyles='dotted', linewidth=1.5)
        ax_result.text(2, c_s + 0.02, f'{c_s:.2f}', color='blue', fontsize=9, weight='bold')
    if c_n > 0.01:
        ax_result.hlines(c_n, 0, 100, colors='green', linestyles='dotted', linewidth=1.5)
        ax_result.text(2, c_n + 0.02, f'{c_n:.2f}', color='green', fontsize=9, weight='bold')
    if c_t > 0.01:
        ax_result.hlines(c_t, 0, 100, colors='red', linestyles='dotted', linewidth=1.5)
        ax_result.text(90, c_t + 0.02, f'{c_t:.2f}', color='red', fontsize=9, weight='bold', ha='right')

    ax_result.plot(fuzzy.x_fan, curva_agregada, color='k', linewidth=1.5, linestyle='-', label='Agregação')
    ax_result.axvline(x=res_fan, color='black', linewidth=3, linestyle='-', label=f'Centroide')
    destacar_valor_eixo_x(ax_result, res_fan, 'black')

    ax_result.set_title('Resultado Final: Cortes e Centroide', fontsize=12, pad=10)
    ax_result.set_xlabel('Velocidade (%)', fontsize=10)
    ax_result.set_ylabel('Pertinência', fontsize=10)
    ax_result.legend(loc='upper right', fontsize='small', framealpha=0.9)
    ax_result.grid(True, alpha=0.3)

    # espaçamento entre os gráficos
    plt.subplots_adjust(hspace=0.4, wspace=0.3)
    
    plt.tight_layout(pad=3.0)
    
    plt.show()