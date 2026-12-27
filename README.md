# Análise de vendas com Python e SQL

[![verificar](https://github.com/fabinvendas/analise-vendas-python-sql/actions/workflows/verificar.yml/badge.svg)](https://github.com/fabinvendas/analise-vendas-python-sql/actions/workflows/verificar.yml)

Projeto de estudo para praticar análise de dados com Python e SQL. A pergunta é simples: numa base de vendas, quanto entrou, qual é o ticket médio e quais produtos puxam a receita?

> Todos os dados são fictícios, criados só para estudo. Não representam vendas, clientes ou empresas reais.

## Como funciona

O script em Python gera 120 vendas fictícias de 2025, sempre com a mesma semente (`random.Random(42)`). Isso é de propósito: a saída é igual a cada execução, então dá para conferir as contas e comparar com o exemplo abaixo. Ele usa só a biblioteca padrão, sem instalar nada.

O arquivo `consultas.sql` responde perguntas parecidas em SQL (total por mês, top produtos, clientes que mais compraram), mas sobre uma base de exemplo menor, de 10 registros escritos à mão. São dois exercícios sobre o mesmo tema, não a mesma base — os totais dos dois não batem entre si, e é assim mesmo.

## Como rodar

```bash
git clone https://github.com/fabinvendas/analise-vendas-python-sql.git
cd analise-vendas-python-sql
python analise_vendas.py
```

No Windows, se `python` não funcionar, tente `py analise_vendas.py`.

Saída esperada:

```text
Vendas geradas: 120
Receita total: R$ 124.921,90
Ticket médio: R$ 1.041,02
Produto mais vendido (quantidade): Teclado (84 unidades)
Receita por produto:
  Monitor: R$ 41.395,40 (46 unidades)
  Cadeira de escritório: R$ 34.495,40 (46 unidades)
  Webcam: R$ 17.493,00 (70 unidades)
  Headset: R$ 13.593,20 (68 unidades)
  Teclado: R$ 12.591,60 (84 unidades)
  Mouse: R$ 5.353,30 (67 unidades)
Resumo exportado para resumo_vendas.csv
```

Um detalhe que achei interessante: o Teclado é o mais vendido em quantidade, mas quem puxa a receita é o Monitor, com quase metade das unidades. Quantidade e receita contam histórias diferentes.

Além de imprimir no terminal, o script grava `resumo_vendas.csv` (separado por `;`, para abrir direto no Excel em português) com uma linha por produto.

## Rodando o SQL

As consultas foram escritas para SQLite. Com a ferramenta de linha de comando instalada:

```bash
sqlite3 vendas.db < consultas.sql
```

O arquivo pode ser executado mais de uma vez no mesmo banco sem duplicar os registros de exemplo.

## Arquivos

```text
analise_vendas.py   gera as vendas fictícias e calcula os indicadores
consultas.sql       tabela, registros de exemplo e consultas de análise
.github/workflows/  roda o Python e o SQL a cada push, para garantir que funciona
```

## O que pratiquei

- Gerar dados fictícios de forma reproduzível e organizar com dicionários
- Somar e agrupar com `Counter` e `defaultdict`, e formatar valores em reais
- Exportar resultado em CSV
- Consultas com `GROUP BY`, `ORDER BY`, `SUM`, `COUNT` e `AVG`, incluindo total por mês

## Autor

Fabio Henrique Ferreira — Mauá/SP

- GitHub: https://github.com/fabinvendas
- LinkedIn: https://www.linkedin.com/in/fabioferreira01
