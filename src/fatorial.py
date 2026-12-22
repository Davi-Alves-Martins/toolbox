def fatorial(n):
    fatoriando = 1
    for numero in range(1, n + 1):
            fatoriando *= numero


    return fatoriando
    

print(fatorial(5))