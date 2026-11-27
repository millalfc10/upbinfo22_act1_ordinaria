import random
import time
import tracemalloc
import csv

from lcs_recursivo import buscar as lcs_recursivo
from lcs_dinamica import lcs_dinamica
from lcs_hirschberg import lcs_hirschberg


def generar_cadenas(longitud, semilla=2026):
    # semilla fija para que las pruebas se puedan repetir siempre igual
    random.seed(semilla + longitud)
    letras = "ACGT"
    c1 = "".join(random.choice(letras) for _ in range(longitud))
    c2 = "".join(random.choice(letras) for _ in range(longitud))
    return c1, c2


def medir(funcion, c1, c2):
    # arrancamos medicion de memoria y tiempo de procesador
    tracemalloc.start()
    inicio = time.process_time()

    res = funcion(c1, c2)

    fin = time.process_time()
    _, pico_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tiempo_ms = (fin - inicio) * 1000
    memoria_kb = pico_mem / 1024
    return len(res), tiempo_ms, memoria_kb


def main():
    tamanos = [12, 16, 100, 500, 1000, 2000]
    filas = []

    print(f"{'N':<6} | {'Algoritmo':<18} | {'LCS':<5} | {'Tiempo CPU (ms)':<16} | {'Memoria Pico (KB)':<18}")
    print("-" * 75)

    for n in tamanos:
        c1, c2 = generar_cadenas(n)

        # 1. Version A: Recursiva (solo hasta N=16 porque a partir de ahi se bloquea)
        if n <= 16:
            long_a, t_a, mem_a = medir(lcs_recursivo, c1, c2)
            print(f"{n:<6} | {'A - Recursivo':<18} | {long_a:<5} | {t_a:<16.4f} | {mem_a:<18.2f}")
            filas.append([n, "Recursivo", long_a, round(t_a, 4), round(mem_a, 2)])
        else:
            print(f"{n:<6} | {'A - Recursivo':<18} | {'-':<5} | {'Timeout (>10s)':<16} | {'-':<18}")
            filas.append([n, "Recursivo", "N/A", "Timeout", "N/A"])

        # 2. Version B: Hirschberg
        long_b, t_b, mem_b = medir(lcs_hirschberg, c1, c2)
        print(f"{n:<6} | {'B - Hirschberg':<18} | {long_b:<5} | {t_b:<16.4f} | {mem_b:<18.2f}")
        filas.append([n, "Hirschberg", long_b, round(t_b, 4), round(mem_b, 2)])

        # 3. Version C: Programacion Dinamica
        long_c, t_c, mem_c = medir(lcs_dinamica, c1, c2)
        print(f"{n:<6} | {'C - Prog. Dinamica':<18} | {long_c:<5} | {t_c:<16.4f} | {mem_c:<18.2f}")
        filas.append([n, "Prog. Dinamica", long_c, round(t_c, 4), round(mem_c, 2)])

        # verificamos que todos devuelven exactamente la misma longitud
        assert long_b == long_c
        if n <= 16:
            assert long_a == long_b

        print("-" * 75)

    # exportamos a CSV para hacer facil las graficas en Excel
    with open("resultados.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["Longitud_N", "Algoritmo", "Longitud_LCS", "Tiempo_CPU_ms", "Memoria_Pico_KB"])
        writer.writerows(filas)

    print("\nListo. Resultados guardados en 'resultados.csv'.")


if __name__ == "__main__":
    main()
