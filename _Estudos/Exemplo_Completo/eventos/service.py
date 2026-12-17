def calcular_desconto_evento(valor, percentual):
    """Calcula o valor de inscrição com desconto (exemplo de camada service.py - Slide 3)."""
    if valor <= 0 or percentual < 0:
        return 0.0
    desconto = valor * (percentual / 100.0)
    return round(valor - desconto, 2)
