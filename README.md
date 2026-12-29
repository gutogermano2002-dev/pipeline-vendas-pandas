# Pipeline de Vendas com Pandas

Projeto em Python com Pandas 3.1.2 para organizar o processamento de uma base de vendas usando a arquitetura medalhão (Bronze, Silver e Gold).

## O que cada etapa faz
- **Bronze (`src/01_bronze.py`):** lê o arquivo bruto `vendas.csv` (separado por `;`), confere tamanho e tipos das colunas (`shape` e `info`) e salva em Parquet.
- **Silver (`src/02_silver.py`):** renomeia as colunas para `snake_case`, preenche valores nulos (`fillna`), remove duplicatas (`drop_duplicates`), cria as colunas `faturamento` e `flag_venda_alta` e salva o arquivo tratado em Parquet.
- **Gold (`src/03_gold.py`):** lê a camada Silver, filtra as vendas de maior valor, calcula faturamento total e ticket médio, gera um resumo estatístico (`describe`), seleciona apenas as colunas de interesse e salva `resumo_vendas.parquet`.

## Ferramentas
- Python 3.13
- Pandas 3.1.2
- PyArrow

## Como rodar
Na pasta raiz do projeto:

```bash
pip install -r requirements.txt
python src/01_bronze.py
python src/02_silver.py
python src/03_gold.py