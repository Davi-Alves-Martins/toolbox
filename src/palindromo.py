def palindromo(texto):
    invertido = texto.lower()[::-1]
    if texto.lower() == invertido:
        print("Esse texto é um palindromo!")
    else:
        print("Esse texto não é um palindromo")

palindromo("TENET")
    