import tkinter as tk
import numpy as np

# Função responsável por calcular o determinante da matriz inserida
def calcular_determinante():
    try:
        tamanho = var_tamanho.get() # Obtém se é matriz 2x2 ou 3x3
        elementos = []

        for linha in entradas:
            row = []
            for entrada in linha:
                valor = float(entrada.get()) # Lê valor digitado
                row.append(valor)
            elementos.append(row)

        matriz = np.array(elementos) # Cria matriz com NumPy
        determinante = round(np.linalg.det(matriz), 2) # Calcula determinante

        # Atualiza o texto do label com o resultado
        label_resultado.config(text=f"Determinante: {determinante}")

        # Faz uma análise de risco com base no valor do determinante
        if determinante == 0:
            analise = "⚠️ Alto risco: matriz singular, projeto pode não ser viável."
        elif determinante < 0:
            analise = "🔶 Risco médio: impacto pode ser negativo."
        else:
            analise = "✅ Baixo risco: projeto viável com bom equilíbrio."
        label_analise.config(text=analise)

        # Exibe a matriz no console
        print("Matriz inserida:")
        print(matriz)

        # Mostra o cálculo do determinante no console (exibição didática)
        if tamanho == 2:
            a, b = matriz[0]
            c, d = matriz[1]
            print(f"Cálculo: ({a}*{d}) - ({b}*{c}) = {a*d} - {b*c} = {determinante}")
        elif tamanho == 3:
            a, b, c = matriz[0]
            d, e, f = matriz[1]
            g, h, i = matriz[2]
            calc = (a*e*i + b*f*g + c*d*h) - (c*e*g + b*d*i + a*f*h)
            print(f"Cálculo: ({a}×{e}×{i} + {b}×{f}×{g} + {c}×{d}×{h}) - "
                  f"({c}×{e}×{g} + {b}×{d}×{i} + {a}×{f}×{h}) = {calc} ≈ {determinante}")

    except ValueError:
        # Ignora erros se o usuário não preencher corretamente os campos
        pass

# Função que cria os campos de entrada de acordo com o tamanho da matriz selecionado
def criar_campos():
    # Limpa os campos anteriores (caso usuário mude o tamanho da matriz)
    for widget in frame_matriz.winfo_children():
        widget.destroy()

    global entradas
    tamanho = var_tamanho.get()
    entradas = []

    # Cria os campos de entrada (Entry) em formato de matriz
    for i in range(tamanho):
        linha = []
        for j in range(tamanho):
            entrada = tk.Entry(frame_matriz, width=8, font=("Arial", 14), justify='center')
            entrada.grid(row=i, column=j, padx=10, pady=10)
            linha.append(entrada)
        entradas.append(linha)

# Criação da janela principal
janela = tk.Tk()
janela.title("Análise de Risco - Determinante de Matrizes")
janela.geometry("500x500")

# Variável para armazenar o tamanho da matriz selecionado (2 ou 3)
var_tamanho = tk.IntVar(value=2)

# Texto explicativo
tk.Label(janela, text="Escolha o tamanho da matriz:", font=("Arial", 12)).pack(pady=5)

# Botões de seleção de tamanho da matriz
tk.Radiobutton(janela, text="2x2", variable=var_tamanho, value=2, command=criar_campos).pack()
tk.Radiobutton(janela, text="3x3", variable=var_tamanho, value=3, command=criar_campos).pack()

# Frame que vai conter os campos de entrada da matriz
frame_matriz = tk.Frame(janela)
frame_matriz.pack(pady=20)

# Botão para calcular o determinante
btn_calcular = tk.Button(janela, text="Calcular Determinante", font=("Arial", 12), command=calcular_determinante)
btn_calcular.pack(pady=10)

# Label que mostra o valor do determinante
label_resultado = tk.Label(janela, text="", font=("Arial", 14, "bold"))
label_resultado.pack()

# Label que mostra a análise de risco baseada no determinante
label_analise = tk.Label(janela, text="", font=("Arial", 12), wraplength=400, justify="center")
label_analise.pack(pady=10)

# Cria os campos de entrada padrão ao iniciar (matriz 2x2)
criar_campos()

# Inicia o loop principal da interface
janela.mainloop()
