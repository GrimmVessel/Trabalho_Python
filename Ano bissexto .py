#Crie um programa que peça uma data 
#verifique: se o ano é bissexto, se o mês é válido (1-12), se o dia é válido para aquele mês 
#deixe-a formatada, se for invalido exiba o motivo.
def eh_bissexto(ano):
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)

def dias_no_mes(mes, ano):
    if mes in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif mes in [4, 6, 9, 11]:
        return 30
    elif mes == 2:
        return 29 if eh_bissexto(ano) else 28
    else:
        return 0


dia = int(input("Digite o dia: "))
mes = int(input("Digite o mês: "))
ano = int(input("Digite o ano: "))


if mes < 1 or mes > 12:
    print("Erro: mês inválido.")
else:
    max_dias = dias_no_mes(mes, ano)
    
    if dia < 1 or dia > max_dias:
        print(f"Erro: dia inválido para o mês {mes}.")
    else:
        
        if eh_bissexto(ano):
            print(f"O ano {ano} é bissexto.")
        else:
            print(f"O ano {ano} não é bissexto.")
        
print(f"Data: {dia:02d}/{mes:02d}/{ano}")