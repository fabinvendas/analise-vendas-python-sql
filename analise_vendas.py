"""
Análise de vendas com dados fictícios — projeto de estudo.

Gera 120 vendas fictícias (nenhum dado real), sempre com a mesma semente,
para a saída ser igual a cada execução e dar para conferir as contas.
Calcula receita total, ticket médio, produto mais vendido em quantidade
e receita por produto, e exporta um resumo em CSV.

Usa só a biblioteca padrão do Python 3. Como rodar:

    python analise_vendas.py
"""

import csv
import random
from collections import Counter, defaultdict
from datetime import date

# Produtos fictícios e preços unitários em reais.
PRODUTOS = {
    "Teclado": 149.90,
    "Mouse": 79.90,
    "Monitor": 899.90,
    "Headset": 199.90,
    "Cadeira de escritório": 749.90,
    "Webcam": 249.90,
}

CLIENTES = [f"Cliente {numero:02d}" for numero in range(1, 21)]


def gerar_vendas(quantidade=120, semente=42):
    """Gera vendas fictícias de 2025 de forma reproduzível."""
    sorteio = random.Random(semente)
    produtos = list(PRODUTOS.items())
    vendas = []
    for _ in range(quantidade):
        produto, preco = sorteio.choice(produtos)
        itens = sorteio.randint(1, 5)
        mes = sorteio.randint(1, 12)
        dia = sorteio.randint(1, 28)
        vendas.append(
            {
                "data": date(2025, mes, dia).isoformat(),
                "cliente": sorteio.choice(CLIENTES),
                "produto": produto,
                "quantidade": itens,
                "preco_unitario": round(preco, 2),
                "valor_total": round(preco * itens, 2),
            }
        )
    # Ordena por data e só depois numera, para o id acompanhar a ordem.
    vendas.sort(key=lambda venda: venda["data"])
    for venda_id, venda in enumerate(vendas, start=1):
        venda["id"] = venda_id
    return vendas


def analisar(vendas):
    """Resume as vendas. Lista vazia devolve zeros, sem quebrar."""
    if not vendas:
        return {
            "total": 0.0,
            "ticket_medio": 0.0,
            "mais_vendido": None,
            "quantidade_mais_vendido": 0,
            "receita_por_produto": {},
            "quantidade_por_produto": {},
        }
    total = sum(venda["valor_total"] for venda in vendas)
    quantidades = Counter()
    receita = defaultdict(float)
    for venda in vendas:
        quantidades[venda["produto"]] += venda["quantidade"]
        receita[venda["produto"]] += venda["valor_total"]
    mais_vendido, quantidade = quantidades.most_common(1)[0]
    return {
        "total": total,
        "ticket_medio": total / len(vendas),
        "mais_vendido": mais_vendido,
        "quantidade_mais_vendido": quantidade,
        "receita_por_produto": dict(receita),
        "quantidade_por_produto": dict(quantidades),
    }


def formatar_real(valor):
    """Formata como R$ 1.234,56."""
    texto = f"{valor:,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def exportar_resumo(resumo, caminho="resumo_vendas.csv"):
    """Grava uma linha por produto, da maior receita para a menor."""
    linhas = sorted(
        resumo["receita_por_produto"].items(), key=lambda item: item[1], reverse=True
    )
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["produto", "quantidade", "receita"])
        for produto, receita in linhas:
            quantidade = resumo["quantidade_por_produto"][produto]
            escritor.writerow([produto, quantidade, f"{receita:.2f}"])
    return caminho


def main():
    vendas = gerar_vendas()
    resumo = analisar(vendas)
    print(f"Vendas geradas: {len(vendas)}")
    print(f"Receita total: {formatar_real(resumo['total'])}")
    print(f"Ticket médio: {formatar_real(resumo['ticket_medio'])}")
    print(
        "Produto mais vendido (quantidade): "
        f"{resumo['mais_vendido']} ({resumo['quantidade_mais_vendido']} unidades)"
    )
    print("Receita por produto:")
    ranking = sorted(
        resumo["receita_por_produto"].items(), key=lambda item: item[1], reverse=True
    )
    for produto, receita in ranking:
        quantidade = resumo["quantidade_por_produto"][produto]
        print(f"  {produto}: {formatar_real(receita)} ({quantidade} unidades)")
    caminho = exportar_resumo(resumo)
    print(f"Resumo exportado para {caminho}")


if __name__ == "__main__":
    main()
