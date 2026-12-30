# Análise de dados na restauração | Restaurant data analytics

**Exemplo didático bilingue · Data analytics · Business Intelligence · Formação profissional**

Demonstração de uma pequena análise de produção e vendas para apoio à formação em Restaurante/Bar e competências digitais. Preparada com apoio de inteligência artificial (IA) para revisão, adaptação e utilização por Felipe Alexandre Souza no seu portefólio formativo. Não representa dados reais, trabalho realizado numa empresa nem resultados de alunos.

## Português

### Objetivo
Identificar o excedente de porções e o respetivo custo estimado, comparando categorias e discutindo medidas de planeamento. Excedente significa porções preparadas mas não vendidas; não é sinónimo de desperdício confirmado.

### Ficheiros
- `dados_simulados.csv`: 42 registos fictícios, três categorias em 14 dias.
- `indicadores.sql`: consultas em SQL (Structured Query Language, linguagem estruturada de consulta).
- `analise.py`: importa e valida os dados com Python e SQLite, executa a consulta e exporta os indicadores.
- `indicadores.csv`: resultado reproduzível da consulta.

### Executar
Com Python 3 instalado, aceder à pasta e executar `python analise.py` (ou `python3 analise.py`). Não são necessárias bibliotecas externas. Para explorar em Microsoft Excel ou Power BI (Business Intelligence, inteligência empresarial), importar o CSV, definir os tipos de dados e criar um gráfico de barras do custo do excedente por categoria. Calcular a taxa como **soma dos excedentes / soma das porções preparadas**, nunca como média simples das taxas diárias.

| Categoria | Preparadas | Vendidas | Excedentes | Taxa | Custo estimado |
|---|---:|---:|---:|---:|---:|
| Prato principal | 605 | 573 | 32 | 5,29% | 112,00 € |
| Sobremesa | 289 | 230 | 59 | 20,42% | 106,20 € |
| Sopa | 328 | 278 | 50 | 15,24% | 55,00 € |
| Total | 1222 | 1081 | 141 | 11,54% | 273,20 € |

**Interpretação:** a sobremesa tem a maior taxa de excedente, mas o prato principal tem o maior custo estimado. Antes de alterar a produção, analisar procura, capacidade e regras de segurança alimentar. O custo é apenas um indicador de produção; não inclui salários, energia, receitas perdidas ou o destino das porções.

## English

A reproducible, educational demonstration using fictional restaurant service data. Prepared with AI assistance for Felipe Alexandre Souza to review, adapt and use in vocational training; it is not evidence of real workplace performance or student results.

The dataset contains 42 fictional records across three categories and 14 days. The Python script imports and validates each record against a simple SQLite schema, runs the SQL (Structured Query Language) aggregation, and writes a CSV (comma-separated values) result. No external packages are required.

Run `python analise.py` in this folder. In Excel or Power BI (Business Intelligence), import the data and create a bar chart for estimated surplus cost. Use the weighted surplus rate (sum of unsold portions divided by sum of prepared portions).

The hypothetical output shows a 20.42% surplus rate for desserts, while main dishes have the largest estimated surplus cost, €112. Total estimated surplus cost is €273.20. Unsold portions are not necessarily discarded; this result is a decision-support example, not a measured food waste claim.

[Perfil profissional / Professional profile](https://felipe-alexandre-souza.alexandrefelipe160.chatgpt.site/)
