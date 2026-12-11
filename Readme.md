# Sistema de Gestión — Hospital Regional (Consola en Python)

Proyecto desarrollado para la asignatura de **Tecnologías de la Información (UTXI)**, enfocado en la simulación de procesos operativos de un **Hospital Regional** mediante estructuras de datos y algoritmos de ordenamiento construidos desde cero en Python.

---

## 1. Descripción General

El sistema modela el flujo operativo de un hospital regional conectando múltiples estructuras de datos dentro de un mismo ciclo de atención:

- **Cola de Urgencias (FIFO):** Registra y atiende pacientes en orden de llegada (`enqueue`, `dequeue`, `peek`, `is_empty`).
- **Matriz de Camas (`pisos × habitaciones`):** Arreglo bidimensional fijo inicializado con `None` para administrar la ocupación física de camas, validando límites y disponibilidad.
- **Pila de Insumos Quirúrgicos (LIFO):** Controla el inventario apilable de material quirúrgico (`push`, `pop`, `peek`, `is_empty`) utilizado en la atención.
- **Lista Doblemente Enlazada (Pacientes Internados):** Permite gestionar pacientes hospitalizados, navegar paso a paso (`siguiente` / `anterior`) y dar de alta eliminando nodos en extremos o posiciones intermedias.
- **Lista Circular (Guardias Médicas):** Mantiene la rotación continua del personal de guardia (`ultimo.siguiente = primero`) mediante un puntero móvil de turno actual, evitando bucles infinitos al recorrerla.
- **Lista Simplemente Enlazada (Bitácora de Altas):** Almacena el historial de pacientes dados de alta con inserción, búsqueda por ID y recorrido lineal.
- **Métodos de Ordenamiento:** Genera reportes ordenados mediante **dos algoritmos propios** (*Burbuja* y *Quicksort*) evaluando distintos criterios (`id`, `prioridad`, `dias`).

---

## 2. Arquitectura del Proyecto

El proyecto está organizado en cinco módulos principales:

```text
├── nodos.py         # Definición de NodoSimple y NodoDoble
├── modelos.py       # Clases del dominio: Paciente, MedicoGuardia, InsumoQuirurgico
├── estructuras.py   # Implementación de Matriz, ListaSimple, ListaDoble, ListaCircular, Cola y Pila
├── ordenamiento.py  # Algoritmos propios de ordenamiento y criterios de comparación
└── main.py          # Menú interactivo de consola, precarga de datos, reportes y manejo de excepciones
```

---

## 3. Reglas de Implementación Cumplidas

- **Sin colecciones ni ordenamiento nativo para estructuras/ordenamiento:** No se utilizan listas dinámicas (`[]`, `.append()`, `.pop()`), `collections.deque`, `queue.Queue`, `.sort()` ni `sorted()` para operar las estructuras o el ordenamiento (el uso de `list` se limita exclusivamente a la matriz 2D fija inicializada con `None`).
- **Flujo conectado:** Un paciente pasa de la cola de urgencias a la matriz de camas y la lista doble de internados (consumiendo insumo quirúrgico y rotando guardia), y al darse de alta libera su cama, sale de la lista doble y pasa a la lista simple de altas.
- **Datos precargados:** Al iniciar, el programa carga automáticamente 10 pacientes distribuidos entre internados, urgencias y altas, junto con médicos de guardia e insumos quirúrgicos.
- **Manejo de errores:** Incluye validaciones de límites, estados vacíos/llenos (`Underflow` / `Overflow`) y captura de excepciones (`try/except`) en la interfaz de consola.

---

## 4. Ejecución

Desde una terminal ubicada en la carpeta del proyecto, ejecuta:

```bash
python main.py
```

---

## 5. Declaración de Uso de Inteligencia Artificial

Durante el desarrollo de este proyecto en Python (*Sistema de Gestión de Hospital Regional*), se utilizó asistencia de inteligencia artificial (Gemini) como apoyo para organizar la arquitectura modular (`nodos.py`, `modelos.py`, `estructuras.py`, `ordenamiento.py` y `main.py`), proponer estructuras base de datos y algoritmos de ordenamiento, y redactar documentación de apoyo.

Todo el código, la lógica de conexión entre estructuras, los datos de prueba, el manejo de excepciones y las pruebas de funcionamiento fueron revisados, adaptados y validados por los integrantes de la bina, quienes asumen plena responsabilidad sobre el sistema y su sustentación oral.

---

## 6. Autores / Bina

- **Integrante 1:** Jessica Gutierrez Lecona - 250910
- **Integrante 2:** Brian Isael Ramirez Cortes - 250980
- **Docente :** Norma García Romero 
- **Institución :** Universidad Tecnológica de Xicotepec de Juárez – UTXJ