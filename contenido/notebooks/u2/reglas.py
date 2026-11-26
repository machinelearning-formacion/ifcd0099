"""Clasificación de mensajes por palabras clave."""
import re

reglas = {  # categoría: palabras que la indican
    "devolución": ["devolver", "rota", "reembolso", "cobrado"],
    "factura":    ["factura"],
    "envío":      ["llegado", "envío", "envíos", "dirección"],
    "cuenta":     ["acceder", "cuenta", "contraseña"],
    "seguridad":  ["calambre", "humo", "quema"],
}
def clasifica(m):
    m = m.lower()
    for cat, pal in reglas.items():
        if any(p in m for p in pal):
            return cat
    return "consulta general"
def procesa(m):
    return {"categoría": clasifica(m),
            "urgente": "urgente" in m.lower()
                       or clasifica(m) == "seguridad",
            "referencia": ",".join(
                re.findall(r"(?:PE|FA)-[\d-]+", m))}
