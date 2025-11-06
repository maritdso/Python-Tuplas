tupla = (3, 7, 2, 9, 5)

print("Primeiro elemento:", tupla[0])
print("Último elemento:", tupla[-1])
print("Três primeiros elementos:", tupla[:3])

num = int(input("Digite um número para verificar se está na tupla: "))

if num in tupla:
    print(f"O número {num} está na tupla.")
else:
    print(f"O número {num} não está na tupla.")
