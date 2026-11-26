"""El Quijote (dominio público): texto, palabras y las dos partes."""
import re

texto = open("quijote.txt", encoding="utf-8").read()
corte = texto.index("Segunda parte del ingenioso caballero")
parte1, parte2 = texto[:corte], texto[corte:]     # 1605 y 1615

def palabras(t):
    """Palabras en minúsculas y signos de puntuación, en orden."""
    return re.findall(r"[a-záéíóúüñ]+|[.,;:¡!¿?]", t.lower())
