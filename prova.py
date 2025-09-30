# # q.2

# def calcular_media():
#     soma = sum(listanotas)
#     media = soma / 4
#     print(f"a sua méia é {media}")
#     if media >= 7:
#         print("aprovado")
#     else:
#         print("reprovado")

# listanotas = []
# contaor = 0
# while contaor < 4:
#     nota = int(input("digite uma nota:"))
#     listanotas.append(nota)
#     contaor +=1

# print(listanotas)

# calcular_media()


# q.3

# pares = []
# impares = []
# contaor = 10
# while contaor > 0:
#     numeros = int(input("digite 10 números: "))
#     if numeros % 2 == 0:
#         pares.append(numeros)
#     else:
#         impares.append(numeros)
#     contaor -=1
# somapares = sum(pares)
# somaimpares = sum(impares)
# print(f"a soma dos números pares foi {somapares}")
# print(f"a soma dos números impares foi {somaimpares}")


#q.3

# pares = []
# impares = []

# contaor = 0
# lista = []
# while contaor < 10:
#     numeros = int(input("digite 10 números: "))
#     lista.append(numeros)
#     contaor +=1

# for i in lista:
#     if i % 2 == 0:
#         pares.append(i)
#     else:
#         impares.append(i)

# somapares = sum(pares)
# somaimpares = sum(impares)

# print(f"a soma os pares é: {somapares}")
# print(f"a soma os pares é: {somaimpares}")




#q.4

# nomes = []
# contaor = 5
# while contaor > 0:
#     nome = str(input("digite 5 nomes para clocar na lista: "))
#     nomes.append(nome)
#     contaor -=1

# print(nomes)
# ver = str(input("digite um nome para saber se está na lista: "))
# for i in nomes:
#     if i == ver:
#         print("vc está na lista pode entrar ")
#     if i != ver:
#         print("vc não está na lista, não pode entrar ")





#q.7

# def par_impar(numero):
#     if numero % 2 == 0:
#         return "o seu número é par"
#     else:
#         return "o seu número é impar"
    
# numero = int(input("digite um número para saber se é par ou impar: "))
# print(par_impar(numero))








