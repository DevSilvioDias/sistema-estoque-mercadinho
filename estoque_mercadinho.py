# -*- coding: utf-8 -*-
"""
Controle de Estoque do Mercadinho
Cada linha e uma TUPLA no formato: (codigo, produto, quantidade, preco_unitario)
"""

estoque = (
    (101, "Arroz 5kg", 4, 25.90),
    (102, "Feijao 1kg", 15, 8.50),
    (103, "Acucar 1kg", 2, 4.80),
    (104, "Cafe 500g", 3, 18.90),
    (105, "Oleo de Soja", 20, 6.70),
    (106, "Macarrao 500g", 12, 3.90),
    (107, "Leite Integral 1L", 5, 5.20),
    (108, "Sal Refinado 1kg", 25, 2.50),
)


def mostrar_titulo(texto):
    print()
    print("=" * 55)
    print(texto)
    print("=" * 55)


def mostrar_primeiros_produtos():
    """Mostra os 3 primeiros produtos cadastrados."""
    mostrar_titulo("3 PRIMEIROS PRODUTOS CADASTRADOS")
    for codigo, produto, quantidade, preco in estoque[:3]:
        print(f"Cod {codigo} | {produto} - {quantidade} un. (R$ {preco:.2f})")


def mostrar_ordem_alfabetica():
    """Mostra todos os produtos em ordem alfabetica pelo nome."""
    mostrar_titulo("PRODUTOS EM ORDEM ALFABETICA")
    for codigo, produto, quantidade, preco in sorted(estoque, key=lambda item: item[1]):
        print(f"{produto} (Cod {codigo}) - Estoque: {quantidade} un. | R$ {preco:.2f}")


def mostrar_menor_estoque():
    """Mostra os 3 produtos com menor quantidade para reposicao no Ceasa."""
    mostrar_titulo("RELATORIO CEASA - REPOR COM URGENCIA")
    produtos_criticos = sorted(estoque, key=lambda item: item[2])[:3]
    for codigo, produto, quantidade, preco in produtos_criticos:
        print(f"Cod {codigo} | {produto} - Restam apenas {quantidade} unidades (R$ {preco:.2f})")


def buscar_produto(nome_busca):
    """Busca um produto pelo nome e exibe preco e estoque."""
    mostrar_titulo(f"BUSCANDO PRODUTO: {nome_busca.upper()}")
    encontrado = False

    for codigo, produto, quantidade, preco in estoque:
        if nome_busca.lower() in produto.lower():
            print(f"Encontrado: {produto} (Cod {codigo}) | Preco: R$ {preco:.2f} | Estoque: {quantidade} un.")
            encontrado = True
            break

    if not encontrado:
        print(f"Produto '{nome_busca}' nao encontrado no estoque.")


# Programa principal
mostrar_primeiros_produtos()
mostrar_ordem_alfabetica()
mostrar_menor_estoque()
buscar_produto("Cafe")
buscar_produto("Picanha")