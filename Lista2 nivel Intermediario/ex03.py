'''Contador de Vogais:
Faça uma função que receba uma string e retorne a quantidade de vogais
nela.'''

def contar_vogais(frase):
    frase = frase.lower()
    vogais = "aeiou"
    contador = 0
    for letra in frase:
        if letra in vogais:
            contador += 1
    return contador 

conta_vogal = contar_vogais('O rato roeu a roupa do rei de Roma')

print(conta_vogal)