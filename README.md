# Análise de Vendas com Python e SQL

Projeto de estudo de Fabio Henrique Ferreira para praticar análise de dados com Python e SQL.

> **Aviso:** todos os dados deste projeto são **fictícios** e foram criados apenas para fins de estudo. Não representam vendas, clientes ou empresas reais.

## Objetivo

Gerar uma base fictícia de vendas e responder perguntas simples de análise:

- Qual foi o valor total vendido?
- Qual é o ticket médio por venda?
- Qual é o produto mais vendido em quantidade?
- Como consultar total por mês, produtos mais vendidos e clientes que mais compraram usando SQL?

## Tecnologias

- **Python 3** (somente biblioteca padrão: `csv`, `random`, `collections` e `datetime`)
- **SQL** (consultas de exemplo compatíveis com SQLite)
- **CSV** para exportação do resumo

## Arquivos

- `analise_vendas.py` — gera vendas fictícias, calcula total, ticket médio e produto mais vendido, e exporta `resumo_vendas.csv` (além de `vendas_ficticias.csv`).
- `consultas.sql` — criação da tabela `vendas`, registros fictícios de exemplo e consultas de análise.

## Como rodar

1. Clone o repositório:

   ```bash
   git clone https://github.com/fabinvendas/analise-vendas-python-sql.git
   cd analise-vendas-python-sql
   ```

2. Execute o script Python:

   ```bash
   python analise_vendas.py
   ```

   No Windows, se necessário, use `py analise_vendas.py`.

3. Veja o resultado no terminal e nos arquivos gerados `resumo_vendas.csv` e `vendas_ficticias.csv`.

4. Para praticar SQL, abra `consultas.sql` em um banco SQLite (ou adapte as consultas ao seu banco) e execute os comandos na ordem.

## O que aprendi / pratiquei

- Geração e organização de dados fictícios
- Cálculos de total, média e ranking com Python
- Exportação de resultados em CSV
- Consultas SQL com `GROUP BY`, `ORDER BY`, `SUM`, `COUNT` e `AVG`

## Autor

Fabio Henrique Ferreira — Mauá/SP

- GitHub: https://github.com/fabinvendas
- LinkedIn: https://www.linkedin.com/in/fabioferreira01
