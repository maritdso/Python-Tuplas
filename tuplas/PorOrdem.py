numeros = []

for i in range(5):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

print("\nLista original:", numeros)

numeros.sort()  # ordena em ordem crescente
print("Ordem crescente:", numeros)

numeros.reverse()  # inverte a ordem
print("Ordem invertida:", numeros)
