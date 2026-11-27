def buscar(palabra1, palabra2):
    # Si alguna palabra se queda sin letras, terminamos
    if palabra1 == "" or palabra2 == "":
        return ""

    # Si la última letra de las dos palabras es igual, la guardamos
    if palabra1[-1] == palabra2[-1]:
        return buscar(palabra1[:-1], palabra2[:-1]) + palabra1[-1]

    # Si son distintas, probamos quitar una letra de cada lado
    clon1 = buscar(palabra1[:-1], palabra2)
    clon2 = buscar(palabra1, palabra2[:-1])

    # Devolvemos la más larga
    if len(clon1) > len(clon2):
        return clon1
    else:
        return clon2


# --- AQUÍ PROBAMOS EL PROGRAMA CON DOS CADENAS INVENTADAS POR NOSOTROS ---
cadena1 = "INFORMÁTICA"
cadena2 = "MATEMÁTICAS"

resultado = buscar(cadena1, cadena2)

print("Cadena 1:", cadena1)
print("Cadena 2:", cadena2)
print("Subsecuencia común más larga:", resultado)
print("Longitud:", len(resultado))