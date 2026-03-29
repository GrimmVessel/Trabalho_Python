#primeira hora custa R$ 10.00, horas adicionais custam R$ 5.00 cada 
# #(não tem meia hora — qualquer fração conta como hora cheia)
# # entre 22h e 6h cobra adicional noturno de 50%
#carros com placa terminando em número par ganham 10% de desconto às segundas-feiras
#hora de entrada, hora de saída, último número da placa e dia da semana. 
# Entrada de dados
entrada = int(input("Hora de entrada (0-23): "))
saida = int(input("Hora de saída (0-23): "))
placa = int(input("Último número da placa: "))
dia = input("Dia da semana: ").strip().lower()


if saida >= entrada:
    horas = saida - entrada
else:
    horas = (24 - entrada) + saida


if horas == 0:
    horas = 1


if horas >= 1:
    total = 10  
    if horas > 1:
        total += (horas - 1) * 5


noturno = False
h = entrada

for i in range(horas):
    if h >= 22 or h < 6:
        noturno = True
    h += 1
    if h == 24:
        h = 0

if noturno:
    adicional_noturno = total * 0.5
else:
    adicional_noturno = 0

total += adicional_noturno


desconto = 0
if dia == "segunda" and placa % 2 == 0:
    desconto = total * 0.1
    total -= desconto

# Saída detalhada
print("\n--- Detalhamento ---")
print("Horas cobradas:", horas)
print("Valor base: R$ 10.00 + adicionais")
print("Adicional noturno: R$ {:.2f}".format(adicional_noturno))
print("Desconto: R$ {:.2f}".format(desconto))
print("Total a pagar: R$ {:.2f}".format(total))
