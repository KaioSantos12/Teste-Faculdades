#Aula do dia 26/08 da faculdade, Software Basico.
import os
Tit= ''''
===================
Portal do Professor
===================
''' 
Inst=''''
Notas com duas casa decimais.
Escale de 0 a 10.
Separador decimal é ponto
'''

print(Tit)
print(Inst)

NM = input ("Entre com o nome: ")
N1 = float (input (f"Entre com a 1ªnota do aluno(a) {NM}: "))
N2 = float (input (f"Entre com a 2ªnota do aluno(a) {NM}: "))
input("Pressione enter para gerar o relatorio")

MS = (N1 + 2* N2)/3

os.system("cls")
print(Tit)
print(f"Nome do aluno(a):{NM}")
print(f"N1 = {N1:2f}")
print(f"N2 = {N2:2f}")
print(f"MS = {MS:2f}")