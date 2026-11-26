"""Modelo de lenguaje de n-gramas: cuenta qué palabra sigue a cada
contexto de n-1 palabras en la primera parte del Quijote."""
from collections import Counter, defaultdict
from quijote import parte1, palabras

tokens = palabras(parte1)
def contar(n):
    tabla = defaultdict(Counter)
    for i in range(len(tokens) - n + 1):
        tabla[tuple(tokens[i:i + n - 1])][tokens[i + n - 1]] += 1
    return tabla

def siguiente(tablas, t, rng):
    """Elige la siguiente palabra; si el contexto nunca se vio, usa
    uno más corto (retroceso)."""
    for k in range(len(tablas), 0, -1):
        sig = tablas[k - 1].get(tuple(t[len(t) - k + 1:]) if k > 1
                                else ())
        if sig:
            w = list(sig)
            f = [sig[x] for x in w]
            return w[rng.choice(len(w), p=[x / sum(f) for x in f])]
