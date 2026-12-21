def primo(n):
    divisivel = 0
    indivisivel = 0
    for j in range(1, n + 1):
        if n % j == 0:
            divisivel += 1
        else:
            indivisivel += 1
    

    if divisivel == 2:
        print(True)
    else:
        print(False)


primo(97)