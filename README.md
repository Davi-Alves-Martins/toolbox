# toolbox

Uma pequena caixa de ferramentas em Python: funções simples e independentes, cada uma em seu próprio arquivo. O objetivo é praticar e consolidar os fundamentos da linguagem (funções, loops, strings e operadores).

## Funções

| Status | Função | Arquivo | O que faz | Exemplo |
|:---:|---|---|---|---|
| ✅ | `soma_ate(n)` | `src/soma.py` | Soma todos os inteiros de 1 até `n`, inclusive | `soma_ate(4)` → `10` |
| ✅ | `obter_paridade(n)` | `src/paridade.py` | Diz se `n` é par ou impar, inclusive para negativos | `obter_paridade(-2)` → `True` |
| ✅ | `inverter(texto)` | `src/inverter.py` | Devolve o texto ou número de trás para frente. | `inverter("python")` → `"nohtyp"` |
| ✅ | `contar_vogais(texto)` | `src/vogais.py` | Conta as vogais, sem diferenciar maiúsculas de minúsculas | `contar_vogais("AEIOU aeiou")` → `10` |
| ✅ | `dividir(a, b)` | `src/divisao.py` | Devolve o quociente e o resto da divisão inteira | `dividir(-17, 5)` → `(-4, 3)` |
| ✅ | `maior_de_tres(a, b, c)` | `src/maior.py` | Devolve o maior dos três números, sem usar max() | `maior_de_tres(1, 5, 3)` → `5` |
| ✅ | `fatorial(n)` | `src/fatorial.py` | Devolve n! (o fatorial de 0 é 1) | `fatorial(5)` → `120` |
| ✅ | `palindromo(texto)` | `src/palindromo.py` | Diz se o texto é igual de trás para frente, ignorando maiúsculas e espaços | `palindromo("Arara")` → `True` |
| ✅ | `primo(n)` | `src/primo.py` | Diz se n é primo (1 e números menores não são) | `primo(97)` → `True` |
| ✅ | `binario(n)` | `src/binario.py` | Converte decimal em binário, devolvendo uma string, sem usar bin() | `binario(10)` → `"1010"` |
| ✅ | `binario(n)` | `src/binario.py` | Converte decimal em binário, devolvendo uma string, sem usar bin() | `binario(10)` → `"1010"` |
| ✅ | `	binario_para_decimal(texto)` | `src/bina_decimal.py` | Converte binário (string) em decimal | `binario_para_decimal("1010")´ → 10` |
| ✅ | `hosts_utilizaveis(prefixo)` | `src/hutilizaeveis.py` | Devolve quantos hosts um prefixo comporta: 2^(32 − prefixo) − 2. Para /31 e /32, devolva 0 |
| ✅ | `cifra_cesar(texto, deslocamento)` | `src/cifra_cesar.py` | Desloca cada letra minúscula pelo alfabeto, e o resto fica igual. Deve funcionar com deslocamento negativo | `cifra_cesar("abc xyz", 3) → "def abc"` |
| ⬜ | `forca_senha(senha)` | `src/force_senha.py` | Dá 1 ponto para cada item: 8+ caracteres, dígito, maiúscula, minúscula e símbolo (caractere que não é letra nem número). 0 a 2 pontos é "fraca", 3 a 4 é "média", 5 é "forte" | `forca_senha("Abcdef1!") → "forte"` |
| ⬜ | `contar_letra(texto, letra)` | `src/contar_letra.py` | Conta quantas vezes a letra aparece, ignorando maiúsculas | `contar_letra("Banana", "a") → 3` |
| Legenda: | ✅ pronta e testada, ⬜ em andamento.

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
git clone git@github.com:Davi-Alves-Martins/toolbox.git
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