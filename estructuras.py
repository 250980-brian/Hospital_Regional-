from nodos import NodoSimple, NodoDoble


class Matriz:
    def __init__(self, filas, columnas):
        if filas <= 0 or columnas <= 0:
            raise ValueError("Las dimensiones de la matriz deben ser mayores que cero.")
        self.filas = filas
        self.columnas = columnas
        # Único espacio donde se usa list de Python de tamaño fijo inicializado con None
        self.datos = [[None for _ in range(columnas)] for _ in range(filas)]

    def _validar_limites(self, fila, col):
        if not (0 <= fila < self.filas and 0 <= col < self.columnas):
            raise IndexError(f"Coordenada ({fila}, {col}) fuera de los límites {self.filas}x{self.columnas}.")

    def asignar(self, fila, col, valor):
        self._validar_limites(fila, col)
        if self.datos[fila][col] is not None:
            raise ValueError(f"La posición ({fila}, {col}) ya está ocupada.")
        self.datos[fila][col] = valor

    def liberar(self, fila, col):
        self._validar_limites(fila, col)
        if self.datos[fila][col] is None:
            raise ValueError(f"La posición ({fila}, {col}) ya está vacía.")
        valor = self.datos[fila][col]
        self.datos[fila][col] = None
        return valor

    def obtener(self, fila, col):
        self._validar_limites(fila, col)
        return self.datos[fila][col]


class ListaSimple:
    def __init__(self):
        self.cabeza = None

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
            return
        actual = self.cabeza
        while actual.siguiente is not None:
            actual = actual.siguiente
        actual.siguiente = nuevo

    def buscar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if getattr(actual.dato, "id_paciente", None) == id_paciente:
                return actual.dato
            actual = actual.siguiente
        return None

    def contar(self):
        contador = 0
        actual = self.cabeza
        while actual is not None:
            contador += 1
            actual = actual.siguiente
        return contador

    def recorrer(self):
        elementos = []
        actual = self.cabeza
        while actual is not None:
            elementos.append(actual.dato)
            actual = actual.siguiente
        return elementos


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.actual = None

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_final(self, dato):
        nuevo = NodoDoble(dato)
        if self.cabeza is None:
            self.cabeza = self.cola = self.actual = nuevo
            return
        nuevo.anterior = self.cola
        self.cola.siguiente = nuevo
        self.cola = nuevo

    def avanzar(self):
        if self.actual and self.actual.siguiente:
            self.actual = self.actual.siguiente
        return self.actual.dato if self.actual else None

    def retroceder(self):
        if self.actual and self.actual.anterior:
            self.actual = self.actual.anterior
        return self.actual.dato if self.actual else None

    def eliminar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if getattr(actual.dato, "id_paciente", None) == id_paciente:
                dato_eliminado = actual.dato
                if actual.anterior is not None:
                    actual.anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente

                if actual.siguiente is not None:
                    actual.siguiente.anterior = actual.anterior
                else:
                    self.cola = actual.anterior

                if self.actual is actual:
                    self.actual = actual.siguiente if actual.siguiente is not None else actual.anterior

                actual.siguiente = None
                actual.anterior = None
                return dato_eliminado
            actual = actual.siguiente
        raise LookupError(f"No se encontró paciente con ID {id_paciente} en internados.")

    def contar(self):
        contador = 0
        actual = self.cabeza
        while actual is not None:
            contador += 1
            actual = actual.siguiente
        return contador


class ListaCircular:
    def __init__(self):
        self.ultimo = None
        self.turno_actual = None

    def esta_vacia(self):
        return self.ultimo is None

    def agregar(self, dato):
        nuevo = NodoSimple(dato)
        if self.ultimo is None:
            nuevo.siguiente = nuevo
            self.ultimo = nuevo
            self.turno_actual = nuevo
            return
        nuevo.siguiente = self.ultimo.siguiente
        self.ultimo.siguiente = nuevo
        self.ultimo = nuevo

    def rotar_turno(self):
        if self.turno_actual is None:
            return None
        medico = self.turno_actual.dato
        self.turno_actual = self.turno_actual.siguiente
        return medico

    def recorrer_una_vuelta(self):
        if self.ultimo is None:
            return []
        resultado = []
        primero = self.ultimo.siguiente
        actual = primero
        while True:
            resultado.append(actual.dato)
            actual = actual.siguiente
            if actual is primero:
                break
        return resultado


class Cola:
    def __init__(self, capacidad=50):
        self.frente = None
        self.final = None
        self.tamano = 0
        self.capacidad = capacidad

    def is_empty(self):
        return self.frente is None

    def is_full(self):
        return self.tamano >= self.capacidad

    def enqueue(self, dato):
        if self.is_full():
            raise OverflowError("Cola de urgencias llena (Overflow).")
        nuevo = NodoSimple(dato)
        if self.is_empty():
            self.frente = self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamano += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cola de urgencias vacía (Underflow).")
        nodo_sacado = self.frente
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        nodo_sacado.siguiente = None
        self.tamano -= 1
        return nodo_sacado.dato

    def peek(self):
        if self.is_empty():
            raise IndexError("Cola de urgencias vacía.")
        return self.frente.dato


class Pila:
    def __init__(self, capacidad=50):
        self.tope = None
        self.tamano = 0
        self.capacidad = capacidad

    def is_empty(self):
        return self.tope is None

    def is_full(self):
        return self.tamano >= self.capacidad

    def push(self, dato):
        if self.is_full():
            raise OverflowError("Pila de insumos quirúrgicos llena (Overflow).")
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo
        self.tamano += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Pila de insumos quirúrgicos vacía (Underflow).")
        nodo_sacado = self.tope
        self.tope = self.tope.siguiente
        nodo_sacado.siguiente = None
        self.tamano -= 1
        return nodo_sacado.dato

    def peek(self):
        if self.is_empty():
            raise IndexError("Pila de insumos quirúrgicos vacía.")
        return self.tope.dato