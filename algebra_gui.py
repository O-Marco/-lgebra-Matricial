import tkinter as tk
from tkinter import messagebox
import numpy as np

def somar_matrizes():
    try:
        # Pega os textos das entradas e converte em matrizes
        mat1 = np.array(eval(entry_matriz1.get()))
        mat2 = np.array(eval(entry_matriz2.get()))

        if mat1.shape != mat2.shape:
            raise ValueError("As matrizes devem ter o mesmo tamanho.")

        resultado = mat1 + mat2
        resultado_label.config(text=f"Resultado:\n{resultado}")

    except Exception as e:
        messagebox.showerror("Erro", f"Entrada inválida ou erro de operação:\n{e}")

# Criando a janela
janela = tk.Tk()
janela.title("Álgebra Matricial - Soma")
janela.geometry("400x300")

# Widgets
tk.Label(janela, text="Matriz A (ex: [[1,2],[3,4]])").pack()
entry_matriz1 = tk.Entry(janela, width=40)
entry_matriz1.pack()

tk.Label(janela, text="Matriz B (ex: [[5,6],[7,8]])").pack()
entry_matriz2 = tk.Entry(janela, width=40)
entry_matriz2.pack()

btn_somar = tk.Button(janela, text="Somar Matrizes", command=somar_matrizes)
btn_somar.pack(pady=10)

resultado_label = tk.Label(janela, text="Resultado aparecerá aqui")
resultado_label.pack()

# Rodar a janela
janela.mainloop()
