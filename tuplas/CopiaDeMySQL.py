frutas = ["maçã", "banana", "uva"]
print("Lista original:", frutas)

nova_fruta = input("Digite uma nova fruta para inserir na 2ª posição: ")
frutas.insert(1, nova_fruta)  # insere na posição de índice 1

print("Lista atualizada:", frutas)
