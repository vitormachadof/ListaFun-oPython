'''Validação de Entrada (leiaInt):
Crie uma função leiaInt() que funciona como a função input(), mas só aceita
valores numéricos inteiros, ignorando letras ou símbolos.'''

def leiaInt(msg):
    while True:
        try:
            n = int(input(msg))
        except (ValueError, TypeError):
            print('\033[31mERRO! Digite um número inteiro válido.\033[m')
            continue
        except (KeyboardInterrupt):
            print('\n\033[31mEntrada de dados interrompida pelo usuário.\033[m')
            return 0
        else:
            return n
            break
    return 0                
        