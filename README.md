# Análise de comportamento de clientes no varejo

Projeto de portfólio de **Yuri Barbosa Couto**, estudante de Análise e
Desenvolvimento de Sistemas (Unigranrio/Afya). Nasceu dos estudos de
Ciência de Dados — cultura data-driven e comportamento de clientes —
e transforma esse conteúdo em código executável e reproduzível.

> **Dados 100% sintéticos**, gerados pelo próprio script com semente
> fixa. Nenhum dado real de empresa ou cliente é usado. O objetivo é
> demonstrar método: modelagem da base, consultas SQL, análise com
> pandas e visualização — não afirmar conclusões sobre um negócio real.

## Perguntas que a análise responde (sobre a base sintética)

1. Qual categoria gera mais receita e qual tem o maior ticket médio?
2. Como a receita se distribui entre loja física, e-commerce e marketplace?
3. Quem são os clientes de maior gasto (base para segmentação)?
4. O desconto está associado a maior quantidade por pedido ou só reduz o ticket?
5. Qual é a taxa de recorrência dos clientes?

## Como rodar

```bash
pip install pandas matplotlib numpy
python3 analise_vendas.py
```

Saídas: `vendas_sinteticas.csv` (3.000 pedidos), tabelas SQL no terminal
e gráficos em `graficos/` (receita mensal e por categoria).

## Resultados (base sintética, semente 42 — reproduzível)

Execução conferida em 25/12/2026: 3.000 pedidos, 780 clientes únicos,
receita total de R$ 1.372.615,78 e recorrência de 91,3% (clientes com
2+ compras).

| Categoria | Pedidos | Receita | Ticket médio |
|---|---:|---:|---:|
| Eletrônicos | 460 | R$ 563.917,18 | R$ 1.225,91 |
| Calçados | 821 | R$ 399.205,60 | R$ 486,24 |
| Vestuário | 1.136 | R$ 313.044,26 | R$ 275,57 |
| Acessórios | 583 | R$ 96.448,74 | R$ 165,44 |

Por canal: loja física R$ 622.750,58 (1.330 pedidos), e-commerce
R$ 488.550,36 (1.086) e marketplace R$ 261.314,84 (584). Vestuário é a
categoria mais pedida, mas Eletrônicos concentra a receita pelo ticket
quase 2,5× o de Calçados. O desconto não aumenta a quantidade média por
pedido (2,49 sem desconto; 2,42–2,49 com 5–20%) e reduz o ticket médio
(R$ 485,21 sem desconto contra R$ 429,15–R$ 441,76 com desconto) —
na base sintética, promoção corrói margem sem vender mais unidades.

## Stack

Python · pandas · SQL (SQLite) · matplotlib

## O que este projeto demonstra

- Geração e modelagem de base transacional (data, cliente, categoria,
  canal, quantidade, preço, desconto, valor total);
- SQL analítico: `GROUP BY`, agregações, ranking de clientes, ticket médio;
- Leitura crítica: na base sintética o desconto não aumenta a quantidade
  média por pedido — um exemplo de por que conferir o dado antes de
  concluir que "promoção vende mais".
