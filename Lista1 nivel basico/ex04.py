'''Par ou Ímpar:
Crie uma função verificar_par(numero) que retorne True se o número for par e
False caso contrário.'''

def verificar_par(numero):
    if numero % 2 == 0:
        return(f'{numero} é par')
    else:
        return(f'{numero} é impar')
    
impar_ou_par = verificar_par(48)
print(impar_ou_par)