import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# CARGAR DATOS
# ==============================

archivo = input("Ingrese el nombre del archivo CSV: ")

try:
    df = pd.read_csv(archivo)
except FileNotFoundError:
    print("Error: No se encontró el archivo.")
    exit()

# ==============================
# FUNCIONES
# ==============================

def materias_reprobacion(df):
    reprobados = df[df["calificacion"] < 6]

    indice = (
        reprobados.groupby("materia").size() /
        df.groupby("materia").size()
    ) * 100

    indice = indice.sort_values(ascending=False)

    print("\n=== Índice de Reprobación por Materia ===")
    print(indice)

    indice.plot(kind="bar")
    plt.title("Índice de Reprobación por Materia")
    plt.ylabel("Porcentaje (%)")
    plt.grid(True)
    plt.show()


def promedio_carreras(df):
    promedio = df.groupby("carrera")["calificacion"].mean()
    promedio = promedio.sort_values(ascending=False)

    print("\n=== Promedio por Carrera ===")
    print(promedio)

    promedio.plot(kind="bar")
    plt.title("Promedio por Carrera")
    plt.ylabel("Promedio")
    plt.grid(True)
    plt.show()


def tendencia_semestre(df):
    promedio = df.groupby("semestre")["calificacion"].mean()

    print("\n=== Tendencia por Semestre ===")
    print(promedio)

    promedio.plot(marker="o")
    plt.title("Tendencia por Semestre")
    plt.ylabel("Promedio")
    plt.grid(True)
    plt.show()


def riesgo_academico(df):
    promedio = df.groupby("id_estudiante")["calificacion"].mean()
    riesgo = promedio[promedio < 6.5]

    print("\n=== Alumnos en Riesgo ===")
    print(riesgo if not riesgo.empty else "No hay alumnos en riesgo.")

    if not riesgo.empty:
        riesgo = riesgo.sort_values()

        riesgo.plot(kind="bar")
        plt.title("Alumnos en Riesgo Académico")
        plt.ylabel("Promedio")
        plt.axhline(6.5)
        plt.xticks(rotation=45)
        plt.grid(True)
        plt.show()


# ==============================
# MENÚ CON MATCH (SWITCH)
# ==============================

while True:
    print("\n===== ANÁLISIS ACADÉMICO =====")
    print("1. Materias con mayor reprobación")
    print("2. Carreras con mayor promedio")
    print("3. Tendencia por semestre")
    print("4. Riesgo académico")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":
            materias_reprobacion(df)
        case "2":
            promedio_carreras(df)
        case "3":
            tendencia_semestre(df)
        case "4":
            riesgo_academico(df)
        case "5":
            print("Saliendo del programa...")
            break
        case _:
            print("Opción inválida")