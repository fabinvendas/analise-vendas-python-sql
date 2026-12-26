"""
Análise de vendas com dados fictícios — projeto de estudo.

Este script gera vendas fictícias (nenhum dado real), calcula o total
vendido, o ticket médio e o produto mais vendido, e exporta um resumo
em CSV. Usa apenas a biblioteca padrão do Python 3.

Como rodar:
    python analise_vendas.py
"""

import csv
import random
from collections import Counter, defaultdict
from datetime import date

# Produtos fictícios e seus preços unitários (em reais).
PRODUTOS = {
    "Teclado": 149.90,
    "Mouse": 79.90,
    "Monitor": 899.90,
    "Headset": 199.90,
    "Cadeira de escritório": 749.90,
    "Webcam": 249.90,
}

# Clientes fictícios, apenas para estudo.
CLIENTES = [f"Cliente {numero:02d}" for numero in range(1, 21)]


def gerar_vendas(quantidade=120):
    """Gera uma lista de vendas fictícias de forma reproduzível."""
    random.seed(42)  # mesma base a cada execução, para estudo
    vendas = []
    produtos = list(PRODUTOS.items())
    for venda_id in range(1, quantidade + 1):
        produto, preco = random.choice(produtos)
        itens = random.randint(1, 5)
        mes = random.randint(1, 12)
        dia = random.randint(1, 28)
        vendas.append(
            {
                "id": venda_id,
                "data": date(2025, mes, dia).isoformat(),
                "cliente": random.choice(CLIENTES),
                "produto": produto,
                "quantidade": itens,
                "preco_unitario": round(preco, 2),
                "valor_total": round(preco * itens, 2),
            }
        )
    return sorted(vendas, key=lambda venda: venda["data"])


def analisar(vendas):
    """Calcula total, ticket médio e produto mais vendido."""
    total = sum(venda["valor_total"] for venda in vendas)
    ticket_medio = total / len(vendas) if vendas else 0
    quantidades = Counter()
    receita_por_produto = defaultdict(float)
    for venda in vendas:
        quantidades[venda["produto"]] += venda["quantidade"]
        receita_por_produto[venda["produto"]] += venda["valor_total"]
    produto_mais_vendido, unidades = quantidades.most_common(1)[0]
    return {
        "total_vendas": len(vendas),
        "valor_total": round(total, 2),
        "ticket_medio": round(ticket_medio, 2),
        "produto_mais_vendido": produto_mais_vendido,
        "unidades_produto_mais_vendido": unidades,
        "receita_por_produto": dict(receita_por_produto),
    }


def exportar_vendas(vendas, arquivo="vendas_ficticias.csv"):
    """Exporta a base fictícia completa em CSV."""
    campos = ["id", "data", "cliente", "produto", "quantidade", "preco_unitario", "valor_total"]
    with open(arquivo, "w", newline="", encoding="utf-8") as destino:
        escritor = csv.DictWriter(destino, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(vendas)


def exportar_resumo(resumo, arquivo="resumo_vendas.csv"):
    """Exporta as métricas principais em CSV."""
    linhas = [
        ("total_vendas", resumo["total_vendas"]),
        ("valor_total", f"{resumo['valor_total']:.2f}"),
        ("ticket_medio", f"{resumo['ticket_medio']:.2f}"),
        ("produto_mais_vendido", resumo["produto_mais_vendido"]),
        ("unidades_produto_mais_vendido", resumo["unidades_produto_mais_vendido"]),
    ]
    with open(arquivo, "w", newline="", encoding="utf-8") as destino:
        escritor = csv.writer(destino)
        escritor.writerow(["metrica", "valor"])
        escritor.writerows(linhas)


def main():
    vendas = gerar_vendas()
    resumo = analisar(vendas)
    exportar_vendas(vendas)
    exportar_resumo(resumo)
    print("Análise de vendas (dados fictícios de estudo)")
    print(f"Total de vendas: {resumo['total_vendas']}")
    print(f"Valor total: R$ {resumo['valor_total']:.2f}")
    print(f"Ticket médio: R$ {resumo['ticket_medio']:.2f}")
    print(
        "Produto mais vendido: "
        f"{resumo['produto_mais_vendido']} "
        f"({resumo['unidades_produto_mais_vendido']} unidades)"
    )
    print("Arquivos gerados: vendas_ficticias.csv e resumo_vendas.csv")


if __name__ == "__main__":
    main()
