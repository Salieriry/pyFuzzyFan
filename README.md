
# Simulador de Controlador Fuzzy para Sistema de Resfriamento

Este projeto implementa um sistema simulação de controle baseado em **Lógica Fuzzy** para determinar a velocidade ideal de uma ventoinha (fan) com base na **Temperatura** e na **Carga do Sistema**. O software inclui uma interface gráfica para entrada de dados e visualização detalhada dos conjuntos fuzzy e do processo de desfuzzificação.

## Pré-requisitos

Para executar este projeto, você precisará ter instalado em sua máquina:

  * **Python 3.8** ou superior.

## Instalação

1.  Baixe ou clone os arquivos do projeto para uma pasta em seu computador.
2.  Abra o terminal (CMD ou PowerShell) na pasta do projeto.
3.  Instale as bibliotecas necessárias listadas no `requirements.txt` executando o seguinte comando:

<!-- end list -->

```bash
pip install -r requirements.txt
```

> **Nota:** As principais bibliotecas utilizadas são `numpy` (para cálculos matemáticos) e `matplotlib` (para geração dos gráficos). A interface gráfica utiliza `tkinter`, que já vem instalado por padrão na maioria das distribuições Python.

## Como Executar

Após instalar as dependências, execute o arquivo principal pelo terminal:

```bash
python main.py
```

## Como Utilizar

1.  Ao abrir a janela do programa, você verá dois campos de entrada:
      * **Temperatura:** Insira um valor entre **0 e 100** (°C).
      * **Carga do Sistema:** Insira um valor entre **0 e 100** (%).
2.  Clique no botão **CALCULAR E VISUALIZAR**.
3.  O sistema irá:
      * Exibir a velocidade recomendada da ventoinha (em %) na interface.
      * Mostrar os níveis de ativação de cada regra (Silencioso, Normal, Turbo).
      * Abrir uma janela com 4 gráficos detalhando:
          * Pertinência da Temperatura.
          * Pertinência da Carga.
          * Conjuntos de Saída.
          * Resultado final (Área agregada e Centroide).

## Estrutura dos Arquivos

  * `main.py`: Arquivo principal para iniciar o programa.
  * `interface.py`: Gerencia a janela de entrada de dados (GUI).
  * `fuzzy.py`: Contém a lógica matemática, funções de pertinência e regras fuzzy.
  * `grafico.py`: Gera as visualizações gráficas usando Matplotlib.
  * `requirements.txt`: Lista de dependências do projeto.
