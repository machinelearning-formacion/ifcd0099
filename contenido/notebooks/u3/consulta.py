"""Traduce preguntas sencillas a una consulta estructurada."""
import re

medidas = {"solar": "solar", "eólica": "eolica", "gas": "gas",
           "nuclear": "nuclear", "carbón": "carbon",
           "renovable": "pct_renovable", "emisiones": "gco2_kwh"}
def interpreta(pregunta, paises):
    p = pregunta.lower()
    c = {"medida": next((v for k, v in medidas.items() if k in p),
                        None),
         "anio": int(m.group()) if (m := re.search(r"\b20\d\d\b", p))
                 else None,
         "pais": next((x for x in paises if x.lower() in p), None)}
    c["operacion"] = ("maximo" if re.search(r"\bmás\b|mayor", p)
                      else "minimo" if re.search(r"menos|menor", p)
                      else "valor")
    return c
