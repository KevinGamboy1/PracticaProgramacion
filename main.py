from metodos import Metodos

def main():
    estudiantes, notas = Metodos.ingresar_datos()

    estudiantes_notas = Metodos.asociar_estudiantes_notas(estudiantes, notas)
    promedio = Metodos.calcular_promedio(
        Metodos.obtener_notas(estudiantes_notas)
    )

    print("\nListado de estudiantes y notas:")
    print(Metodos.formatear_vertical(estudiantes_notas))

    print("Promedio general del curso:")
    print(promedio)

if __name__ == "__main__":
    main()
