def binario_para_decimal(binario):
    lista_binaria = []
    lista_valor = []
    for n in binario:
        n = int(n)
        lista_binaria.append(n)
    potencia = len(lista_binaria) - 1

    while potencia >= 0:
        valor = 2 ** potencia
        lista_valor.append(valor)
        potencia = potencia - 1

        if potencia < 0:
            break
    
    lista_resultado = []
    while len(lista_valor) == len(lista_binaria):
        resultado = [a * b for a, b in zip(lista_binaria, lista_valor)]
        lista_resultado = resultado
        break

    decimal = 0
    for numero in lista_resultado:
        decimal = decimal + numero
        

    print(decimal)

binario_para_decimal("101111")