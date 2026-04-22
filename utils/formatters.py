def formatar_tamanho(valor: int) -> str:
    if valor < 1024:
        return f"{valor} B"
    if valor < 1024 ** 2:
        return f"{valor / 1024:.2f} KB"
    if valor < 1024 ** 3:
        return f"{valor / (1024 ** 2):.2f} MB"
    return f"{valor / (1024 ** 3):.2f} GB"


def formatar_tempo(segundos: float) -> str:
    segundos = max(int(segundos), 0)

    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    segundos_restantes = segundos % 60

    if horas > 0:
        return f"{horas}h {minutos}min {segundos_restantes}s"
    if minutos > 0:
        return f"{minutos}min {segundos_restantes}s"
    return f"{segundos_restantes}s"