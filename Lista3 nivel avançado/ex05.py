'''Processamento de Lista com Dicionário:
Crie uma função que receba uma lista de dicionários (produtos) e retorne o
produto mais caro'''

def produto_mais_caro(produtos):
    if not produtos:
        return None
    produto_mais_caro = produtos[0]
    for produto in produtos:
        if produto['preco'] > produto_mais_caro['preco']:
            produto_mais_caro = produto
    return produto_mais_caro
