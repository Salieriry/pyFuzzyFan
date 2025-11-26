import tkinter as tk
from tkinter import ttk, messagebox
import fuzzy
import grafico

def calcular_e_plotar(entry_temp, entry_carga, lbl_res_final, lbl_cortes):
    """
    Callback do botão: Valida, calcula e plota.
    """
    try:
        # input dos valores
        val_temp = entry_temp.get()
        val_carga = entry_carga.get()

        # se os valores não forem preenchidos
        if not val_temp or not val_carga:
            messagebox.showwarning("Aviso", "Por favor, preencha todos os campos.")
            return

        t = float(val_temp)
        c = float(val_carga)
        
        # caso não estejam na faixa esperada
        if not (0 <= t <= 100 and 0 <= c <= 100):
            messagebox.showerror("Erro de Valor", "A Temperatura e a Carga devem estar entre 0 e 100.")
            return
            
        # cálculo fuzzy
        res_fan, curva_agregada, c_s, c_n, c_t = fuzzy.calcular_fuzzy(t, c)
        
        # texto de output da lógica fuzzy
        lbl_res_final.config(text=f"{res_fan:.2f}%", foreground="#0055aa")
        lbl_cortes.config(text=f"Silencioso: {c_s:.2f}  |  Normal: {c_n:.2f}  |  Turbo: {c_t:.2f}")
        
        # abrir o gráfico
        grafico.plotar_tudo(t, c, res_fan, curva_agregada, c_s, c_n, c_t)
        
    except ValueError:
        messagebox.showerror("Erro de Entrada", "Digite apenas números válidos.")

def abrir_interface():
    """
    Função de execução da interface.
    """
    root = tk.Tk()
    root.title("Controlador Fuzzy - Sistema de Resfriamento")
    root.geometry("420x400")
    root.resizable(False, False)

    # estilo e layout
    style = ttk.Style()
    style.theme_use('clam')
    style.configure("TLabel", font=("Segoe UI", 10))
    style.configure("TButton", font=("Segoe UI", 10, "bold"))
    style.configure("Header.TLabel", font=("Segoe UI", 16, "bold"), foreground="#333")

    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill="both", expand=True)

    lbl_title = ttk.Label(main_frame, text="Simulação Fuzzy", style="Header.TLabel")
    lbl_title.pack(pady=(0, 20))

    # inputs
    input_frame = ttk.LabelFrame(main_frame, text="Parâmetros de Entrada", padding="15")
    input_frame.pack(fill="x", pady=5)

    ttk.Label(input_frame, text="Temperatura (0-100 °C):").grid(row=0, column=0, sticky="w", pady=5)
    entry_temp = ttk.Entry(input_frame, width=15)
    entry_temp.grid(row=0, column=1, padx=10, pady=5)
    entry_temp.focus()

    ttk.Label(input_frame, text="Carga do Sistema (0-100 %):").grid(row=1, column=0, sticky="w", pady=5)
    entry_carga = ttk.Entry(input_frame, width=15)
    entry_carga.grid(row=1, column=1, padx=10, pady=5)

    # placeholder do output
    res_frame = ttk.LabelFrame(main_frame, text="Diagnóstico do Controlador", padding="15")
    frame_destaque = ttk.Frame(res_frame)
    lbl_res_final = ttk.Label(frame_destaque, text="---", font=("Segoe UI", 14, "bold"))
    lbl_cortes = ttk.Label(res_frame, text="---", font=("Consolas", 9))

    # botão de execução
    btn_calc = ttk.Button(main_frame, text="CALCULAR E VISUALIZAR", 
                          command=lambda: calcular_e_plotar(entry_temp, entry_carga, lbl_res_final, lbl_cortes))
    btn_calc.pack(pady=20, fill="x", ipady=5)

    # output frame
    res_frame.pack(fill="x", pady=5)
    frame_destaque.pack()
    ttk.Label(frame_destaque, text="Velocidade da Ventoinha:").pack(side="left")
    lbl_res_final.pack(side="left", padx=10)
    ttk.Separator(res_frame, orient="horizontal").pack(fill="x", pady=10)
    ttk.Label(res_frame, text="Níveis de Ativação das Regras:").pack(anchor="center")
    lbl_cortes.pack(anchor="center", pady=5)

    root.mainloop()