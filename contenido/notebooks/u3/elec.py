"""Datos de electricidad preparados para el análisis."""
import pandas as pd

fuentes = ["carbon", "gas", "petroleo", "nuclear", "hidraulica",
           "eolica", "solar", "otras_renovables"]
renovables = ["hidraulica", "eolica", "solar", "otras_renovables"]
d = pd.read_csv("electricidad.csv")
# la eólica que falta es lo que no suman las demás fuentes
resto = d[[f for f in fuentes if f != "eolica"]].sum(axis=1)
d["eolica"] = d.eolica.fillna(d.generacion - resto)
for f in fuentes:                          # porcentajes
    d["pct_" + f] = 100 * d[f] / d.generacion
d["pct_renovable"] = d[["pct_" + f for f in renovables]].sum(axis=1)
