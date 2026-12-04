"""
Objetivo:
1. Consultar dados no BigQuery usando Python.
2. Tratar e validar os dados.
3. Análise exploratória.
4. Visualização de dados.

Lembre-se de ativar o ambiente virtual antes de executar este script.
Autenticacao: gcloud auth application-default login
"""

# ======================
# Imports
# ======================
from google.cloud import bigquery
import pandas as pd
import os
import sys

# ======================
# Configurações
# ======================
PROJECT_ID = "projeto-final-514322"
TABLE = "projeto-final-514322.db_PRF.tb_pessoa_causa_tipo"
DATASET_LOCATION = None  # ajuste se necessário

# ======================
# Ambiente / Debug
# ======================
print("=== Ambiente de Execução ===")
print("Python executable:", sys.executable)
print("Python version:", sys.version.splitlines()[0])
print("GOOGLE_APPLICATION_CREDENTIALS:",
      os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"))
print()

# ======================
# Cliente BigQuery
# ======================
client = bigquery.Client(project=PROJECT_ID)


def run_query(query: str) -> bigquery.job.QueryJob:
    """
    Executa uma query no BigQuery respeitando a região do dataset.
    """
    if DATASET_LOCATION:
        return client.query(query, location=DATASET_LOCATION)
    return client.query(query)

# ======================================================
# Query 1 — Preview dos dados
# ======================================================


print(">>> Query 1: Preview (10 linhas)")

sql_preview = f"""
SELECT *
FROM {TABLE}
LIMIT 10
"""

df_preview = run_query(sql_preview).to_dataframe()
print(df_preview.to_string(index=False))
print()

# ======================================================
# Extração do dataset bruto (sem limpeza)
# ======================================================
print(">>> Extração do dataset bruto (RAW)")

sql_raw = f"""
SELECT *
FROM {TABLE}
"""

df_raw = run_query(sql_raw).to_dataframe()

RAW_OUTPUT_PATH = (
    r"C:\Users\Lenovo\OneDrive\Área de Trabalho\Programação"
    r"\Projeto\data\raw\tb_pessoa_causa_tipo_raw.csv")
os.makedirs(os.path.dirname(RAW_OUTPUT_PATH), exist_ok=True)

df_raw.to_csv(RAW_OUTPUT_PATH, index=False)

print(f"Dataset RAW salvo em:\n{RAW_OUTPUT_PATH}")
print(f"Total de registros RAW: {len(df_raw)}")
print(df_raw.dtypes)
print()

# =====================================================
# TRATAMENTO E PADRONIZAÇÃO
# =====================================================
# Remove colunas onde TODOS os valores são nulos.
# Além disso, imprime explicitamente quais colunas
# foram removidas para auditoria e debug.
# Valores ausentes
# Valores duplicados
# =====================================================

print(">>> Removendo colunas totalmente vazias")

# Trabalha sobre uma cópia do DataFrame bruto extraído.
df = df_raw.copy()

cols_before = set(df.columns)

# Remove colunas completamente nulas
df = df.dropna(axis=1, how="all")

cols_after = set(df.columns)

# Identifica colunas removidas
removed_columns = sorted(list(cols_before - cols_after))

print(f"Total de colunas removidas: {len(removed_columns)}")

if removed_columns:
    print("Colunas excluídas:")
    for col in removed_columns:
        print(f"- {col}")
else:
    print("Nenhuma coluna foi removida.")

print()

# Conferência de valores ausentes
print(df.isnull().sum().sort_values(ascending=False))

# Conferência de valores duplicados
print("Duplicados:", df.duplicated().sum())
print("Ocorrências duplicadas:", df["id_ocorrencia"].duplicated().sum())

# Conferência de valores distintos por coluna
for coluna in df.select_dtypes(include=["object", "category", "string"]).columns:
    print(f"\n{coluna}: {df[coluna].nunique()} valores distintos")

# Conferência de estatísticas descritivas
print(df.describe(include="all").T)

# =====================================================
# REMOÇÃO DE LINHAS TOTALMENTE VAZIAS
# =====================================================
# Remove registros onde todas as colunas são nulas.
# =====================================================

df = df.dropna(how="all")

# ============================================================
# COLUNAS QUE SERÃO REMOVIDAS
# ============================================================

colunas_remover = [
    "latitude",
    "longitude",
    "km",
    "br",
    "id_municipio",
    "regional",
    "delegacia",
    "uop",
    "tipo_envolvido",
    "indicador_ileso",
    "indicador_ferido_leve",
    "indicador_ferido_grave",
    "indicador_morto",
    "causa_acidente",
    "tipo_acidente",
    "classificacao_acidente",
    "fase_dia",
    "sentido_via",
    "condicao_metereologica",
    "tipo_pista",
    "tracado_via",
    "uso_solo"]

# Remove somente as colunas que existem na tabela.
colunas_existentes = [
    coluna for coluna in colunas_remover
    if coluna in df.columns]

df = df.drop(columns=colunas_existentes)

# =====================================================
# AJUSTE DE TIPOS DE DADOS
# =====================================================

# Conversão de data
df["data"] = pd.to_datetime(
    df["data"],
    errors="coerce")

# Colunas do tipo STRING no BigQuery
colunas_string = [
    "horario",
    "dia_semana",
    "sigla_uf",
    "id_ocorrencia",
    "id_veiculo",
    "id_pessoa",
    "causa_principal",
    "ordem_tipo_acidente",
    "tipo_veiculo",
    "marca",
    "sexo",
    "estado_fisico"]

# Padronização para string
for coluna in colunas_string:
    df[coluna] = df[coluna].astype("string")

# Colunas inteiras
colunas_inteiras = [
    "ano",
    "ano_fabricacao_veiculo",
    "idade"]

for coluna in colunas_inteiras:
    df[coluna] = df[coluna].astype("Int64")

# Conferência
print(df.dtypes)

# =====================================================
# SALVAMENTO DO DATASET LIMPO (READY)
# =====================================================
# O dataset final é salvo em CSV para uso em BI,
# análises exploratórias ou ingestão em outros sistemas.
# =====================================================

OUTPUT_PATH = (
    r"C:\Users\Lenovo\OneDrive\Área de Trabalho\Programação"
    r"\Projeto\data\ready\tb_pessoa_causa_tipo_ready.csv")
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

print(">>> Salvando dataset limpo")

df.to_csv(OUTPUT_PATH, index=False)

print("Arquivo salvo com sucesso:")
print(OUTPUT_PATH)
print(f"Linhas finais: {len(df)}")
print(f"Colunas finais: {df.shape[1]}")

# =====================================================
# CONSIDERAÇÕES FINAIS
# =====================================================
print("\n>>> Pipeline concluído")
print("- Dataset limpo e padronizado")
print("- Rastreabilidade preservada (value_original)")
print("- Pronto para BI, análises e modelos")
print("- Padrão profissional raw → ready aplicado")
