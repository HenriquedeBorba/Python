"""
gerador_de_senha.py
Funções para geração de senhas configuráveis.
"""
import random
from typing import Union

def gerar_senha(resp: Union[int,str], quant: int) -> str:
    """
    Gera uma senha com base na opção de complexidade `resp` e no tamanho `quant`.

    Parâmetros:
        resp: 1, 2, 3 ou 4 (ou string equivalente) - define o conjunto de caracteres:
            1 - letras minúsculas
            2 - letras minúsculas + dígitos
            3 - letras minúsculas + maiúsculas + dígitos
            4 - letras, maiúsculas, dígitos e símbolos
        quant: tamanho da senha (int >= 1)

    Retorna:
        Uma string contendo a senha gerada.

    Levanta:
        ValueError - se `resp` não for válido ou `quant` for menor que 1.
    """
    # validações básicas
    try:
        op = int(resp)
    except Exception:
        raise ValueError("Opção 'resp' inválida. Use 1, 2, 3 ou 4.")
    if quant < 1:
        raise ValueError("Quant deve ser um inteiro maior ou igual a 1.")
    # conjuntos de caracteres
    op1 = "abcdefghijklmnopqrstuvwxyz"
    op2 = "abcdefghijklmnopqrstuvwxyz0123456789"
    op3 = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    op4 = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789,.;:~^´`{}[]!@#%&*()-_=+?/<>"

    options = {1: op1, 2: op2, 3: op3, 4: op4}

    if op not in options:
        raise ValueError("Opção 'resp' inválida. Use 1, 2, 3 ou 4.")

    chars = options[op]

    # Se quant for maior que o conjunto de caracteres e quisermos permitir repetição,
    # usamos random.choices (com reposição). Caso contrário, sample (sem reposição).
    if quant <= len(chars):
        resultado = random.sample(chars, quant)
    else:
        resultado = random.choices(chars, k=quant)

    senha = "".join(resultado)
    return senha

# permite execução direta para demonstração (não roda ao importar)
if __name__ == "__main__":
    print("Exemplo:", gerar_senha(3, 12))
