import pandas as pd 

# leitura
df_vendas_bronze = pd.read_parquet("data/01_bronze/vendas_bronze.parquet")

# renomear colunas adicionando snake_case
df_vendas_renomeado = df_vendas_bronze.rename(columns={
    "idVenda": "id_venda",
    "valorUnitario": "valor_unitario"
})

# diagnosticar os nulos
# print(df_vendas_renomeado.isna().sum())

# tratar nulos: textos
df_vendas_renomeado["cliente"] = df_vendas_renomeado["cliente"].fillna("Não identificado")

# Para número: onde 'quantidade' estiver vazia, entra 0
df_vendas_renomeado["quantidade"] = df_vendas_renomeado["quantidade"].fillna(0)

df_vendas_limpo = df_vendas_renomeado.drop_duplicates(subset=["id_venda"])

# devemos reatribuir em uma nova variável 
# print(df_vendas_limpo)

# criando nova coluna 
df_vendas_limpo["faturamento"] = df_vendas_limpo["quantidade"] * df_vendas_limpo["valor_unitario"] 

df_vendas_limpo["flag_venda_alta"] = (
    (df_vendas_limpo["faturamento"] > 200)
).astype(int)

print(df_vendas_limpo)


df_vendas_limpo.to_parquet("data/02_silver/vendas_silver.parquet", index=False)