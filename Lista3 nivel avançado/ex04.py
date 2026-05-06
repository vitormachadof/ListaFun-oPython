'''Escopo de Variáveis:
Escreva um programa que demonstra a diferença entre uma variável local e
uma global dentro de uma função.'''

# 1. Variável Global: Definida no corpo principal do script
mensagem = "Eu sou uma variável GLOBAL."

def demonstrar_escopo_local():
    """Demonstra a criação de uma variável local."""
    # 2. Variável Local: Definida dentro da função. 
    # Mesmo tendo o mesmo nome da global, ela é uma variável diferente na memória.
    mensagem = "Eu sou uma variável LOCAL."
    print(f"Dentro da 1ª função: {mensagem}")

def acessar_global():
    """Demonstra o acesso à variável global apenas para leitura."""
    # Como não há uma variável local chamada 'mensagem' aqui, 
    # o Python busca e utiliza a variável global.
    print(f"Dentro da 2ª função: {mensagem}")

def modificar_global():
    """Demonstra como alterar o valor da variável global de verdade."""
    # A palavra-chave 'global' avisa o Python que queremos usar a variável externa
    global mensagem 
    mensagem = "Eu sou a variável GLOBAL, mas fui ALTERADA!"
    print(f"Dentro da 3ª função: {mensagem}")

# --- Execução do Programa ---

print("--- Início ---")
print(f"Fora das funções: {mensagem}\n")

print("--- Chamando a função demonstrar_escopo_local() ---")
demonstrar_escopo_local()
print(f"Fora da função (a global não mudou): {mensagem}\n")

print("--- Chamando a função acessar_global() ---")
acessar_global()
print()

print("--- Chamando a função modificar_global() ---")
modificar_global()
print(f"Fora da função (a global agora mudou): {mensagem}")