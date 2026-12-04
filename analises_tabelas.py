
"""
PROJETO: Análise Exploratória de Dados - Acidentes PRF

Objetivos:
1. Carregar as três tabelas já tratadas.
2. Criar colunas derivadas para auxiliar nas análises.
3. Realizar análises exploratórias.
4. Identificar padrões, distribuições e possíveis valores atípicos.
5. Gerar tabelas e gráficos para apresentar os resultados.
"""

# ============================================================
# 1. IMPORTAÇÃO DAS BIBLIOTECAS
# ============================================================

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# ============================================================
# 2. CONFIGURAÇÃO DOS DIRETÓRIOS
# ============================================================

# Identifica a pasta principal do projeto.
BASE_DIR = Path(__file__).resolve().parent.parent

# Diretório onde estão armazenadas as tabelas tratadas.
READY_DIR = BASE_DIR / "data" / "ready"

# Diretório onde serão salvos os resultados da análise.
OUTPUT_DIR = BASE_DIR / "resultados_eda"

# Cria a pasta de resultados caso ela ainda não exista.
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ============================================================
# 3. CARREGAMENTO DAS TABELAS
# ============================================================

# Leitura dos arquivos CSV já tratados.

df_acidentes = pd.read_csv(READY_DIR / "tb_acidente_ready.csv")
df_pessoas = pd.read_csv(READY_DIR / "tb_pessoa_ready.csv")
df_causas = pd.read_csv(READY_DIR / "tb_pessoa_causa_tipo_ready.csv")
print("Tabelas carregadas com sucesso!")

# Exibe a quantidade de registros de cada tabela.

print("\nQuantidade de registros:")
print(f"Acidentes: {len(df_acidentes)}")
print(f"Pessoas: {len(df_pessoas)}")
print(f"Causas: {len(df_causas)}")

# ============================================================
# 4. CONVERSÃO DE TIPOS PARA ANÁLISE
# ============================================================
# Converte a coluna data para o formato de data do pandas.
# Isso permite extrair mês, dia da semana e outras informações.

for df in [df_acidentes, df_pessoas, df_causas]:
    if "data" in df.columns:
        df["data"] = pd.to_datetime(
            df["data"],
            errors="coerce")

# Converte a idade para formato numérico.
# Valores que não puderem ser convertidos serão considerados nulos.

if "idade" in df_pessoas.columns:
    df_pessoas["idade"] = pd.to_numeric(
        df_pessoas["idade"],
        errors="coerce")

# ============================================================
# 5. CRIAÇÃO DE COLUNAS DERIVADAS
# ============================================================

# Cria a coluna mês a partir da data do acidente.

if "data" in df_acidentes.columns:
    df_acidentes["mes"] = df_acidentes["data"].dt.month

# Cria a coluna indicando se o acidente ocorreu no fim de semana.

if "data" in df_acidentes.columns:
    df_acidentes["fim_de_semana"] = (
        df_acidentes["data"].dt.dayofweek >= 5)

# Extrai a hora do registro para classificar o período do dia.
# A extração considera o início do horário no formato HH:MM:SS.

if "horario" in df_acidentes.columns:
    hora = pd.to_numeric(
        df_acidentes["horario"]
        .astype(str)
        .str.extract(r"^(\d{1,2}):")[0],
        errors="coerce")

    # Classifica os registros conforme o horário.

    df_acidentes["periodo_dia"] = "Não informado"
    df_acidentes.loc[
        hora.between(0, 5), "periodo_dia"
    ] = "Madrugada"
    df_acidentes.loc[
        hora.between(6, 11), "periodo_dia"
    ] = "Manhã"
    df_acidentes.loc[
        hora.between(12, 17), "periodo_dia"
    ] = "Tarde"
    df_acidentes.loc[
        hora.between(18, 23), "periodo_dia"
    ] = "Noite"

# Cria faixas etárias para facilitar a análise das pessoas envolvidas.

if "idade" in df_pessoas.columns:
    df_pessoas["faixa_etaria"] = pd.cut(
        df_pessoas["idade"],
        bins=[-1, 17, 29, 39, 49, 59, 120],
        labels=[
            "Até 17 anos",
            "18 a 29 anos",
            "30 a 39 anos",
            "40 a 49 anos",
            "50 a 59 anos",
            "60 anos ou mais"])
print("\nColunas derivadas criadas!")

# ============================================================
# 6. FUNÇÃO PARA SALVAR TABELAS E GRÁFICOS
# ============================================================
# Salva uma tabela no formato CSV.


def salvar_tabela(tabela, nome):
    caminho = OUTPUT_DIR / f"{nome}.csv"
    tabela.to_csv(caminho, encoding="utf-8-sig")
    print(f"Tabela salva: {caminho.name}")


# Salva um gráfico no formato PNG.
def salvar_grafico(nome):
    caminho = OUTPUT_DIR / f"{nome}.png"
    plt.tight_layout()
    plt.savefig(caminho, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Gráfico salvo: {caminho.name}")


# ============================================================
# 7. ANÁLISE DA TABELA DE ACIDENTES
# ============================================================

print("\n========== ANÁLISE DE ACIDENTES ==========")

# Lista das variáveis numéricas que serão analisadas.

colunas_numericas = [
    "quantidade_pessoas",
    "quantidade_mortos",
    "quantidade_feridos_leves",
    "quantidade_feridos_graves",
    "quantidade_ilesos",
    "quantidade_veiculos"]

# Considera somente as colunas existentes na tabela.

colunas_disponiveis = [
    coluna for coluna in colunas_numericas
    if coluna in df_acidentes.columns]

# Calcula estatísticas descritivas.
# Média, desvio padrão, mínimo, máximo e quartis.

if colunas_disponiveis:
    estatisticas = df_acidentes[
        colunas_disponiveis].describe().T

# Adiciona a mediana à tabela de estatísticas.
    estatisticas["mediana"] = (
        df_acidentes[colunas_disponiveis].median())
    salvar_tabela(estatisticas, "estatisticas_acidentes")

# ============================================================
# 7.1. Distribuição de acidentes por mês
# ============================================================

if "mes" in df_acidentes.columns:
    acidentes_mes = (
        df_acidentes.groupby("mes")
        .size()
        .reset_index(name="quantidade"))
    salvar_tabela(acidentes_mes, "acidentes_por_mes")
    plt.figure(figsize=(10, 5))
    plt.bar(
        acidentes_mes["mes"],
        acidentes_mes["quantidade"])

    plt.title("Quantidade de registros por mês")
    plt.xlabel("Mês")
    plt.ylabel("Quantidade de registros")
    plt.xticks(range(1, 13))
    salvar_grafico("acidentes_por_mes")

# ============================================================
# 7.2. Distribuição por período do dia
# ============================================================

if "periodo_dia" in df_acidentes.columns:
    acidentes_periodo = (
        df_acidentes["periodo_dia"]
        .value_counts()
        .reindex(
            ["Madrugada", "Manhã", "Tarde", "Noite",
             "Não informado"],
            fill_value=0)
        .reset_index())
    acidentes_periodo.columns = [
        "periodo_dia",
        "quantidade"]
    salvar_tabela(
        acidentes_periodo,
        "acidentes_por_periodo")
    plt.figure(figsize=(9, 5))
    plt.bar(
        acidentes_periodo["periodo_dia"],
        acidentes_periodo["quantidade"])
    plt.title("Registros por período do dia")
    plt.xlabel("Período")
    plt.ylabel("Quantidade de registros")
    salvar_grafico("acidentes_por_periodo")

# ============================================================
# 7.3. Distribuição por estado
# ============================================================

if "sigla_uf" in df_acidentes.columns:
    acidentes_uf = (
        df_acidentes["sigla_uf"]
        .value_counts()
        .head(10)
        .reset_index())
    acidentes_uf.columns = [
        "sigla_uf",
        "quantidade"]
    salvar_tabela(acidentes_uf, "top_10_estados")
    plt.figure(figsize=(10, 5))
    plt.bar(
        acidentes_uf["sigla_uf"],
        acidentes_uf["quantidade"])
    plt.title("10 estados com mais registros")
    plt.xlabel("Estado")
    plt.ylabel("Quantidade de registros")
    salvar_grafico("top_10_estados")

# ============================================================
# 7.4. Correlação entre variáveis numéricas
# ============================================================

if len(colunas_disponiveis) >= 2:
    correlacao = df_acidentes[
        colunas_disponiveis
    ].corr()
    salvar_tabela(correlacao, "correlacao_acidentes")
    plt.figure(figsize=(10, 7))
    plt.imshow(correlacao, cmap="coolwarm", aspect="auto")
    plt.colorbar(label="Correlação")
    plt.xticks(
        range(len(correlacao.columns)),
        correlacao.columns,
        rotation=45,
        ha="right")
    plt.yticks(
        range(len(correlacao.index)),
        correlacao.index)
    plt.title("Correlação entre variáveis de acidentes")
    salvar_grafico("correlacao_acidentes")

# ============================================================
# 8. ANÁLISE DA TABELA DE PESSOAS
# ============================================================

print("\n========== ANÁLISE DE PESSOAS ==========")

# ============================================================
# 8.1. Estatísticas de idade por estado físico
# ============================================================

if {"estado_fisico", "idade"}.issubset(df_pessoas.columns):
    idade_estado = (
        df_pessoas
        .groupby("estado_fisico", observed=True)["idade"]
        .agg(["count", "mean", "median", "std"])
        .round(2))
    salvar_tabela(
        idade_estado,
        "idade_por_estado_fisico")

# ============================================================
# 8.2. Quantidade distinta de pessoas e ocorrências
# ============================================================
# nunique() conta identificadores diferentes.
# Isso evita considerar registros repetidos como pessoas distintas.

if "id_pessoa" in df_pessoas.columns:
    total_pessoas = df_pessoas["id_pessoa"].nunique()
    print(
        f"\nQuantidade de identificadores distintos de pessoas: "
        f"{total_pessoas}")

if "id_ocorrencia" in df_pessoas.columns:
    total_ocorrencias = (
        df_pessoas["id_ocorrencia"].nunique())
    print(
        f"Quantidade de ocorrências distintas na tabela de pessoas: "
        f"{total_ocorrencias}")

# ============================================================
# 9. ANÁLISE DA TABELA DE CAUSAS E TIPOS
# ============================================================

print("\n========== ANÁLISE DE CAUSAS E TIPOS ==========")

# ============================================================
# 9.1. Tipos de acidentes mais frequentes
# ============================================================

if "tipo_acidente" in df_causas.columns:
    tipos_acidentes = (
        df_causas["tipo_acidente"]
        .value_counts()
        .head(10)
        .reset_index())
    tipos_acidentes.columns = [
        "tipo_acidente",
        "quantidade"]
    salvar_tabela(
        tipos_acidentes,
        "top_10_tipos_acidentes")
    plt.figure(figsize=(12, 6))
    plt.barh(
        tipos_acidentes["tipo_acidente"].astype(str),
        tipos_acidentes["quantidade"])
    plt.title("10 tipos de acidentes mais frequentes")
    plt.xlabel("Quantidade de registros")
    plt.ylabel("Tipo de acidente")
    plt.gca().invert_yaxis()
    salvar_grafico("top_10_tipos_acidentes")

# ============================================================
# 10. RESUMO FINAL
# ============================================================

print("\n============================================")
print("ANÁLISE EXPLORATÓRIA FINALIZADA!")
print("============================================")
print(f"\nResultados salvos em: {OUTPUT_DIR}")
print("\nVerifique a pasta resultados_eda para consultar:")
print("- Tabelas estatísticas em CSV")
print("- Gráficos em PNG")
print("- Distribuições e correlações")
print("- Análises de acidentes, pessoas e causas")
