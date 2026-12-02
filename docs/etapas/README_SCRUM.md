
# Planejamento Scrum — DataCity Analytics

## 1. Objetivo

Organizar o desenvolvimento do DataCity Analytics em quatro Sprints, distribuídas ao longo de aproximadamente um mês, priorizando os requisitos do estudo de caso.

O projeto utiliza a metodologia Scrum como referência para planejamento, acompanhamento e validação das atividades.

O desenvolvimento tem como objeto de estudo o sistema de transporte público da cidade fictícia de Nova Esperança, utilizando dados sintéticos armazenados no MongoDB.

## 2. Planejamento das Sprints

### Sprint 1 — Planejamento e Ambiente

**Objetivo:** Preparar a estrutura técnica e definir a arquitetura orientada a objetos.

Atividades planejadas:

- [ ] Revisar o estudo de caso.
- [x] Organizar os diretórios do projeto.
- [x] Criar a documentação inicial.
- [x] Configurar o ambiente virtual Python.
- [x] Declarar as dependências utilizadas.
- [x] Configurar a conexão com o MongoDB.
- [ ] Documentar e validar integralmente os modelos de domínio.

### Sprint 2 — Banco de Dados e Consultas

**Objetivo:** Validar, importar e consultar os dados.

Atividades planejadas:

- [x] Inspecionar os arquivos JSON.
- [x] Definir o mapeamento entre campos e coleções.
- [x] Implementar os repositórios.
- [x] Importar os dados para o MongoDB.
- [x] Implementar consultas e filtros.
- [x] Implementar os serviços de acesso aos dados.
- [x] Verificar a integridade dos relacionamentos.

### Sprint 3 — Preparação e Análise

**Objetivo:** Transformar os documentos em dados analíticos confiáveis.

Atividades planejadas:

- [x] Converter documentos em DataFrames.
- [x] Verificar valores ausentes e duplicidades.
- [x] Implementar verificações de integridade referencial.
- [x] Implementar procedimentos de limpeza dos dados.
- [x] Realizar análise exploratória.
- [x] Desenvolver visualizações analíticas iniciais.
- [ ] Consolidar as respostas às perguntas de investigação.
- [ ] Documentar a interpretação dos resultados.

### Sprint 4 — Visualização e Entrega

**Objetivo:** Consolidar os resultados e demonstrar a aplicação.

Atividades planejadas:

- [ ] Criar e validar pelo menos quatro gráficos analíticos.
- [ ] Interpretar os resultados.
- [ ] Formular três recomendações fundamentadas nos resultados.
- [ ] Exportar as tabelas analíticas em CSV.
- [ ] Elaborar o notebook Jupyter.
- [ ] Elaborar o relatório técnico.
- [x] Desenvolver o dashboard interativo com Streamlit.
- [x] Desenvolver a visualização geográfica com Folium.
- [ ] Executar e documentar os testes finais.
- [ ] Preparar a apresentação final.

## 3. Acompanhamento da Execução

O acompanhamento deve registrar o estado real das atividades desenvolvidas.

As marcações de conclusão representam atividades implementadas e testadas durante o desenvolvimento. Os itens ainda não validados permanecem pendentes.

### Componentes implementados

- Estrutura de repositórios.
- Camada de serviços.
- Carregamento de dados para Pandas.
- Diagnóstico da qualidade dos dados.
- Verificação da integridade referencial.
- Limpeza e preparação dos dados.
- Análise exploratória.
- Visualizações com Matplotlib.
- Dashboard interativo com Streamlit.
- Mapa geográfico das regiões e ocorrências de Nova Esperança.

### Pendências de entrega

- Consolidar a documentação técnica.
- Completar as análises e suas interpretações.
- Validar os entregáveis analíticos exigidos.
- Produzir o notebook e o relatório técnico.
- Organizar os testes automatizados.
- Preparar a apresentação final.

## 4. Critérios de Conclusão

Uma atividade somente deve ser considerada concluída quando:

1. Sua implementação estiver disponível no projeto.
2. Sua execução tiver sido verificada.
3. Os resultados forem compatíveis com os requisitos estabelecidos.
4. A documentação correspondente estiver atualizada, quando aplicável.

## 5. Considerações sobre o Scrum

O planejamento está organizado em quatro Sprints para facilitar a divisão do trabalho e o acompanhamento das entregas.

As atividades podem ser ajustadas conforme as necessidades identificadas durante o desenvolvimento, mantendo o registro das alterações e das evidências de validação.

O encerramento do projeto ocorrerá após a conclusão das pendências, validação dos resultados e preparação dos entregáveis acadêmicos.

---

**DataCity Analytics — Planejamento e acompanhamento do desenvolvimento.**