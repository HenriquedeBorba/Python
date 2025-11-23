# GeradorSenha

Projeto simples em Python que gera senhas a partir de diferentes níveis de complexidade e tamanho.
A interface gráfica é feita com Tkinter.

## Estrutura do projeto
```
GeradorSenha/
├── src/
│   ├── gerador_de_senha.py
│   └── interface.py
├── tests/
│   └── test_gerador.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Como executar

1. Clone o repositório:
   ```
   git clone <repo-url>
   cd GeradorSenha
   ```

2. (Opcional) crie um ambiente virtual:
   ```
   python -m venv venv
   source venv/bin/activate    # Linux / macOS
   venv\Scripts\activate     # Windows
   ```

3. Instale dependências (apenas para testes):
   ```
   pip install -r requirements.txt
   ```

4. Rode a interface gráfica:
   ```
   python -m src.interface
   ```
   ou
   ```
   python src/interface.py
   ```

5. Rode os testes:
   ```
   pytest
   ```

## O que foi melhorado

- Correções de bugs (evita UnboundLocalError).
- Validação das entradas do usuário.
- Docstrings e comentários explicativos.
- Estrutura de pastas organizada para facilitar manutenção.
- Arquivo `requirements.txt` com dependências para testes.
- `.gitignore`.

## Prints e GIFs
(Adicione aqui prints e GIFs demonstrando a aplicação. Para gerar um GIF de demonstração, você pode usar ferramentas como Peek (Linux), LICEcap (Windows/macOS) ou gravadores de tela. Salve o GIF em `/docs/demo.gif` e insira aqui:)

![Interface de exemplo](docs/screenshot.png)

```

