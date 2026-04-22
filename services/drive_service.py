import os
import time
from typing import Callable


def copiar_arquivo_com_progresso(
    origem: str,
    pasta_destino: str,
    callback_progresso: Callable[[int, int, float], None] | None = None,
    tamanho_bloco: int = 1024 * 1024,
) -> str:
    destino = os.path.join(pasta_destino, os.path.basename(origem))
    total = os.path.getsize(origem)
    enviado = 0
    inicio = time.time()

    with open(origem, "rb") as f1, open(destino, "wb") as f2:
        while True:
            chunk = f1.read(tamanho_bloco)
            if not chunk:
                break

            f2.write(chunk)
            enviado += len(chunk)

            if callback_progresso:
                decorrido = max(time.time() - inicio, 0.001)
                velocidade = enviado / decorrido
                restante = max(total - enviado, 0)
                eta = restante / velocidade if velocidade > 0 else 0
                callback_progresso(enviado, total, eta)

    return destino