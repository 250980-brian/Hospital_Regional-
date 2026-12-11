from modelos import Paciente, MedicoGuardia, InsumoQuirurgico
from estructuras import Matriz, ListaSimple, ListaDoble, ListaCircular, Cola, Pila
from ordenamiento import ordenamiento_burbuja, quicksort


class HospitalSistema:
    def __init__(self):
        self.matriz_camas = Matriz(3, 4)  # 3 pisos x 4 habitaciones
        self.cola_urgencias = Cola(capacidad=30)
        self.internados = ListaDoble()
        self.guardias = ListaCircular()
        self.insumos = Pila(capacidad=30)
        self.altas = ListaSimple()

    def precargar_datos(self):
        # 10 pacientes precargados distribuidos entre urgencias, internados y altas
        pacientes_iniciales = [
            Paciente(101, "Ana López", 1, 4, "Apendicitis aguda"),
            Paciente(102, "Carlos Pérez", 2, 2, "Fractura de fémur"),
            Paciente(103, "Lucía Gómez", 3, 5, "Neumonía"),
            Paciente(104, "Diego Ruiz", 1, 1, "Trauma craneal leve"),
            Paciente(105, "Sofía Castro", 4, 3, "Observación clínica"),
            Paciente(106, "Mateo Díaz", 2, 6, "Colecistitis"),
            Paciente(107, "Valeria Ortiz", 3, 2, "Crisis asmática"),
            Paciente(108, "Jorge Vargas", 5, 1, "Curación postoperatoria"),
            Paciente(109, "Elena Morales", 2, 7, "Infección renal"),
            Paciente(110, "Pablo Mendoza", 4, 2, "Cefalea intensa"),
        ]

        # 4 internados en matriz + lista doble
        camas_iniciales = [(0, 0), (0, 1), (1, 0), (2, 2)]
        for idx in range(4):
            p = pacientes_iniciales[idx]
            f, c = camas_iniciales[idx]
            p.ubicacion_cama = (f, c)
            self.matriz_camas.asignar(f, c, p)
            self.internados.insertar_final(p)

        # 4 en cola de urgencias
        for idx in range(4, 8):
            self.cola_urgencias.enqueue(pacientes_iniciales[idx])

        # 2 en bitácora de altas
        for idx in range(8, 10):
            p = pacientes_iniciales[idx]
            p.ubicacion_cama = None
            self.altas.insertar_final(p)

        # Médicos en guardia circular
        self.guardias.agregar(MedicoGuardia("M01", "Laura Ríos", "Urgencias"))
        self.guardias.agregar(MedicoGuardia("M02", "Héctor Silva", "Cirugía"))
        self.guardias.agregar(MedicoGuardia("M03", "Nadia Cruz", "Medicina Interna"))
        self.guardias.agregar(MedicoGuardia("M04", "Raúl León", "Traumatología"))

        # Insumos quirúrgicos en pila
        self.insumos.push(InsumoQuirurgico("L-01", "Kit de sutura estéril"))
        self.insumos.push(InsumoQuirurgico("L-02", "Gasas quirúrgicas"))
        self.insumos.push(InsumoQuirurgico("L-03", "Guantes de nitrilo"))
        self.insumos.push(InsumoQuirurgico("L-04", "Instrumental de curación"))

    def mostrar_matriz_camas(self):
        print("\n--- MATRIZ DE CAMAS (Pisos x Habitaciones) ---")
        for f in range(self.matriz_camas.filas):
            fila_texto = f"Piso {f}: "
            for c in range(self.matriz_camas.columnas):
                pac = self.matriz_camas.obtener(f, c)
                celda = f"[ID:{pac.id_paciente} {pac.nombre[:8]}]" if pac else "[   LIBRE   ]"
                fila_texto += celda + " "
            print(fila_texto)

    def admitir_desde_urgencias(self, fila, col):
        paciente = self.cola_urgencias.dequeue()
        medico_asignado = self.guardias.rotar_turno()
        insumo_usado = self.insumos.pop() if not self.insumos.is_empty() else None

        paciente.ubicacion_cama = (fila, col)
        self.matriz_camas.asignar(fila, col, paciente)
        self.internados.insertar_final(paciente)

        print(f"\nAdmisión exitosa -> {paciente}")
        if medico_asignado:
            print(f"Guardia en turno rotada a: {medico_asignado}")
        if insumo_usado:
            print(f"Insumo retirado de pila: {insumo_usado}")

    def dar_de_alta(self, id_paciente):
        paciente = self.internados.eliminar_por_id(id_paciente)
        if paciente.ubicacion_cama is not None:
            f, c = paciente.ubicacion_cama
            self.matriz_camas.liberar(f, c)
            paciente.ubicacion_cama = None
        self.altas.insertar_final(paciente)
        print(f"\nAlta registrada en bitácora simple -> {paciente.nombre} (ID:{paciente.id_paciente})")

    def obtener_internados_como_arreglo(self):
        total = self.internados.contar()
        arr = [None for _ in range(total)]
        actual = self.internados.cabeza
        i = 0
        while actual is not None:
            arr[i] = actual.dato
            actual = actual.siguiente
            i += 1
        return arr

    def generar_reporte_ordenado(self, algoritmo, criterio):
        datos = self.obtener_internados_como_arreglo()
        if len(datos) == 0:
            print("\nNo hay pacientes internados para ordenar.")
            return
        if algoritmo == "burbuja":
            ordenados = ordenamiento_burbuja(datos, criterio)
        elif algoritmo == "quicksort":
            ordenados = quicksort(datos, criterio)
        else:
            raise ValueError("Algoritmo no soportado.")

        print(f"\n--- REPORTE ORDENADO ({algoritmo.upper()} por {criterio}) ---")
        for item in ordenados:
            print(item)


def menu():
    sistema = HospitalSistema()
    sistema.precargar_datos()

    while True:
        print("\n=== HOSPITAL REGIONAL - SISTEMA DE GESTIÓN ===")
        print("1. Ver matriz de camas")
        print("2. Registrar nuevo paciente en cola de urgencias")
        print("3. Admitir siguiente paciente de urgencias a cama (flujo conectado)")
        print("4. Navegar lista doble de internados (siguiente / anterior)")
        print("5. Dar de alta a paciente internado (libera cama -> lista simple)")
        print("6. Ver guardias médicas circulares y rotar turno")
        print("7. Gestionar pila de insumos quirúrgicos (ver tope / agregar)")
        print("8. Generar reporte ordenado (Burbuja / Quicksort)")
        print("9. Ver bitácora simple de altas")
        print("0. Salir")

        try:
            opcion = input("Elige una opción: ").strip()
            if opcion == "1":
                sistema.mostrar_matriz_camas()
            elif opcion == "2":
                pid = int(input("ID paciente: "))
                nombre = input("Nombre: ").strip()
                prio = int(input("Prioridad (1 crítica .. 5 leve): "))
                diag = input("Diagnóstico: ").strip() or "Urgencia general"
                pac = Paciente(pid, nombre, prio, dias_estancia=1, diagnostico=diag)
                sistema.cola_urgencias.enqueue(pac)
                print("Paciente encolado en urgencias.")
            elif opcion == "3":
                f = int(input("Piso (fila): "))
                c = int(input("Habitación (columna): "))
                sistema.admitir_desde_urgencias(f, c)
            elif opcion == "4":
                if sistema.internados.esta_vacia():
                    print("No hay pacientes internados.")
                else:
                    actual_dato = sistema.internados.actual.dato if sistema.internados.actual else None
                    print("Actual:", actual_dato)
                    mov = input("Mover (s = siguiente, a = anterior, enter = salir): ").strip().lower()
                    if mov == "s":
                        print("Siguiente:", sistema.internados.avanzar())
                    elif mov == "a":
                        print("Anterior:", sistema.internados.retroceder())
            elif opcion == "5":
                pid = int(input("ID del paciente a dar de alta: "))
                sistema.dar_de_alta(pid)
            elif opcion == "6":
                for m in sistema.guardias.recorrer_una_vuelta():
                    print(" ", m)
                rot = input("¿Rotar turno actual? (s/n): ").strip().lower()
                if rot == "s":
                    print("Turno rotado ->", sistema.guardias.rotar_turno())
            elif opcion == "7":
                if sistema.insumos.is_empty():
                    print("Pila vacía.")
                else:
                    print("Tope actual:", sistema.insumos.peek())
                ins = input("Nuevo insumo a apilar (enter para omitir): ").strip()
                if ins:
                    lote = input("Código de lote: ").strip() or "L-NEW"
                    sistema.insumos.push(InsumoQuirurgico(lote, ins))
                    print("Insumo apilado.")
            elif opcion == "8":
                alg = input("Algoritmo (burbuja / quicksort): ").strip().lower()
                crit = input("Criterio (id / prioridad / dias): ").strip().lower()
                sistema.generar_reporte_ordenado(alg, crit)
            elif opcion == "9":
                print("\n--- BITÁCORA DE ALTAS (LISTA SIMPLE) ---")
                for p in sistema.altas.recorrer():
                    print(" ", p)
            elif opcion == "0":
                print("Cerrando sistema...")
                break
            else:
                print("Opción inválida.")
        except Exception as e:
            print(f"[Error]: {e}")


if __name__ == "__main__":
    menu()