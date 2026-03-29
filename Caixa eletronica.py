#O usuário digita um valor de saque (inteiro, múltiplo de 10)
#e o programa calcula a menor quantidade de cédulas necessárias da de 10 a de 200
# Valide se o valor é positivo, inteiro e múltiplo de 10. Exiba cada cédula usada e a quantidade.


def caixa_eletronica(saque):
    # Validações
    if saque <= 0:
        return "Valor deve ser positivo"
    if saque % 10 != 0:
        return "Valor deve ser múltiplo de 10"

    cedulas = [200, 100, 50, 20, 10]  # ordem decrescente
    resultado = {}

    for cedula in cedulas:
        quantidade = saque // cedula
        if quantidade > 0:
            resultado[cedula] = quantidade
            saque = saque % cedula

    return resultado


# Entrada
valor = int(input("Digite o valor do saque: "))

# Processamento
res = caixa_eletronica(valor)

# Saída
if isinstance(res, str):
    print("Erro:", res)
else:
    print("Cédulas utilizadas:")
    for cedula, qtd in res.items():
        print(f"{qtd} nota(s) de R${cedula}")

