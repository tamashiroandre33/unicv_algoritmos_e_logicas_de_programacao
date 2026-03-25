import subprocess
from matematica import *
continuar = 'S'  

while (continuar == 'S'):
    subprocess.run('cls', shell=True)
    print(f'Progama calculadora em python')
    print(f'Informe os dois valores a serem calculados')

    valorA = float(input("Valor 1: "))
    valorB = float(input("Valor 2: "))

    print('Escolha a operacao')
    print(f'1 - Somar')
    print(f'2 - Subtrair')
    print(f'3 - Multiplicar')
    print(f'4 - Dividir')

    operacao = (input("Digite a operacao: "))
    resultado = None

    if operacao == '1' or operacao == 'Somar':
        resultado = somar(valorA, valorB)
    elif operacao == '2' or operacao == 'Subtrair':
        resultado = subtrair(valorA, valorB)
    elif operacao == '3' or operacao == 'Multiplicar':
        resultado = multiplicar(valorA, valorB)
    elif operacao == '4' or operacao == 'Dividir':
        resultado = dividir(valorA, valorB)
        
    print(f'O resultado é {resultado:.2f}')

    continuar = input('Deseja continuar? [S/N]')