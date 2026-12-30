def cifra_cesar(texto, deslocamento):
    alfabeto = [
        "a", "b", "c", "d", "e", "f", "g", "h",
        "i", "j", "k", "l", "m", "n", "o",
        "p", "q", "r", "s", "t", "u", "v", "w",
        "x", "y", "z"        
    ]

    resultado = ""
    for letra in texto:
        for alfa in alfabeto:
            if letra.lower() == alfa:
                la = alfabeto.index(alfa) - deslocamento
                resultado += alfabeto[la]
                    

    return resultado
    

print(cifra_cesar("davi", 10))