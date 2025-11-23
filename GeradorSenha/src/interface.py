"""
interface.py
Interface gráfica simples usando Tkinter para gerar senhas via gerador_de_senha. 
"""
import tkinter as tk
from tkinter import messagebox
from gerador_de_senha import gerar_senha

def criar_interface():
    janela = tk.Tk()
    janela.title("Gerador de Senhas")
    janela.geometry("360x260")

    tk.Label(janela, text="Escolha o Nível de Segurança (1 a 4):").pack(pady=(10,0))
    entrada1 = tk.Entry(janela)
    entrada1.pack()

    tk.Label(janela, text="Digite a quantidade de caracteres:").pack(pady=(10,0))
    entrada2 = tk.Entry(janela)
    entrada2.pack()

    label_resultado = tk.Label(janela, text="", wraplength=320)
    label_resultado.pack(pady=(12,0))

    def _texto():
        # tenta converter e validar a entrada do usuário
        try:
            resp = int(entrada1.get())
            quant = int(entrada2.get())
        except ValueError:
            messagebox.showerror("Erro", "Por favor, digite números válidos para as opções.")
            return
        try:
            senha = gerar_senha(resp, quant)
        except ValueError as e:
            messagebox.showerror("Erro", str(e))
            return
        label_resultado.config(text=f"Sua senha é: {senha}")

    botao = tk.Button(janela, text="Gerar senha", command=_texto)
    botao.pack(pady=(10,0))

    return janela

if __name__ == "__main__":
    app = criar_interface()
    app.mainloop()
