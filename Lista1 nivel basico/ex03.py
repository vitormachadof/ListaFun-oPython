'''Maior de Dois:
Faça uma função maior_valor(a, b) que receba dois números e retorne o
maior deles.'''

def maior_valor(a, b):
    if a > b:
        return(f'a é maior que b')
    else:
        return(f'b é maior que a')

qual_maior = maior_valor(205, 10)
print(qual_maior)