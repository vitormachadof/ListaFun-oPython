'''Conversor de Temperatura:
Escreva uma função que converta Celsius para Fahrenheit:'''

def celsius_fahrenheit (Temperatura):
    conversao = (Temperatura * 1.8) + 32
    return conversao

converta = celsius_fahrenheit(26)
print(converta)