def ultima_fila_lcs(texto1, texto2):
    # calcula solo la ultima fila de la tabla usando dos filas en memoria
    n = len(texto2)
    fila_ant = [0] * (n + 1)
    fila_act = [0] * (n + 1)

    for letra1 in texto1:
        for j in range(1, n + 1):
            if letra1 == texto2[j - 1]:
                fila_act[j] = fila_ant[j - 1] + 1
            else:
                if fila_ant[j] > fila_act[j - 1]:
                    fila_act[j] = fila_ant[j]
                else:
                    fila_act[j] = fila_act[j - 1]
        # copiamos la fila actual a la anterior para la siguiente vuelta
        fila_ant = list(fila_act)

    return fila_ant


def lcs_hirschberg(texto1, texto2):
    m = len(texto1)
    n = len(texto2)

    # casos base cuando una cadena es vacia o tiene solo 1 letra
    if m == 0 or n == 0:
        return ""
    if m == 1:
        if texto1[0] in texto2:
            return texto1[0]
        return ""
    if n == 1:
        if texto2[0] in texto1:
            return texto2[0]
        return ""

    # dividimos texto1 por la mitad
    mitad = m // 2
    izq_x = texto1[:mitad]
    der_x = texto1[mitad:]

    # puntuaciones hacia delante y hacia atras
    score_izq = ultima_fila_lcs(izq_x, texto2)
    score_der = ultima_fila_lcs(der_x[::-1], texto2[::-1])

    # buscamos el punto optimo de corte en texto2
    max_suma = -1
    corte_y = 0
    for j in range(n + 1):
        suma = score_izq[j] + score_der[n - j]
        if suma > max_suma:
            max_suma = suma
            corte_y = j

    # resolvemos cada mitad por separado y juntamos resultados
    parte1 = lcs_hirschberg(izq_x, texto2[:corte_y])
    parte2 = lcs_hirschberg(der_x, texto2[corte_y:])

    return parte1 + parte2


if __name__ == "__main__":
    p1 = "INFORMÁTICA"
    p2 = "MATEMÁTICAS"
    salida = lcs_hirschberg(p1, p2)
    print("Cadena 1:", p1)
    print("Cadena 2:", p2)
    print("LCS:", salida, "- Longitud:", len(salida))
