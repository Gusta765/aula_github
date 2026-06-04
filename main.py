import random

display_messages = [
    'seja feliz',
    'fiquei tranquilo, tudo acaba bem',
    'ola mundo!'
]

while True:
    resposta = input("Deseja receber um conselho? S/N: ")
    if resposta == "S":
        mensagem = random.choice(display_messages)
        print(mensagem)
        print()