def calculo_de_conversao(real, escolha):
    if escolha == 1:
        return real / 5.15
    elif escolha == 2:
        return real / 5.55
    elif escolha == 3:
        return real / 6.45
    else:
        return "escolha inválida"

dinheiro = float(input("insira um valor em real: "))
escolha = int(input("insira 1 para dolar, 2 para euro e 3 para libra: "))

conclusao = calculo_de_conversao(dinheiro, escolha)

print("O saldo atual é:", conclusao)