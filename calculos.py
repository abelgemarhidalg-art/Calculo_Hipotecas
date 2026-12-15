def cuota_hipoteca(importe, tipo_anual, anios):
    """Devuelve la cuota mensual de una hipoteca (sistema francés).

    importe: dinero prestado, en euros
    tipo_anual: interés anual en % (3 significa 3 %)
    anios: duración en años
    """
    n = anios * 12
    i = tipo_anual / 100 / 12
    return importe * i / (1 - (1 + i) ** -n)                    