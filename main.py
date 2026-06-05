import random
from .messages import display_messages

print("iniciando o projeto...")

while True:
    resposta = input("Deseja receber um conselho? S/N: ")
    if resposta == "S":
        mensagem = random.choice(display_messages)
        print(mensagem)
        print()