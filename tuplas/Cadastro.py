# Programa para cadastrar nomes em uma lista até o usuário decidir encerrar
nomes = []

while True:
    nome = input("Digite um nome (ou 'sair' para encerrar): ")
    if nome.lower() == 'sair':
        break
    nomes.append(nome)

print("\nNomes cadastrados:")
for n in nomes:
    print("-", n)
