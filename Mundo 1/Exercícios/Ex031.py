distancia = int(input("Qual a distância da sua viagem? "))
passagem1 = distancia * 0.50
passagem2 = distancia * 0.45
if distancia <= 200:
    print(f"Você está prestes a iniciar uma viagem de {distancia}km.\nE o preço da sua "
          f"passagem será de R${passagem1:.2f}")
else:
    print(f"Você está prestes a iniciar uma viagem de {distancia}km.\nE o preço da sua "
          f"passagem será de R${passagem2:.2f}")

