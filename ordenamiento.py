def obtener_clave(paciente, criterio):
    if criterio == "id":
        return paciente.id_paciente
    if criterio == "prioridad":
        return paciente.prioridad
    if criterio == "dias":
        return paciente.dias_estancia
    raise ValueError(f"Criterio de ordenamiento no válido: {criterio}")


def ordenamiento_burbuja(arreglo, criterio="id"):
    n = len(arreglo)
    copia = [arreglo[i] for i in range(n)]
    for i in range(n):
        intercambio = False
        for j in range(0, n - i - 1):
            if obtener_clave(copia[j], criterio) > obtener_clave(copia[j + 1], criterio):
                copia[j], copia[j + 1] = copia[j + 1], copia[j]
                intercambio = True
        if not intercambio:
            break
    return copia


def quicksort(arreglo, criterio="prioridad"):
    n = len(arreglo)
    copia = [arreglo[i] for i in range(n)]
    _quicksort_rec(copia, 0, n - 1, criterio)
    return copia


def _quicksort_rec(arr, bajo, alto, criterio):
    if bajo < alto:
        indice_pivote = _particionar(arr, bajo, alto, criterio)
        _quicksort_rec(arr, bajo, indice_pivote - 1, criterio)
        _quicksort_rec(arr, indice_pivote + 1, alto, criterio)


def _particionar(arr, bajo, alto, criterio):
    pivote = obtener_clave(arr[alto], criterio)
    i = bajo - 1
    for j in range(bajo, alto):
        if obtener_clave(arr[j], criterio) <= pivote:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[alto] = arr[alto], arr[i + 1]
    return i + 1