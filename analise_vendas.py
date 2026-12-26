"""
Análise de comportamento de clientes — varejo (dados 100% sintéticos).

Projeto de portfólio derivado dos estudos de Ciência de Dados
(Unigranrio/Afya): cultura data-driven e comportamento de clientes.
Nenhum dado real de empresa ou cliente é usado; a base é gerada
com semente fixa para o resultado ser reproduzível.

Uso: python3 analise_vendas.py
Saídas: vendas_sinteticas.csv, graficos/*.png e resumo no terminal.
"""
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = Path(__file__).parent
rng = np.random.default_rng(42)

# ---------- 1. Geração da base sintética ----------
categorias = {
    "Vestuário": (60, 180),
    "Calçados": (90, 320),
    "Acessórios": (25, 120),
    "Eletrônicos": (150, 900),
}
canais = ["loja_fisica", "ecommerce", "marketplace"]
n = 3000
datas = pd.date_range("2026-01-01", "2026-12-20", freq="D")
cats = rng.choice(list(categorias), n, p=[0.38, 0.27, 0.20, 0.15])
precos = np.array([rng.uniform(*categorias[c]) for c in cats]).round(2)
df = pd.DataFrame({
    "data": rng.choice(datas, n),
    "cliente_id": rng.integers(1, 801, n),
    "categoria": cats,
    "canal": rng.choice(canais, n, p=[0.45, 0.35, 0.20]),
    "quantidade": rng.integers(1, 5, n),
    "preco_unitario": precos,
    "desconto_pct": rng.choice([0, 5, 10, 15, 20], n, p=[0.55, 0.15, 0.15, 0.10, 0.05]),
})
df["valor_total"] = (df.quantidade * df.preco_unitario * (1 - df.desconto_pct / 100)).round(2)
df = df.sort_values("data").reset_index(drop=True)
df.to_csv(BASE / "vendas_sinteticas.csv", index=False)

# ---------- 2. Consultas SQL (SQLite) ----------
con = sqlite3.connect(":memory:")
df.to_sql("vendas", con, index=False)
consultas = {
    "Receita e ticket médio por categoria": """
        SELECT categoria, COUNT(*) AS pedidos,
               ROUND(SUM(valor_total),2) AS receita,
               ROUND(AVG(valor_total),2) AS ticket_medio
        FROM vendas GROUP BY categoria ORDER BY receita DESC""",
    "Receita por canal": """
        SELECT canal, COUNT(*) AS pedidos,
               ROUND(SUM(valor_total),2) AS receita
        FROM vendas GROUP BY canal ORDER BY receita DESC""",
    "Top 10 clientes por receita (segmentação)": """
        SELECT cliente_id, COUNT(*) AS compras,
               ROUND(SUM(valor_total),2) AS gasto_total
        FROM vendas GROUP BY cliente_id
        ORDER BY gasto_total DESC LIMIT 10""",
    "Efeito do desconto no ticket médio": """
        SELECT desconto_pct, COUNT(*) AS pedidos,
               ROUND(AVG(quantidade),2) AS qtd_media,
               ROUND(AVG(valor_total),2) AS ticket_medio
        FROM vendas GROUP BY desconto_pct ORDER BY desconto_pct""",
}
for titulo, sql in consultas.items():
    print(f"\n== {titulo} ==")
    print(pd.read_sql(sql, con).to_string(index=False))

# ---------- 3. Análise com pandas ----------
df["mes"] = df["data"].dt.to_period("M").astype(str)
mensal = df.groupby("mes")["valor_total"].sum()
recorrentes = df.groupby("cliente_id").size()
print("\n== Recorrência ==")
print(f"Clientes únicos: {df.cliente_id.nunique()} | "
      f"compraram 2+ vezes: {(recorrentes >= 2).mean():.1%} | "
      f"receita total: R$ {df.valor_total.sum():,.2f}")

# ---------- 4. Gráficos ----------
graf = BASE / "graficos"
graf.mkdir(exist_ok=True)
mensal.plot(kind="bar", title="Receita mensal (dados sintéticos)")
plt.ylabel("R$"); plt.tight_layout()
plt.savefig(graf / "receita_mensal.png", dpi=120); plt.close()

df.groupby("categoria")["valor_total"].sum().sort_values().plot(
    kind="barh", title="Receita por categoria (dados sintéticos)")
plt.xlabel("R$"); plt.tight_layout()
plt.savefig(graf / "receita_categoria.png", dpi=120); plt.close()

print(f"\nArquivos gerados em {BASE}")
