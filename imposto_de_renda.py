#um programa que caucula o inposto de renda mensal
#deve pedir: salário bruto mensal 
#numero de denpendendentes, se paga pensão (valor dela)
# Se o funcionário tem 65+ anos, desconte mais R$ 1.903.98 de isenção extra. O resultado é a base de cálculo do IR.
def tabela_INSS(renda):
    if renda <= 1518.0:
        return renda * 0.075
    elif renda <= 2793.88:
        return renda * 0.09
    elif renda <= 4190.83:
        return renda * 0.12
    else:
        return renda * 0.14


def tabela_IR(salario):
    if salario <= 2259.20:
        return 0  # melhor que "isento"
    elif salario <= 2826.65:
        return salario * 0.075
    elif salario <= 3751.05:
        return salario * 0.15
    elif salario <= 4664.68:
        return salario * 0.225
    else:
        return salario * 0.275




salario = float(input("Salário mensal: "))
input("Quantos dependentes: ")
idoso=input("idoso: ")

# calcula INSS
inss = tabela_INSS(salario)

# salário após INSS (base do IR)
base = salario - inss
if idoso == "sim":
    base - 1903.98
if base <0: 
    base =0

# calcula IR
ir = tabela_IR(base)

# salário líquido
liquido = salario - inss - ir

print(f"INSS: R$ {inss:.2f}")
print(f"Base: R$ {base:.2f}")
print(f"IR: R$ {ir:.2f}")
print(f"Salário líquido: R$ {liquido:.2f}")






    