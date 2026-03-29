def calculo_imc(altura, peso):
    imc= peso/altura**2
    if imc >=  40.4:
        return "obeso"
    elif  imc>=29.4:
          return "sobre peso"
    elif imc>=22.9: 
        return "peso normal"
    else:
        return "abaixo do peso"
print(calculo_imc( peso= 80.7, altura= 1.78))


   
#peso= float(input()):
#altura= float(input())