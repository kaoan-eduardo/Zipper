import os
import time
import zipfile
from typing import Callable


def listar_arquivos_com_tamanho(pasta_origem: str):
    arquivos = []
    total_bytes = 0

    for root_dir, dirs, files in os.walk(pasta_origem):
        for nome_arquivo in files:
            caminho_completo = os.path.join(root_dir, nome_arquivo)
            caminho_relativo = os.path.relpath(caminho_completo, pasta_origem)
            caminho_relativo = caminho_relativo.replace("\\", "/")
            tamanho = os.path.getsize(caminho_completo)

            arquivos.append((caminho_completo, caminho_relativo, tamanho))
            total_bytes += tamanho

    return arquivos, total_bytes


def compactar_pasta_com_progresso(
    pasta_origem: str,
    caminho_zip: str,
    callback_progresso: Callable[[int, int, float], None] | None = None,
    cancelar_callback: Callable[[], bool] | None = None,
    tamanho_bloco: int = 1024 * 1024,
):
    arquivos, total_bytes = listar_arquivos_com_tamanho(pasta_origem)
    processados = 0
    inicio = time.time()

    with zipfile.ZipFile(caminho_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for root_dir, dirs, files in os.walk(pasta_origem):
            caminho_rel_dir = os.path.relpath(root_dir, pasta_origem).replace("\\", "/")

            if caminho_rel_dir != "." and not files and not dirs:
                zf.writestr(caminho_rel_dir + "/", "")

        for caminho_completo, caminho_relativo, _ in arquivos:
            if cancelar_callback and cancelar_callback():
                raise Exception("CANCELADO")

            zinfo = zipfile.ZipInfo(caminho_relativo)
            zinfo.compress_type = zipfile.ZIP_DEFLATED

            with open(caminho_completo, "rb") as origem, zf.open(zinfo, "w") as destino_zip:
                while True:
                    if cancelar_callback and cancelar_callback():
                        raise Exception("CANCELADO")

                    bloco = origem.read(tamanho_bloco)
                    if not bloco:
                        break

                    destino_zip.write(bloco)
                    processados += len(bloco)

                    if callback_progresso:
                        decorrido = max(time.time() - inicio, 0.001)
                        velocidade = processados / decorrido
                        restante = max(total_bytes - processados, 0)
                        eta = restante / velocidade if velocidade > 0 else 0
                        callback_progresso(processados, total_bytes, eta)


def validar_zip(caminho_zip: str) -> bool:
    with zipfile.ZipFile(caminho_zip, "r") as zf:
        return zf.testzip() is None