-- Dados fictícios / synthetic data
-- Total and category indicators: weighted waste rate, not average daily rate.
SELECT categoria,
       SUM(porcoes_preparadas) AS preparadas,
       SUM(porcoes_vendidas) AS vendidas,
       SUM(porcoes_preparadas - porcoes_vendidas) AS excedentes,
       ROUND(100.0 * SUM(porcoes_preparadas - porcoes_vendidas)
             / NULLIF(SUM(porcoes_preparadas), 0), 2) AS taxa_excedente_pct,
       ROUND(SUM((porcoes_preparadas - porcoes_vendidas)
             * custo_unitario_cent) / 100.0, 2) AS custo_excedente_eur
FROM servico
GROUP BY categoria
ORDER BY custo_excedente_eur DESC, categoria;
