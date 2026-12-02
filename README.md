
# Documentação — DataCity Analytics

## 1. Apresentação

Esta pasta reúne a documentação técnica, metodológica e organizacional do projeto **DataCity Analytics**, desenvolvido para analisar dados sintéticos do sistema de transporte público da cidade fictícia de **Nova Esperança**.

A documentação tem como objetivo registrar a arquitetura do sistema, a estrutura do banco de dados, os procedimentos de desenvolvimento, as análises realizadas e os resultados obtidos.

O conteúdo deve acompanhar a implementação real do projeto, mantendo consistência entre a documentação e o código-fonte disponível no repositório.

## 2. Objetivos da Documentação

- Registrar a arquitetura e a organização do projeto.
- Descrever as tecnologias e ferramentas utilizadas.
- Documentar a estrutura e os relacionamentos do banco de dados.
- Explicar o funcionamento dos módulos de acesso e processamento dos dados.
- Registrar os procedimentos de tratamento e validação dos dados.
- Apresentar as análises exploratórias e os indicadores desenvolvidos.
- Documentar os dashboards e as visualizações.
- Registrar as etapas de desenvolvimento e as atividades realizadas.

## 3. Organização da Documentação

A documentação está organizada nas seguintes áreas:

| Diretório | Descrição |
|---|---|
| `diagramas/` | Diagramas da arquitetura e dos componentes do sistema. |
| `etapas/` | Registros das etapas de desenvolvimento e do planejamento Scrum. |

## 4. Arquitetura do Projeto

O DataCity Analytics está organizado em módulos responsáveis pelo acesso aos dados, aplicação de regras de negócio, processamento analítico e apresentação dos resultados.

### 4.1. Repositories

Responsáveis pela comunicação com as coleções do MongoDB e pela execução das operações de consulta e recuperação dos dados.

### 4.2. Services

Responsáveis por organizar as operações e regras de negócio relacionadas às entidades do sistema.

### 4.3. Analytics

Responsável pelo processamento e análise dos dados, incluindo:

- Carregamento dos dados para DataFrames.
- Diagnóstico da qualidade dos dados.
- Verificação da integridade referencial.
- Limpeza e preparação dos dados.
- Análise exploratória.
- Construção de visualizações analíticas.

### 4.4. Dashboard

Responsável pela apresentação interativa dos resultados por meio do Streamlit, incluindo:

- Indicadores gerais do transporte público.
- Filtros para exploração dos dados.
- Visualizações analíticas.
- Distribuição geográfica das regiões e ocorrências de Nova Esperança.

## 5. Banco de Dados

O projeto utiliza MongoDB como sistema de gerenciamento de banco de dados.

A base utilizada é denominada `datacity_db` e possui cinco coleções:

| Coleção | Descrição |
|---|---|
| `regioes` | Regiões territoriais da cidade fictícia. |
| `linhas` | Linhas do sistema de transporte público. |
| `veiculos` | Veículos cadastrados no sistema. |
| `viagens` | Registros das viagens realizadas. |
| `ocorrencias` | Ocorrências associadas às viagens. |

O conjunto de dados contém 181.500 documentos distribuídos entre as cinco coleções.

Os dados são sintéticos e foram estruturados para fins acadêmicos e de demonstração analítica.

## 6. Etapas do Desenvolvimento

O desenvolvimento do projeto contempla as seguintes etapas:

1. Definição do problema e dos objetivos da análise.
2. Planejamento da arquitetura e organização do projeto.
3. Configuração do ambiente de desenvolvimento.
4. Estruturação e importação dos dados no MongoDB.
5. Implementação dos repositórios.
6. Implementação dos serviços.
7. Carregamento e preparação dos dados com Pandas.
8. Diagnóstico da qualidade e integridade dos dados.
9. Análise exploratória e cálculo de indicadores.
10. Desenvolvimento das visualizações analíticas.
11. Implementação dos dashboards interativos.
12. Documentação, testes e validação dos resultados.

## 7. Metodologia de Desenvolvimento

O projeto utiliza a metodologia ágil Scrum como referência para organização e acompanhamento das atividades.

O planejamento contempla:

- Definição e priorização do backlog.
- Organização das atividades em Sprints.
- Acompanhamento do desenvolvimento.
- Validação das entregas.
- Registro dos resultados e das melhorias necessárias.

As atividades devem ser registradas conforme sua execução efetiva, evitando classificar como concluídas tarefas que ainda não foram implementadas ou validadas.

## 8. Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal do projeto. |
| MongoDB | Armazenamento dos dados. |
| PyMongo | Comunicação com o banco de dados. |
| Pandas | Manipulação e análise dos dados. |
| Matplotlib | Construção de gráficos analíticos. |
| Streamlit | Desenvolvimento dos dashboards. |
| Folium | Construção de mapas interativos. |
| Streamlit-Folium | Integração dos mapas com o Streamlit. |
| Visual Studio Code | Ambiente de desenvolvimento. |
| Git e GitHub | Controle de versão e hospedagem do código. |

## 9. Diretrizes de Documentação

Para manter a qualidade e a consistência dos registros:

- A documentação deve refletir a implementação atual.
- Os nomes de pastas, arquivos, classes e métodos devem corresponder ao código-fonte.
- Os resultados analíticos devem ser apresentados com base nos dados efetivamente processados.
- As limitações do conjunto de dados devem ser explicitadas.
- As atividades concluídas devem possuir evidências de implementação ou validação.
- As alterações relevantes na arquitetura devem ser registradas.

## 10. Considerações sobre os Dados

O DataCity Analytics utiliza dados sintéticos referentes à cidade fictícia de Nova Esperança.

Os resultados representam cenários simulados e não devem ser interpretados como estatísticas oficiais de um município real.

As análises devem considerar as características e limitações do conjunto de dados, especialmente quanto aos registros de viagens, passageiros, veículos e ocorrências.

---

**DataCity Analytics — Análise de Dados do Transporte Público de Nova Esperança.**