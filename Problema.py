import os

preto = "\033[0;30m"
vermelho = "\033[0;31m"
verde = "\033[0;32m"
amarelo = "\033[0;33m"
azul = "\033[0;34m"
magenta = "\033[0;35m"
ciano = "\033[0;36m"
branco = "\033[0;37m"
resetar = "\033[0m"

Tit = f"{azul}APP de Desconto{resetar}"

Inst = f"""{amarelo}
Digite o desconto conforme exemplo abaixo:
30,25% de desconto , digite : 30.25
Sempre use duas casa decimal
{resetar}"""

print(Tit)
print(Inst)

NM = input(f"{ciano}Entre com o nome do produto: {resetar}")
V = float(input(f"{magenta}Entre com valor do {NM} em R$: {resetar}"))
P = float(input(f"{magenta}Entre com a % do desconto do {NM}: {resetar}"))

D = V * (P / 100)
VF = V - D

os.system("cls")

print(f"{azul}Nome do produto: {NM}{resetar}")
print(f"{amarelo}Valor do {NM}: R$ {V:.2f}{resetar}")
print(f"{ciano}Porcentagem de desconto do {NM}: {P}%{resetar}")
print(f"{vermelho}Valor do Desconto: R$ {D:.2f}{resetar}")
print(f"{verde}Valor Final do {NM}: R$ {VF:.2f}{resetar}")
