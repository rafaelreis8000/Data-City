
# Etapa 01 - Diagnóstico e Arquitetura

## 1. Objetivo

Compreender o problema de mobilidade urbana apresentado no estudo de caso e definir a arquitetura do DataCity Analytics, estabelecendo os requisitos e as decisões iniciais do projeto.

## 2. Diagnóstico do problema

A cidade fictícia de Nova Esperança possui aproximadamente 750 mil habitantes e enfrenta desafios relacionados à operação do transporte coletivo.

O projeto analisa dados de regiões, linhas, veículos, viagens e ocorrências para identificar padrões de atraso, distribuição da demanda, duração das viagens e possíveis problemas operacionais.

Os resultados devem apoiar recomendações fundamentadas nos dados disponíveis, sem presumir relações de causa e efeito que não tenham sido demonstradas.

## 3. Objetivos da análise

- Identificar linhas e regiões com maiores atrasos;
- Investigar os horários de maior concentração de passageiros;
- Analisar a duração das viagens e sua variação ao longo do tempo;
- Identificar as ocorrências operacionais mais frequentes;
- Investigar a associação entre atrasos e avaliações dos usuários;
- Avaliar indícios de sobrecarga considerando a capacidade de cada veículo;
- Elaborar recomendações com base nos resultados.

## 4. Requisitos funcionais

- Conectar a aplicação ao MongoDB;
- Consultar as cinco coleções do banco de dados;
- Validar a qualidade e a integridade dos dados;
- Converter os documentos em DataFrames para análise;
- Preparar e limpar os dados;
- Calcular indicadores de mobilidade;
- Realizar análise exploratória dos dados;
- Gerar pelo menos quatro gráficos;
- Disponibilizar visualizações em um Dashboard interativo;
- Apresentar informações geográficas em um mapa;
- Exportar tabelas analíticas em CSV;
- Produzir um notebook Jupyter e um relatório técnico em PDF.

## 5. Requisitos não funcionais

- Código organizado em módulos e classes;
- Configurações e credenciais mantidas fora do código-fonte;
- Tratamento de erros de conexão e inconsistências nos dados;
- Testes para funcionalidades críticas;
- Documentação atualizada durante o desenvolvimento;
- Resultados reproduzíveis sempre que possível.

## 6. Arquitetura do projeto

O DataCity Analytics utiliza uma arquitetura modular, organizada pelas seguintes responsabilidades:

- **Config:** configurações e conexão com o MongoDB;
- **Repositories:** consultas e operações de acesso às coleções;
- **Services:** operações e regras relacionadas às entidades do domínio;
- **Analytics:** carregamento, validação, integridade, limpeza, análise exploratória e visualização dos dados;
- **Dashboard:** apresentação dos indicadores e visualizações por meio do Streamlit e do Folium;
- **Scripts:** execução de rotinas auxiliares e testes.

O repositório também contém diretórios preparatórios em `src/`, destinados à organização futura de modelos, controladores e outras camadas. As implementações atuais de repositórios e serviços estão nos diretórios `Repositories/` e `Services/`.

### Fluxo geral dos dados

1. Os arquivos de origem em JSON são inspecionados;
2. Os dados são validados e importados para o MongoDB;
3. Os Repositories consultam as coleções;
4. Os Services disponibilizam operações relacionadas às entidades;
5. O módulo Analytics carrega os dados em DataFrames;
6. Os dados passam por verificações de qualidade, integridade e limpeza;
7. São realizadas análises exploratórias e calculados indicadores;
8. Os resultados são apresentados em gráficos, tabelas, Dashboard e mapa geográfico;
9. Os resultados analíticos poderão ser exportados para CSV e utilizados no relatório técnico.

## 7. Banco de dados

O banco de dados utilizado é denominado `datacity_db` e contém cinco coleções:

- `regioes`: informações das regiões da cidade;
- `linhas`: informações das linhas de transporte;
- `veiculos`: dados da frota de veículos;
- `viagens`: registros das viagens realizadas;
- `ocorrencias`: registros de ocorrências operacionais.

Os relacionamentos entre as coleções são estabelecidos por identificadores de referência. A integridade dessas referências deve ser verificada antes da realização das análises.

## 8. Decisões e cuidados metodológicos

- Utilizar dados sintéticos e registrar sua origem;
- Evitar duplicações durante importações repetidas;
- Não descartar atrasos negativos sem investigar seu significado;
- Considerar a capacidade do veículo ao avaliar lotação;
- Evitar contar a mesma viagem mais de uma vez ao relacioná-la com ocorrências;
- Documentar as regras de tratamento dos dados;
- Não interpretar correlação como causalidade;
- Diferenciar dados históricos de informações que representam apenas o estado atual;
- Considerar as limitações dos indicadores construídos a partir de dados sintéticos.

## 9. Critérios de aceite

- [x] O problema está documentado;
- [x] Os requisitos funcionais e não funcionais estão definidos;
- [x] A arquitetura inicial está registrada;
- [x] As cinco coleções do banco de dados estão identificadas;
- [x] Os principais cuidados com a qualidade dos dados estão documentados;
- [x] As decisões metodológicas estão registradas e alinhadas ao escopo do projeto.