'''1. Calculadora de Média de Lista:
Crie uma função calcular_media(notas) que recebe uma lista de notas e
retorna a média, usando sum() e len()'''

def calcular_media(notas):
    # Verifica se a lista não está vazia para evitar erro de divisão por zero
    if not notas:
        return 0
    
    media = sum(notas) / len(notas)
    return media

# Exemplo de uso:
minhas_notas = [8.5, 7.0, 9.0, 6.5]
resultado = calcular_media(minhas_notas)

print(f"A média das notas é: {resultado}")
