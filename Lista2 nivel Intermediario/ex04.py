'''Fatorial:
Escreva uma função recursiva ou iterativa para calcular o fatorial de um
número inteiro positivo.'''

def fatorial(numero):
    if numero == 0 or numero == 1:
        return 1
    else:
        return numero * fatorial(numero - 1)

resultado = fatorial(5)
print(resultado)    

