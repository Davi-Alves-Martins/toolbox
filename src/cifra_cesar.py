def cifra_cesar(texto, deslocamento):
    alfabeto = [
        "a", "b", "c", "d", "e", "f", "g", "h",
        "i", "j", "k", "l", "m", "n", "o",
        "p", "q", "r", "s", "t", "u", "v", "w",
        "x", "y", "z"        
    ]

    resultado = ""
    for letra in texto.lower():
        if letra in alfabeto:
            posicao = (alfabeto.index(letra) - deslocamento) % 26
            resultado += alfabeto[posicao]
        else:
            resultado += letra
                    
    return resultado
    

print(cifra_cesar("Davi", -10))