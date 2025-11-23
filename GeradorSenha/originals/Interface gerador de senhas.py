import tkinter as tk
from gerador_de_senha import gerar_senha
janela = tk.Tk()
janela.geometry("300x300")


def _texto():
    resp = int(entrada1.get())
    quant = int(entrada2.get())
    senha = gerar_senha(resp, quant)
    label_resultado.config(text=f"Sua senha é: {senha}")

texto = tk.Label(janela, text="Escolha o Nivel de Segurança da sua senha")
texto.pack()

entrada1 = tk.Entry(janela)
entrada1.pack()

texto = tk.Label(janela, text="Escolha os digitos da sua senha")
texto.pack()

entrada2 = tk.Entry(janela)
entrada2.pack()

label_resultado = tk.Label(janela, text="")
label_resultado.pack()

botao = tk.Button(janela, text="Mostrar", command=_texto)
botao.pack()

janela.mainloop()