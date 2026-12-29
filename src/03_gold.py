import pandas as pd 

df = pd.read_parquet("data/02_silver/vendas_silver.parquet")

df_vendas_altas = df[df["flag_venda_alta"] == 1]

print(df_vendas_altas)

# Variáveis com valores únicos (KPIs)
faturamento_total = df["faturamento"].sum()
ticket_medio = df["faturamento"].mean()

print(f"Faturamento total: R$ {faturamento_total:.2f}")
print(f"Ticket Médio: R$ {ticket_medio:.2f}")

print(df["faturamento"].describe())

# Seleção de colunas para a camada Gold
colunas_gold = [
    "id_venda",
    "data",
    "produto",
    "cliente",
    "faturamento",
    "flag_venda_alta"
]
df_gold = df[colunas_gold]

# Salva o arquivo final na camada Gold
df_gold.to_parquet("data/03_gold/resumo_vendas.parquet", index=False)
print("Camada Gold salva com sucesso em data/03_gold/resumo_vendas.parquet!")