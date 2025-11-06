cores = ["vermelho", "azul", "verde", "amarelo", "roxo"]
print("Lista de cores:", cores)

remover = input("Digite o nome de uma cor para remover: ")

if remover in cores:
    cores.remove(remover)
    print("Cor removida com sucesso!")
else:
    print("Cor não encontrada na lista.")

print("Lista atualizada:", cores)
