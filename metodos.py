from functools import reduce

class Metodos:

    @staticmethod
    def ingresar_datos(estudiantes=None, notas=None):
        estudiantes = estudiantes or []
        notas = notas or []

        nombre = input("Ingrese el nombre del estudiante (ENTER para salir): ")

        return (
            (estudiantes, notas)
            if nombre == ""
            else Metodos.ingresar_datos(
                estudiantes + [nombre],
                notas + [float(input("Ingrese la nota del estudiante: "))]
            )
        )

    @staticmethod
    def asociar_estudiantes_notas(estudiantes, notas):
        return list(zip(estudiantes, notas))

    @staticmethod
    def obtener_notas(estudiantes_notas):
        return list(map(lambda e: e[1], estudiantes_notas))

    @staticmethod
    def calcular_promedio(notas):
        return reduce(lambda a, b: a + b, notas) / len(notas) if notas else 0

    @staticmethod
    def formatear_vertical(estudiantes_notas):
        return reduce(
            lambda acc, e: acc + f"Nombre: {e[0]} | Nota: {e[1]}\n",
            estudiantes_notas,
            ""
        )
