
#Usar no terminal: python algebra_gui_completo.py

import tkinter as tk
from tkinter import messagebox
import numpy as np

def texto_para_matriz(texto):
    linhas = texto.strip().split("\n")
    matriz = [list(map(float, linha.strip().split())) for linha in linhas if linha.strip()]
    return np.array(matriz)

def realizar_operacao():
    try:
        op = operacao.get()
        A = texto_para_matriz(entry_matriz1.get("1.0", tk.END))
        B_texto = entry_matriz2.get("1.0", tk.END).strip()

        if op in ["Soma", "Subtração", "Multiplicação"]:
            if not B_texto:
                raise ValueError("A Matriz B é necessária para essa operação.")
            B = texto_para_matriz(B_texto)

        if op == "Soma":
            if A.shape != B.shape:
                raise ValueError("As matrizes devem ter o mesmo tamanho.")
            resultado = A + B

        elif op == "Subtração":
            if A.shape != B.shape:
                raise ValueError("As matrizes devem ter o mesmo tamanho.")
            resultado = A - B

        elif op == "Multiplicação":
            if A.shape[1] != B.shape[0]:
                raise ValueError("Colunas de A devem ser iguais às linhas de B.")
            resultado = np.dot(A, B)

        elif op == "Transposta":
            resultado = A.T

        elif op == "Determinante":
            if A.shape[0] != A.shape[1]:
                raise ValueError("A matriz deve ser quadrada.")
            resultado = round(np.linalg.det(A), 2)

        elif op == "Inversa":
            if A.shape[0] != A.shape[1]:
                raise ValueError("A matriz deve ser quadrada.")
            if np.linalg.det(A) == 0:
                raise ValueError("A matriz não possui inversa (determinante = 0).")
            resultado = np.linalg.inv(A)

        resultado_label.config(text=f"Resultado:\n{resultado}")

    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao realizar operação:\n{e}")

# GUI
janela = tk.Tk()
janela.title("Álgebra Matricial - GUI Visual com Texto Simples")
janela.geometry("600x500")

tk.Label(janela, text="Matriz A (use espaço entre números e Enter entre linhas)", font=("Arial", 10, "bold")).pack()
entry_matriz1 = tk.Text(janela, height=4, width=50)
entry_matriz1.pack()

tk.Label(janela, text="Matriz B (se necessário)", font=("Arial", 10, "bold")).pack()
entry_matriz2 = tk.Text(janela, height=4, width=50)
entry_matriz2.pack()

tk.Label(janela, text="Escolha a operação").pack()
operacao = tk.StringVar()
operacao.set("Soma")
opcoes = ["Soma", "Subtração", "Multiplicação", "Transposta", "Determinante", "Inversa"]
menu_operacao = tk.OptionMenu(janela, operacao, *opcoes)
menu_operacao.pack(pady=5)

btn_calcular = tk.Button(janela, text="Calcular", command=realizar_operacao)
btn_calcular.pack(pady=10)

resultado_label = tk.Label(janela, text="Resultado aparecerá aqui", wraplength=560, justify="left")
resultado_label.pack()

# Exemplo de ajuda
exemplo = """
🔹 Exemplo de entrada válida:

Matriz A:
1 2
3 4

Matriz B:
5 6
7 8

(Use apenas espaços entre números e Enter para pular linha)
"""
tk.Label(janela, text=exemplo, justify="left", fg="gray", font=("Arial", 9)).pack()

janela.mainloop()
