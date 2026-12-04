# Análise sobre acidentes no Brasil PRF

## Sobre o projeto

Este projeto foi desenvolvido com o objetivo de analisar dados públicos de acidentes de trânsito no Brasil, dividido nas seguintes partes.

Seleção dos Dados: Escolher um conjunto de dados relevante é o primeiro passo, vocês deverão identificar fontes de dados confiáveis que sejam pertinentes ao problema ou questão que desejam explorar.

Análise Exploratória: Investigar os dados para compreender suas principais características. Identificando padrões, tendências, anomalias e relacionamentos entre variáveis.

Tratamento e Preparação dos Dados: Tratamento de valores ausentes ou erros. Assim limpando e preparando os dados para garantimos uma análise seja precisa e confiável.

Visualização de Dados: Transformação desses dados em dashboard.

O projeto utiliza dados públicos disponibilizados pela Policia Rodoviária Federal por meio do Banco dos Dados.

## Dados utilizados

Foram utilizados dados públicos da **PRF / Banco dos Dados**, referentes ao **ano de 2025**.

Foram analisadas três bases:

| Ocorrência | Informações gerais sobre os acidentes |
| Pessoa | Informações sobre as pessoas envolvidas |
| Pessoa, Causa e Tipo | Informações sobre as pessoas, causa do acidente e tipo de acidente |

### Fonte dos dados

[https://basedosdados.org/dataset/d8f20719-cd6b-41cb-8386-76ed91565a78?table=f394e394-ca9f-4a4e-81cb-6bf3dea9df67]

Os dados foram disponibilizados através do portal do BigQuery no qual foi realizado o filtro dos dados referente ao ano de 2025, extração dos dados e criação de banco de dados para a exportar os dados via Python.
---

### Tratamento e preparação

Os dados passaram por etapas de:

- extração dados do BigQuery para uma tabela csv na pasta Raw.
- verificação da estrutura das bases;
- tratamento de valores ausentes;
- análise de duplicidades;
- preparação das variáveis para análise.
- extração dados limpos para a pasta Ready.

### Análise exploratória

Foram analisados aspectos como:

- distribuição de ocorrência por estado;
- evolução mensal;
- dia da semana;
- horário e turno;
- faixa etária;
- tipo de acidentes.

## Principais insights

Entre os principais padrões identificados na análise estão:

- MG apresentou a maior concentração de acidentes entre os estados analisados;
- clima com o céu claro tem a maior concentração de acidentes;
- sextas-feiras e finais de semana apresentaram maior número de ocorrências;
- pessoas do sexo masculino apresentaram maior participação nos registros analisados;
- colisão traseira apresenta maior número de casos;

## Possíveis ações

A partir dos padrões identificados, algumas ações podem ser consideradas:

- direcionamento de ações de fiscalização para períodos de maior concentração;
- desenvolvimento de campanhas educativas direcionadas aos grupos mais presentes nos registros;
- ações de conscientização voltadas à segurança de motociclistas;
- avaliação das condições de infraestrutura e sinalização em regiões com maior concentração de ocorrências;
- monitoramento contínuo dos indicadores de acidentes;

## Dashboard

O dashboard foi desenvolvido no **Looker Studio**, contendo indicadores e visualizações:

🔗 **Dashboard:** [https://datastudio.google.com/reporting/e37ce877-b89d-4a12-b115-7923571ce5e0]
