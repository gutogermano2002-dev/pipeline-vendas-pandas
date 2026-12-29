import pandas as pd
#leitura de dados
df = pd.read_csv("data/01_bronze/vendas.csv", encoding="utf-8", sep=";")

#linhas e colunas
print(df.shape)
#informações do tipo de dados
df.info(memory_usage ="deep")
#%% 
#Salvando em um arquivo parquet, to "para"

df.to_parquet("data/01_bronze/vendas_bronze.parquet", index=False)
print("Camada Bronze salva com sucesso!")
print(df)
