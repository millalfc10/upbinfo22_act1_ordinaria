def lcs_dinamica(texto1, texto2):
    m = len(texto1)
    n = len(texto2)

    # matriz de ceros de (m+1) x (n+1)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # rellenamos la tabla comparando letra a letra
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if texto1[i - 1] == texto2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                if dp[i - 1][j] > dp[i][j - 1]:
                    dp[i][j] = dp[i - 1][j]
                else:
                    dp[i][j] = dp[i][j - 1]

    # reconstruimos la subsecuencia yendo hacia atras desde el final
    res = []
    i = m
    j = n
    while i > 0 and j > 0:
        if texto1[i - 1] == texto2[j - 1]:
            res.append(texto1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    res.reverse()
    return "".join(res)


if __name__ == "__main__":
    p1 = "INFORMÁTICA"
    p2 = "MATEMÁTICAS"
    salida = lcs_dinamica(p1, p2)
    print("Cadena 1:", p1)
    print("Cadena 2:", p2)
    print("LCS:", salida, "- Longitud:", len(salida))
