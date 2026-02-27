import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Datos de n dias
datos = {
    "Dia": [],
    "Gasto": []
}
while True:
        try:
            n = int(input("¿Cuántos días quiere registrar? "))
            if n < 0:
                print("No es posible registrar cero dias.")
            else:
                break
        except ValueError:
            print("Por favor ingrese un dato valido.")

for i in range(n):
    dia = input("Ingrese el día: ")

    while True:
        try:
            gasto = int(input("Ingrese el gasto: "))
            if gasto < 0:
                print("El gasto debe de ser mayor a cero.")
            else:
                break
        except ValueError:
            print("Por favor ingrese un dato valido.")

    datos["Dia"].append(dia)
    datos["Gasto"].append(gasto)

df = pd.DataFrame(datos)

# Cálculos
gasto_promedio = df["Gasto"].mean()
gasto_maximo = df["Gasto"].max()

# Mostrar análisis
print("Gasto promedio:", gasto_promedio)
print("Gasto máximo:", gasto_maximo)

# Gráfico
sns.barplot(x="Dia", y="Gasto", data=df)
plt.title("Gastos diarios de un estudiante")
plt.show()

