import random
print("Olá, bem vindo ao jogo da adivinhação!")
tentativa = 0
numero_certo = random.randint(1,10)
while True: 
  entrada = input("Escolha um número de 1 a 10: ")
  if entrada.isdigit():
    numero_jogador = int(entrada)
    tentativa += 1
  else:
    print('Digite um número!!')
    continue
  if numero_jogador < 1 or numero_jogador > 10:
    print("Digite um número entre 1 e 10!")
    continue
  if numero_jogador != numero_certo: 
    if numero_jogador < numero_certo:
      print("Você errou!! Tente um número mais alto!")
    else:
      print("Você errou!! Tente um número mais baixo!")
  else:
    print("Parabéns!! Você adivinhou o número correto!")
    print(f'Seu número de tentativa(s) foi {tentativa}')
    break