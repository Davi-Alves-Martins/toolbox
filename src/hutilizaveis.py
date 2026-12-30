def hosts_utilizaveis(prefixo):
    bits_sobrando = 32 - prefixo
    hosts = (2 ** bits_sobrando) - 2
    if prefixo == 32:
        hosts = 0
    return hosts

print(hosts_utilizaveis(24))