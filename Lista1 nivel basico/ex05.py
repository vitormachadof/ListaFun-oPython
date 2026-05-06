'''Média Simples:
Escreva uma função que receba três notas e retorne a média aritmética
simples entre elas.'''

def media_simples(nota1, nota2, nota3):
    media = (nota1 + nota2 + nota3) / 2
    return media

calcula_media = media_simples(8, 6, 7)
print(calcula_media)