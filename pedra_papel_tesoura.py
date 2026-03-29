import random
opcoes = {
    1: "Pedra",
    2: "Papel",
    3: "Tesoura",
    4: "Lagarto",
    5: "Spock"
}
regras = {
    ("Tesoura", "Papel"): "Tesoura corta Papel",
    ("Papel", "Pedra"): "Papel cobre Pedra",
    ("Pedra", "Lagarto"): "Pedra esmaga Lagarto",
    ("Lagarto", "Spock"): "Lagarto envenena Spock",
    ("Spock", "Tesoura"): "Spock derrete Tesoura",
    ("Tesoura", "Lagarto"): "Tesoura decapita Lagarto",
    ("Lagarto", "Papel"): "Lagarto come Papel",
    ("Papel", "Spock"): "Papel refuta Spock",
    ("Spock", "Pedra"): "Spock vaporiza Pedra",
    ("Pedra", "Tesoura"): "Pedra quebra Tesoura"
}
print("Escolha uma opção:")
for num, nome in opcoes.items():
    print(f"{num} - {nome}")

usuario = int(input("Digite sua escolha (1-5): "))

if usuario not in opcoes:
    print("Escolha inválida!")
else:
    computador = random.randint(1, 5)

    escolha_usuario = opcoes[usuario]
    escolha_pc = opcoes[computador]

    print(f"\nVocê escolheu: {escolha_usuario}")
    print(f"Computador escolheu: {escolha_pc}")
    
    if escolha_usuario == escolha_pc:
        print("Empate!")
    elif (escolha_usuario, escolha_pc) in regras:
        print("Você ganhou!")
        print(regras[(escolha_usuario, escolha_pc)])
    else:
        print("Computador ganhou!")
        print(regras[(escolha_pc, escolha_usuario)])


