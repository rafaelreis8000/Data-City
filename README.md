
# DataCity Analytics

Sistema de análise de dados de mobilidade urbana desenvolvido como projeto acadêmico. O projeto utiliza dados sintéticos de uma cidade fictícia chamada Nova Esperança para investigar o funcionamento do transporte público, identificar padrões operacionais e apresentar indicadores por meio de análises e visualizações.

## Objetivo

Analisar informações sobre regiões, linhas, veículos, viagens e ocorrências para identificar padrões relacionados à operação do transporte público e elaborar recomendações fundamentadas nos resultados.

## Funcionalidades

- Conexão e consulta ao banco de dados MongoDB;
- Organização do acesso aos dados por meio de repositórios;
- Implementação de serviços relacionados às entidades;
- Conversão dos documentos em DataFrames com Pandas;
- Verificação da qualidade e integridade dos dados;
- Limpeza e preparação dos dados;
- Análise exploratória e cálculo de indicadores;
- Geração de gráficos e visualizações;
- Dashboard interativo desenvolvido com Streamlit;
- Mapa geográfico desenvolvido com Folium;
- Preparação dos dados para análises e exportações.

## Tecnologias utilizadas

- Python
- MongoDB
- PyMongo
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Folium
- Jupyter Notebook
- Pytest

## Estrutura do projeto

```text
Data-City/
│
├── Analytics/
│   ├── __init__.py
│   ├── data_cleaner.py
│   ├── data_integrity.py
│   ├── data_loader.py
│   ├── data_quality.py
│   ├── eda.py
│   ├── relationship_quality.py
│   └── visualizations.py
│
├── Config/
│   ├── __init__.py
│   └── database.py
│
├── Dashboard/
│   ├── app.py
│   └── pages/
│       └── 1_Mapa_Geografico.py
│
├── Repositories/
│   ├── __init__.py
│   ├── base_repository.py
│   ├── linha_repository.py
│   ├── ocorrencia_repository.py
│   ├── regiao_repository.py
│   ├── veiculo_repository.py
│   └── viagem_repository.py
│
├── Services/
│   ├── __init__.py
│   ├── linha_service.py
│   ├── ocorrencia_service.py
│   ├── regiao_service.py
│   ├── veiculo_service.py
│   └── viagem_service.py
│
├── Scripts/
│   ├── importar_linhas.py
│   ├── importar_ocorrencias.py
│   ├── importar_regioes.py
│   ├── importar_veiculos.py
│   ├── importar_viagens.py
│   ├── testar_conexao.py
│   ├── testar_data_cleaner.py
│   ├── testar_data_integrity.py
│   ├── testar_data_loader.py
│   ├── testar_data_quality.py
│   ├── testar_eda.py
│   ├── testar_linha_service.py
│   ├── testar_ocorrencia_repository.py
│   ├── testar_ocorrencia_service.py
│   ├── testar_regiao_repository.py
│   ├── testar_regiao_service.py
│   ├── testar_relationship_quality.py
│   ├── testar_repository.py
│   ├── testar_veiculo_repository.py
│   ├── testar_veiculo_service.py
│   ├── testar_viagem_repository.py
│   ├── testar_viagem_service.py
│   ├── testar_visualizations.py
│   └── validar_relacionamentos.py
│
├── data/
│   ├── LEIA-ME.md
│   ├── linhas.json
│   ├── ocorrencias.json
│   ├── regioes.json
│   ├── veiculos.json
│   └── viagens.json
│
├── docs/
│   ├── README.md
│   └── etapas/
│       ├── ETAPA_01_DIAGNOSTICO_ARQUITETURA.md
│       └── README_SCRUM.md
│
├── outputs/
│   └── graficos/
│
├── src/
│   ├── __init__.py
│   ├── controllers/
│   ├── models/
│   ├── repositories/
│   ├── services/
│   └── visualizations/
│
├── .env.example
├── .gitattributes
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Banco de dados

O projeto utiliza o MongoDB, com o banco de dados `datacity_db`, organizado em cinco coleções:

| Coleção | Descrição |
|---|---|
| `regioes` | Informações das regiões da cidade |
| `linhas` | Dados das linhas de transporte |
| `veiculos` | Informações da frota |
| `viagens` | Registros das viagens |
| `ocorrencias` | Registros de ocorrências operacionais |

Os relacionamentos entre as coleções são realizados por meio de identificadores de referência.

## Instalação e configuração

### 1. Clonar o repositório

```bash
git clone https://github.com/rafaelreis8000/Data-City.git
```

### 2. Acessar a pasta do projeto

```bash
cd Data-City
```

### 3. Criar o ambiente virtual

No Windows:

```bash
python -m venv venv
```

### 4. Ativar o ambiente virtual

```bash
venv\Scripts\activate
```

### 5. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 6. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como referência.

Exemplo:

```env
MONGODB_URI=mongodb://localhost:27017/
MONGODB_DATABASE=datacity_db
```

Configure também o MongoDB e importe os dados para as cinco coleções antes de executar a aplicação.

## Execução do Dashboard

Com o ambiente virtual ativado, execute:

```bash
streamlit run Dashboard/app.py
```

O Streamlit abrirá a aplicação no navegador. A página do mapa geográfico estará disponível na navegação lateral do Dashboard.

## Documentação

A documentação complementar está disponível na pasta `docs/`.

- [Documentação geral](docs/README.md)
- [Planejamento Scrum](docs/etapas/README_SCRUM.md)
- [Diagnóstico e arquitetura](docs/etapas/ETAPA_01_DIAGNOSTICO_ARQUITETURA.md)
- [Descrição dos dados](data/LEIA-ME.md)

## Considerações sobre os dados

Os dados utilizados são sintéticos e representam uma cidade fictícia. Portanto, os indicadores e resultados obtidos têm finalidade acadêmica e demonstrativa, não representando estatísticas oficiais de uma cidade real.

Algumas variáveis representam condições específicas da simulação. Por exemplo:

- A situação dos veículos corresponde ao estado registrado no conjunto de dados, e não necessariamente ao histórico completo de cada veículo.
- A quantidade de passageiros representa registros por viagem, não necessariamente pessoas únicas.
- A duração realizada e a duração prevista devem ser analisadas separadamente.
- Os resultados e indicadores devem ser interpretados considerando as limitações dos dados sintéticos.

## Status do projeto

O projeto encontra-se em desenvolvimento. A estrutura de acesso aos dados, os serviços, os módulos de análise e as interfaces de visualização já foram implementados. As entregas de análise interpretativa e documentação final devem ser acompanhadas pelo planejamento das Sprints.

## Autor

Projeto acadêmico — DataCity Analytics.