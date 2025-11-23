import sys
import os
# ajusta o path para importar modulo src
repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
sys.path.insert(0, os.path.join(repo_root, "src"))

from gerador_de_senha import gerar_senha
import pytest

def test_tamanho_e_chars():
    s = gerar_senha(1, 5)
    assert len(s) == 5
    assert s.islower()

def test_maiusculas_digitos():
    s = gerar_senha(3, 10)
    assert len(s) == 10
    # deve conter ao menos um dígito ou letra maiúscula em execuções repetidas (probabilístico)
    assert any(ch.isdigit() for ch in s) or any(ch.isupper() for ch in s)

def test_quant_maior_conjunto():
    # quant maior que conjunto mínimo deve funcionar (reposição)
    s = gerar_senha(1, 30)
    assert len(s) == 30

def test_invalid_resp():
    import pytest
    with pytest.raises(ValueError):
        gerar_senha(9, 5)

def test_invalid_quant():
    import pytest
    with pytest.raises(ValueError):
        gerar_senha(1, 0)
