def contar_vogais(texto):
    vogais = ["a", "e", "i", "o", "u"]
    contador = 0
    for letra in texto:
        for vogal in vogais:
            if letra.lower() == vogal:
                contador = contador + 1
            
    print(f"O seu texto possui {contador} vogais!")


contar_vogais("Ola, mundo!")