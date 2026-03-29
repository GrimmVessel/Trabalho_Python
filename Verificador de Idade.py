def defidor_de_idade(idade_em_anos: int):
 
    if idade_em_anos < 0 or idade_em_anos > 120:
        return "Idade inválida"
    elif idade_em_anos <= 11:
        return "Criança"
    elif idade_em_anos <= 17:
        return "Adolescente"
    elif idade_em_anos <= 59:
        return "Adulto"
    else:
        return "Idoso"

print(defidor_de_idade(18))
print(defidor_de_idade(5))

 