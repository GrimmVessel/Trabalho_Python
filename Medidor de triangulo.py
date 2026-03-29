#3 valores representando os lados de um triângulo. valores formam um triângulo válido
# Se for válido, classifique como equilátero, isóscele ou escaleno . 
#"Não forma triângulo
def _triangulo_(lado, lado2, lado3):
    if  lado <=0 or lado2 <=0 or lado3 <=0:
         return "invalido"
    if  (lado + lado2 <= lado3 or
        lado + lado3 <= lado2 or
        lado2 + lado3 <= lado):
        return "Inválido"
    if  lado == lado2 == lado3 : 
         return "Equilatero"
    elif  lado ==lado2 or lado== lado3 or lado2== lado3 :
        return "Isoceles"
    else:
         return "Escaleno"
print(_triangulo_(lado=1, lado2=1, lado3=11 ))