#até 100 reais 0% de desconto 
# de 100.01 até 300 tem desconto a 10%
#de 300.01 a 500 é desconto de 15% 
#de 500 para cima é  20%
def calcular_desconto(valor):
    if 100 < valor < 300:
        return valor * 0.1
    elif 300 <= valor < 500:
        return valor * 0.15
    elif valor >= 500:
        return valor * 0.2
    return 


def main(valor, vip):
    desconto_vip = 0
    if vip:
        desconto_vip = valor * 0.05

    des = calcular_desconto(valor)
    return des, desconto_vip


valor = float(input("Qual é o valor da compra: "))
vip = input("É membro VIP da loja? (sim/não): ")

vip = vip == "sim"

des, desconto_vip = main(valor, vip)

print("Desconto normal:", des)
print("Desconto VIP:", desconto_vip)