# toolbox

Uma pequena caixa de ferramentas em Python: funções simples e independentes, cada uma em seu próprio arquivo. O objetivo é praticar e consolidar os fundamentos da linguagem (funções, loops, strings e operadores).

## Funções

| Status | Função | Arquivo | O que faz | Exemplo |
|:---:|---|---|---|---|
| ✅ | `soma_ate(n)` | `src/soma.py` | Soma todos os inteiros de 1 até `n`, inclusive | `soma_ate(4)` → `10` |
| ✅ | `obter_paridade(n)` | `src/paridade.py` | Diz se `n` é par ou impar, inclusive para negativos | `obter_paridade(-2)` → `True` |
| ⬜ | `inverter(texto)` | `src/inverter.py` | Devolve o texto de trás para frente, usando loop | `inverter("python")` → `"nohtyp"` |
| ⬜ | `contar_vogais(texto)` | `src/vogais.py` | Conta as vogais, sem diferenciar maiúsculas de minúsculas | `contar_vogais("AEIOU aeiou")` → `10` |
| ⬜ | `dividir(a, b)` | `src/divisao.py` | Devolve o quociente e o resto da divisão inteira | `dividir(-17, 5)` → `(-4, 3)` |

Legenda: ✅ pronta e testada, ⬜ em andamento.

## Estrutura

```
toolbox/
├── README.md
├── .gitignore
└── src/
    ├── soma.py
    ├── paridade.py
    ├── inverter.py
    ├── vogais.py
    └── divisao.py
```

## Como usar

Clone o repositório e teste uma função direto do terminal, na pasta raiz:

```bash
git clone git@github.com:SEU_USUARIO/toolbox.git
cd toolbox
python3 -c "from src.soma import soma_ate; print(soma_ate(4))"
```

Resultado esperado: `10`.

## O que cada função treina

- Definir funções com `def`, parâmetros e `return`
- Padrão do acumulador e operadores como `+=`
- `range` com o limite final exclusivo
- Strings imutáveis: montar uma nova string em vez de alterar a original
- `%` e `//` com números negativos
- Retornar mais de um valor em uma tupla

## Autor

Davi Martins