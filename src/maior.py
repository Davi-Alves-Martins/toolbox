def maior_de_tres(a, b, c):
    if a > b and a > c:
        print(f"O maior número é o {a}")
    elif b > a and b > c:
        print(f"O maior número é o {b}")
    elif c > a and c > b:
        print(f"O maior número é o {c}")
    else:
        print("Digite um número")

maior_de_tres(1, 5, 3)