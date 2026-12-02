# Este script importa os dados de regiões do arquivo JSON para a coleção regioes do MongoDB.

from pathlib import Path
from bson import json_util

from Config.database import db, client


# Define o caminho da pasta que contém os arquivos JSON
DATA_DIR = Path(__file__).resolve().parents[1] / "data"

# Define o arquivo e a coleção de destino
ARQUIVO = DATA_DIR / "regioes.json"
COLECAO = db["regioes"]

try:
    # Verifica se o arquivo existe
    if not ARQUIVO.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {ARQUIVO}"
        )

    # Impede uma nova importação em coleção já preenchida
    if COLECAO.count_documents({}) > 0:
        raise RuntimeError(
            "A coleção regioes já possui documentos. "
            "A importação foi interrompida para evitar duplicações."
        )

    # Lê o arquivo preservando os tipos BSON do Extended JSON
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        documentos = json_util.loads(arquivo.read())

    # Verifica se o conteúdo é uma lista
    if not isinstance(documentos, list):
        raise ValueError(
            "O arquivo JSON não contém uma lista de documentos."
        )

    if not documentos:
        raise ValueError(
            "O arquivo JSON está vazio."
        )

    # Define o tamanho dos lotes de importação
    tamanho_lote = 1000

    # Importa os documentos em lotes
    for inicio in range(0, len(documentos), tamanho_lote):
        lote = documentos[inicio:inicio + tamanho_lote]

        COLECAO.insert_many(lote)

        total_processado = min(
            inicio + tamanho_lote,
            len(documentos)
        )

        print(
            f"Documentos importados: {total_processado}/{len(documentos)}"
        )

    # Confirma a quantidade de documentos na coleção
    total = COLECAO.count_documents({})

    if total != len(documentos):
        raise RuntimeError(
            "A quantidade de documentos na coleção "
            "não corresponde à quantidade do arquivo."
        )

    print("\nImportação concluída com sucesso!")
    print(f"Documentos no arquivo: {len(documentos)}")
    print(f"Documentos na coleção: {total}")

except Exception as erro:
    print("\nErro durante a importação:")
    print(erro)
    raise

finally:
    # Encerra a conexão com o MongoDB
    client.close()