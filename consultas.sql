-- Análise de vendas — consultas SQL de estudo
-- ATENÇÃO: todos os dados abaixo são fictícios, criados apenas para
-- aprendizado. Não representam vendas, clientes ou empresas reais.
-- As consultas foram escritas para SQLite; em outros bancos, adapte
-- principalmente a função de data (strftime).
-- O arquivo pode ser executado mais de uma vez no mesmo banco: os
-- registros de exemplo não são duplicados (INSERT OR IGNORE).

-- 1) Estrutura da tabela de vendas fictícias
CREATE TABLE IF NOT EXISTS vendas (
    id INTEGER PRIMARY KEY,
    data TEXT NOT NULL,
    cliente TEXT NOT NULL,
    produto TEXT NOT NULL,
    quantidade INTEGER NOT NULL CHECK (quantidade > 0),
    preco_unitario REAL NOT NULL CHECK (preco_unitario >= 0),
    valor_total REAL NOT NULL CHECK (valor_total >= 0)
);

-- 2) Registros fictícios de exemplo
INSERT OR IGNORE INTO vendas (id, data, cliente, produto, quantidade, preco_unitario, valor_total) VALUES
    (1, '2025-01-05', 'Cliente 01', 'Teclado', 2, 149.90, 299.80),
    (2, '2025-01-12', 'Cliente 02', 'Mouse', 3, 79.90, 239.70),
    (3, '2025-01-20', 'Cliente 01', 'Monitor', 1, 899.90, 899.90),
    (4, '2025-02-03', 'Cliente 03', 'Headset', 2, 199.90, 399.80),
    (5, '2025-02-14', 'Cliente 02', 'Teclado', 1, 149.90, 149.90),
    (6, '2025-02-21', 'Cliente 04', 'Webcam', 2, 249.90, 499.80),
    (7, '2025-03-02', 'Cliente 03', 'Mouse', 5, 79.90, 399.50),
    (8, '2025-03-10', 'Cliente 05', 'Cadeira de escritório', 1, 749.90, 749.90),
    (9, '2025-03-18', 'Cliente 01', 'Headset', 1, 199.90, 199.90),
    (10, '2025-03-25', 'Cliente 04', 'Teclado', 4, 149.90, 599.60);

-- 3) Resumo geral: total vendido, número de vendas e ticket médio
SELECT
    COUNT(*) AS total_vendas,
    ROUND(SUM(valor_total), 2) AS valor_total,
    ROUND(AVG(valor_total), 2) AS ticket_medio
FROM vendas;

-- 4) Total vendido por mês
SELECT
    strftime('%Y-%m', data) AS mes,
    COUNT(*) AS total_vendas,
    ROUND(SUM(valor_total), 2) AS valor_total
FROM vendas
GROUP BY mes
ORDER BY mes;

-- 5) Top produtos por quantidade vendida
SELECT
    produto,
    SUM(quantidade) AS unidades_vendidas,
    ROUND(SUM(valor_total), 2) AS receita
FROM vendas
GROUP BY produto
ORDER BY unidades_vendidas DESC, receita DESC
LIMIT 5;

-- 6) Produto mais vendido (apenas o primeiro do ranking)
SELECT
    produto,
    SUM(quantidade) AS unidades_vendidas
FROM vendas
GROUP BY produto
ORDER BY unidades_vendidas DESC, produto
LIMIT 1;

-- 7) Clientes que mais compraram (em valor)
SELECT
    cliente,
    COUNT(*) AS compras,
    ROUND(SUM(valor_total), 2) AS valor_total
FROM vendas
GROUP BY cliente
ORDER BY valor_total DESC
LIMIT 5;

-- 8) Vendas de um período específico
SELECT id, data, cliente, produto, quantidade, valor_total
FROM vendas
WHERE data BETWEEN '2025-02-01' AND '2025-02-28'
ORDER BY data;
