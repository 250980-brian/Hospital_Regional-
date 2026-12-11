class Paciente:
    def __init__(self, id_paciente, nombre, prioridad, dias_estancia=1, diagnostico="Evaluación general"):
        self.id_paciente = int(id_paciente)
        self.nombre = nombre
        self.prioridad = int(prioridad)  # 1 = crítica, 5 = leve
        self.dias_estancia = int(dias_estancia)
        self.diagnostico = diagnostico
        self.ubicacion_cama = None

    def __str__(self):
        cama = f"P{self.ubicacion_cama[0]}-H{self.ubicacion_cama[1]}" if self.ubicacion_cama else "Sin cama"
        return (
            f"[ID:{self.id_paciente}] {self.nombre} | Prioridad:{self.prioridad} | "
            f"Días:{self.dias_estancia} | {cama} | {self.diagnostico}"
        )


class MedicoGuardia:
    def __init__(self, codigo, nombre, especialidad):
        self.codigo = codigo
        self.nombre = nombre
        self.especialidad = especialidad

    def __str__(self):
        return f"({self.codigo}) Dr/a. {self.nombre} - {self.especialidad}"


class InsumoQuirurgico:
    def __init__(self, lote, nombre):
        self.lote = lote
        self.nombre = nombre

    def __str__(self):
        return f"Lote {self.lote}: {self.nombre}"