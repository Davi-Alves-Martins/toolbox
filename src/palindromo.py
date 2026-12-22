def palindromo(texto):
    invertido = texto.lower()[::-1]
    if texto.lower() == invertido:
        return True
    else:
        return False

print(palindromo("TENET"))
    