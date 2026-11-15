# gere uma matriz 4x4 e preenche com 1 na diagonal principal e os demais com "0"
# não finalizado 


# def main ():
#     ordem = 4

#     matriz = []

#      for lin in range(ordem):
#        matriz.append(linha)


#     for lin in range(ordem):
#       for col in range(ordem):
#         if lin == col:
#             matriz[lin][col] = 1
#         else:
#            matriz[lin][col] = 0

#            print


# gere matriz 5x3 3notas de 5 alunos

# notas = []

# for i in range(5): # Paca da indice de 0 a 4
#   linha = [] # terá uma linha vazia
#   for j in range(3):
#    print("Para o aluno", i + 1, ", digite a nota", j + 1, ":")
#    nota = float(input())
#    linha.append(nota)

#   notas.append(linha)

#  Criar com range · matriz
# matriz = [["maçã"] * 3 ]
# for i in range(2):
#   print(matriz)  # [['maçã', 'maçã', 'maçã'], ['maçã', 'maçã', 'maçã']]


#Contar elementos · matriz
total_len = []
matriz = [[4, 9, 2], [7, 4, 9]]
for linha in matriz:
    total_len += linha
    print(len(total_len))

matriz = [[4, 9, 2], [7, 4, 9]]
total = 0
for linha in matriz:
    total += len(
linha
)
print(total)  # 6