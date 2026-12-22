def dividir(a, b):
    quociente = a // b
    resto = a % b
    resultado = quociente, resto
    return resultado
    

print(dividir(-17, 5))