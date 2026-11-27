# Datos de la Unidad 3

- `electricidad.csv`: generación eléctrica por fuente (TWh), demanda e intensidad de carbono
  (g CO2/kWh) de diez países europeos y la UE-27, 2000-2025. Selección de columnas del
  *Energy dataset* (versión heredada) de Our World in Data, con datos de electricidad de Ember y
  del Energy Institute. Licencia CC BY 4.0. https://github.com/owid/energy-data
  Columnas renombradas al español; sin otros cambios. La eólica de la UE-27 de 2000 a 2003 falta
  en el original; `elec.py` la imputa como se explica en la Unidad 3.
- `anscombe.csv`: datos de Anscombe, F. J. (1973). Graphs in statistical analysis. *The American
  Statistician*, 27(1), 17-21. https://doi.org/10.1080/00031305.1973.10478966 (copia de
  mwaskom/seaborn-data).
- `elec.py`, `consulta.py` y `c7_narrativa.py`: módulos auxiliares de la Unidad 3.
