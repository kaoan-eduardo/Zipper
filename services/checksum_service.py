import hashlib


def gerar_sha256(caminho_arquivo: str, tamanho_bloco: int = 1024 * 1024) -> str:
    sha256 = hashlib.sha256()

    with open(caminho_arquivo, "rb") as f:
        while True:
            bloco = f.read(tamanho_bloco)
            if not bloco:
                break
            sha256.update(bloco)

    return sha256.hexdigest()