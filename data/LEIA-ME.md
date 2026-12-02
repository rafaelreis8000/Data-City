
# DataCity — Documentação da Base de Dados

## 1. Apresentação

Este diretório contém os arquivos JSON utilizados pelo projeto DataCity Analytics, desenvolvido no contexto acadêmico de Ciência de Dados Aplicada à Mobilidade Urbana.

A base representa uma cidade fictícia chamada **Nova Esperança** e foi criada para permitir exercícios de armazenamento, consulta, análise exploratória e visualização de dados relacionados ao transporte público.

Todos os dados são sintéticos e não representam estatísticas oficiais de qualquer município.

## 2. Conteúdo da base de dados

A base é composta por cinco arquivos JSON, correspondentes às coleções utilizadas no MongoDB.

| Arquivo | Coleção | Quantidade de documentos | Descrição |
|---|---|---:|---|
| `regioes.json` | `regioes` | 300 | Setores territoriais sintéticos |
| `linhas.json` | `linhas` | 1.200 | Linhas e serviços de transporte |
| `veiculos.json` | `veiculos` | 5.000 | Cadastro de veículos da frota |
| `viagens.json` | `viagens` | 150.000 | Registros de viagens |
| `ocorrencias.json` | `ocorrencias` | 25.000 | Registros de ocorrências operacionais |

**Total: 181.500 documentos.**

Os volumes de linhas e veículos foram deliberadamente ampliados para permitir testes acadêmicos de armazenamento, processamento e desempenho. Portanto, não representam a estrutura de uma rede de transporte público típica.

## 3. Banco de dados

O projeto utiliza o MongoDB com o seguinte banco de dados:

```text
datacity_db
```

As cinco coleções são:

```text
datacity_db
│
├── regioes
├── linhas
├── veiculos
├── viagens
└── ocorrencias
```

## 4. Requisitos para importação

Antes de importar os arquivos, é necessário possuir:

- Python instalado;
- MongoDB Server instalado e em execução, ou uma instância do MongoDB Atlas;
- MongoDB Database Tools, incluindo o comando `mongoimport`;
- Acesso ao terminal do Windows ou ao terminal integrado do VS Code.

Os arquivos estão organizados como arrays JSON. Por isso, o parâmetro `--jsonArray` deve ser utilizado durante a importação.

## 5. Importação dos dados

### 5.1. Acessar o diretório dos arquivos

No terminal do VS Code, acesse a pasta `data`:

```bash
cd data
```

Certifique-se de que os cinco arquivos JSON estejam presentes nesse diretório.

### 5.2. Importar as coleções

Execute os comandos abaixo na ordem indicada:

**1. Regiões**

```bash
mongoimport --uri="mongodb://localhost:27017" --db=datacity_db --collection=regioes --file=regioes.json --jsonArray
```

**2. Linhas**

```bash
mongoimport --uri="mongodb://localhost:27017" --db=datacity_db --collection=linhas --file=linhas.json --jsonArray
```

**3. Veículos**

```bash
mongoimport --uri="mongodb://localhost:27017" --db=datacity_db --collection=veiculos --file=veiculos.json --jsonArray
```

**4. Ocorrências**

```bash
mongoimport --uri="mongodb://localhost:27017" --db=datacity_db --collection=ocorrencias --file=ocorrencias.json --jsonArray
```

**5. Viagens**

```bash
mongoimport --uri="mongodb://localhost:27017" --db=datacity_db --collection=viagens --file=viagens.json --jsonArray
```

A ordem prioriza a importação das entidades de referência antes dos registros de viagens.

### 5.3. Utilização do MongoDB Atlas

Caso seja utilizado o MongoDB Atlas, substitua a URI local pela connection string disponibilizada pela plataforma.

Não publique credenciais, senhas ou connection strings privadas no GitHub.

## 6. Validação da importação

Após importar os arquivos, abra o `mongosh` e selecione o banco de dados:

```javascript
use datacity_db
```

Execute as consultas abaixo para verificar a quantidade de documentos em cada coleção:

```javascript
db.regioes.countDocuments({})
db.linhas.countDocuments({})
db.veiculos.countDocuments({})
db.viagens.countDocuments({})
db.ocorrencias.countDocuments({})
```

Os resultados esperados são:

| Coleção | Documentos esperados |
|---|---:|
| `regioes` | 300 |
| `linhas` | 1.200 |
| `veiculos` | 5.000 |
| `viagens` | 150.000 |
| `ocorrencias` | 25.000 |

Se os resultados corresponderem às quantidades apresentadas, a importação estará de acordo com os volumes previstos para a base.

## 7. Relacionamentos lógicos

As coleções possuem relacionamentos estabelecidos por meio de identificadores de referência.

| Coleção de origem | Campo | Coleção de destino |
|---|---|---|
| `linhas` | `regiao_id` | `regioes._id` |
| `veiculos` | `linha_id` | `linhas._id` |
| `viagens` | `linha_id` | `linhas._id` |
| `viagens` | `veiculo_id` | `veiculos._id` |
| `viagens` | `regiao_id` | `regioes._id` |
| `viagens` | `ocorrencia_id` | `ocorrencias._id` |
| `ocorrencias` | `viagem_id` | `viagens._id` |
| `ocorrencias` | `linha_id` | `linhas._id` |

### Observações sobre os relacionamentos

- Os identificadores `_id` utilizam valores do tipo string, e não ObjectId.
- O campo `viagens.ocorrencia_id` pode apresentar valor nulo.
- Neste conjunto de dados, existe no máximo uma ocorrência associada a cada viagem.
- Os relacionamentos são lógicos e realizados por meio dos campos de referência, não por chaves estrangeiras nativas do MongoDB.

## 8. Estrutura e formatos dos dados

### Datas

Os campos `data` e `data_hora` utilizam o formato Extended JSON para representar datas:

```json
{
  "$date": "2026-01-01T12:00:00Z"
}
```

### Localizações geográficas

As localizações utilizam o padrão GeoJSON, com geometria do tipo `Point`.

As coordenadas seguem a ordem:

```text
[longitude, latitude]
```

Exemplo:

```json
{
  "type": "Point",
  "coordinates": [-45.9000, -23.2000]
}
```

### Identificadores

Os campos `_id` são strings estáveis, utilizadas para identificar os documentos e estabelecer os relacionamentos entre as coleções.

## 9. Criação de índices

Para otimizar consultas e operações geográficas, podem ser criados os seguintes índices no `mongosh`:

```javascript
use datacity_db

db.linhas.createIndex({regiao_id: 1})

db.veiculos.createIndex({linha_id: 1})

db.viagens.createIndex({data: 1})
db.viagens.createIndex({linha_id: 1, data: 1})
db.viagens.createIndex({veiculo_id: 1})
db.viagens.createIndex({ocorrencia_id: 1})

db.ocorrencias.createIndex({viagem_id: 1})
db.ocorrencias.createIndex({localizacao: "2dsphere"})

db.regioes.createIndex({geom: "2dsphere"})
```

Os índices espaciais permitem realizar consultas geográficas sobre os campos que armazenam geometrias GeoJSON.

## 10. Consultas de validação e exploração

As consultas abaixo permitem realizar verificações e obter indicadores iniciais diretamente no MongoDB.

### 10.1. Quantidade de documentos

```javascript
db.regioes.countDocuments({})
db.linhas.countDocuments({})
db.veiculos.countDocuments({})
db.viagens.countDocuments({})
db.ocorrencias.countDocuments({})
```

### 10.2. Dez linhas com maior atraso médio

```javascript
db.viagens.aggregate([
  {
    $group: {
      _id: "$linha_id",
      atraso_medio: {$avg: "$atraso_minutos"},
      total_viagens: {$sum: 1}
    }
  },
  {
    $sort: {atraso_medio: -1}
  },
  {
    $limit: 10
  }
])
```

### 10.3. Dez regiões com maior quantidade de passageiros registrados

```javascript
db.viagens.aggregate([
  {
    $group: {
      _id: "$regiao_id",
      passageiros_registrados: {$sum: "$passageiros"}
    }
  },
  {
    $sort: {passageiros_registrados: -1}
  },
  {
    $limit: 10
  }
])
```

Os resultados dessas consultas devem ser interpretados considerando a natureza sintética dos dados.

## 11. Convenções e cuidados metodológicos

Para interpretar corretamente os dados, devem ser consideradas as seguintes características:

- **Atraso:** valor igual a zero representa uma viagem sem atraso.
- **Duração realizada:** o campo `duracao_minutos` inclui o atraso registrado.
- **Duração prevista:** o campo `duracao_prevista_minutos` representa a duração-base planejada.
- **Passageiros:** o campo `passageiros` representa uma contagem sintética por viagem, não identificando pessoas únicas.
- **Avaliação:** o campo `avaliacao_media` representa uma nota sintética entre 1 e 5.
- **Situação das linhas:** algumas linhas estão suspensas no cadastro.
- **Situação dos veículos:** veículos podem estar registrados como em manutenção. Esse status representa um retrato cadastral, não um histórico de disponibilidade.
- **Viagens históricas:** foram geradas para linhas ativas, mas o status atual do veículo não deve ser utilizado para inferir sua situação em datas anteriores.

Os números, padrões e correlações encontrados são simulados e não devem ser utilizados para fundamentar decisões reais de planejamento ou gestão do transporte público.

## 12. Cuidados com novas importações

Evite executar repetidamente os comandos de importação sem antes verificar o conteúdo das coleções.

Como os documentos possuem identificadores `_id` estáveis, uma nova importação poderá provocar erros de identificadores duplicados.

Caso seja necessário reconstruir a base, verifique cuidadosamente as coleções existentes antes de executar qualquer operação de exclusão ou substituição.

---

**DataCity Analytics — Base de dados sintética para estudos acadêmicos de mobilidade urbana.**