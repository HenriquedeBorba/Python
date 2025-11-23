import random

def gerar_senha(Resp, Quant):
    resultado = ''
    op1= "abcdefghijklmnopqrstuvwxyz"
    op2= "abcdefghijklmnopqrstuvwxyz1234567890"
    op3= "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    op4= ("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890,.;:~^´`{}[]")
    if Resp == 1 or Resp == "1":
        resultado = random.sample(op1, Quant) # sorteia 3 caracteres diferentes
    elif Resp == 2:
        resultado = random.sample(op2, Quant)
    elif Resp == 3:
        resultado = random.sample(op3, Quant)
    elif Resp == 4:
        resultado = random.sample(op4, Quant)
    else:
        print("Valor inválido")
    senha = "".join(resultado)

    return senha

gerar_senha(2, 20)