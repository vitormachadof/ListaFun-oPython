'''Área do Retângulo:
Escreva uma função calcular_area(base, altura) que retorne a área de um
retângulo.'''

def calcular_area(base, altura):
    area = base * altura
    return area

calculo_da_area = calcular_area(float(input('Digite o valor da Base:')), float(input('Digite o valor da altura:')))
print(f'A area é {calculo_da_area}')


