import textwrap
from elec import d, fuentes

nombre = {"carbon": "el carbón", "gas": "el gas", "solar": "la solar",
          "petroleo": "el petróleo", "nuclear": "la nuclear",
          "hidraulica": "la hidráulica", "eolica": "la eólica",
          "otras_renovables": "otras renovables"}
def resumen(pais, desde, hasta):
    s = d[d.pais == pais].set_index("anio")
    a, b = s.loc[desde], s.loc[hasta]
    cambio = {f: b["pct_" + f] - a["pct_" + f] for f in fuentes}
    sube, baja = max(cambio, key=cambio.get), min(cambio,
                                                  key=cambio.get)
    top = max(fuentes, key=lambda f: b[f])
    var = 100 * (b.generacion / a.generacion - 1)
    return (f"En {hasta}, {pais} generó {b.generacion:.0f} TWh, "
            f"un {var:+.0f} % respecto a {desde}. La primera fuente "
            f"fue {nombre[top]} ({b['pct_' + top]:.1f} %). La que "
            f"más ganó peso fue {nombre[sube]} "
            f"({cambio[sube]:+.1f} puntos) y la que más perdió, "
            f"{nombre[baja]} ({cambio[baja]:+.1f} puntos). Las "
            f"renovables pasaron del {a.pct_renovable:.1f} % al "
            f"{b.pct_renovable:.1f} %.")
if __name__ == "__main__":       # solo al ejecutar este listado
    for p in ["España", "Polonia"]:
        print(textwrap.fill(resumen(p, 2015, 2025), 66), "\n")
