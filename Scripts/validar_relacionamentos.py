# Este código valida os relacionamentos entre as coleções do MongoDB.
from Config.database import db, client


COLECOES = {
    "regioes": db["regioes"],
    "linhas": db["linhas"],
    "veiculos": db["veiculos"],
    "viagens": db["viagens"],
    "ocorrencias": db["ocorrencias"]
}


def validar_referencias(
    colecao_origem,
    campo,
    colecao_destino,
    campo_destino="_id"
):
    """
    Verifica se as referências de uma coleção de origem
    existem na coleção de destino.

    Valores nulos são desconsiderados.
    """

    referencias = colecao_origem.distinct(campo)

    referencias = [
        referencia
        for referencia in referencias
        if referencia is not None
    ]

    existentes = set(
        colecao_destino.distinct(campo_destino)
    )

    inexistentes = [
        referencia
        for referencia in referencias
        if referencia not in existentes
    ]

    return len(referencias), inexistentes


try:
    print("=" * 60)
    print("VALIDAÇÃO DO BANCO DE DADOS - DATACITY")
    print("=" * 60)

    # 1. Quantidade de documentos

    print("\n1. QUANTIDADE DE DOCUMENTOS")

    for nome, colecao in COLECOES.items():
        total = colecao.count_documents({})
        print(f"{nome}: {total} documentos")

    # 2. Relacionamentos que serão verificados

    relacionamentos = [
        ("linhas", "regiao_id", "regioes"),
        ("veiculos", "linha_id", "linhas"),
        ("viagens", "linha_id", "linhas"),
        ("viagens", "veiculo_id", "veiculos"),
        ("viagens", "regiao_id", "regioes"),
        ("viagens", "ocorrencia_id", "ocorrencias"),
        ("ocorrencias", "viagem_id", "viagens"),
        ("ocorrencias", "linha_id", "linhas")
    ]

    print("\n2. VALIDAÇÃO DOS RELACIONAMENTOS")

    total_relacionamentos = 0
    total_referencias_invalidas = 0

    for origem, campo, destino in relacionamentos:

        quantidade, inexistentes = validar_referencias(
            COLECOES[origem],
            campo,
            COLECOES[destino]
        )

        total_relacionamentos += 1
        total_referencias_invalidas += len(inexistentes)

        print(f"\nRelacionamento: {origem}.{campo} -> {destino}._id")
        print(f"Referências distintas: {quantidade}")
        print(f"Referências inexistentes: {len(inexistentes)}")

        if inexistentes:
            print("Exemplos de referências inválidas:")
            print(inexistentes[:10])
        else:
            print("Relacionamento validado com sucesso!")

    # 3. Resultado final

    print("\n" + "=" * 60)
    print("RESULTADO FINAL")
    print("=" * 60)

    print(f"Relacionamentos verificados: {total_relacionamentos}")
    print(f"Referências inválidas: {total_referencias_invalidas}")

    if total_referencias_invalidas == 0:
        print("\nTodos os relacionamentos foram validados!")
    else:
        print("\nATENÇÃO: Foram encontradas referências inválidas.")
        raise RuntimeError(
            "A validação de integridade encontrou referências inexistentes."
        )

except Exception as erro:
    print("\nErro durante a validação:")
    print(erro)
    raise

finally:
    client.close()