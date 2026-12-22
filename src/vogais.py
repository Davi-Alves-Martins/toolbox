def contar_vogais(texto):
    vogais = ["a", "e", "i", "o", "u"]
    contador = 0
    for letra in texto:
        for vogal in vogais:
            if letra.lower() == vogal:
                contador += 1
            
    return contador


print(contar_vogais("Ola, mundo!"))