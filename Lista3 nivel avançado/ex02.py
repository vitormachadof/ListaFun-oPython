'''Função com Argumentos Opcionais:
Crie uma função configurar_perfil(nome, idade, cidade="Desconhecida").'''

def configurar_perfil(nome, idade, cidade="Desconhecida"):
    perfil = {} 
    perfil['nome'] = nome
    perfil['idade'] = idade
    perfil['cidade'] = cidade
    return perfil   