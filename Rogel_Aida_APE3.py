#Trabajo Grupal Medidores
import pandas as pd

list_p = [1,1,2,2,2,3,4]
list_d = ["1A", "1B", "2A", "2B", "2C", "3A", "4A"]
list_m = ["GE","Snayder", "Siemens","Siemens","GE","Snayder","GE"]
list_c = [71,95,120,80,160,300,250]
suma = 0
for c in list_c:
    suma = suma + c

promedio = suma / len(list_c)
df = pd.DataFrame({
    "Piso": list_p,
    "Departamento": list_d,
    "Marca": list_m,
    "Consumo": list_c,
})
print("       Tabla de medidores")
print(df)

print("\nPromedio mensual de consumo:", promedio)

tabla_dep_por_piso = df.groupby("Piso")["Departamento"].apply(list).reset_index()
tabla_dep_por_piso["Cantidad de departamentos"] = tabla_dep_por_piso["Departamento"].apply(len)

print("\nDepartamentos por piso")
print(tabla_dep_por_piso)

print("Numero de medidores por marca ")
ge = 0
siemens = 0
snayder = 0
for m in list_m:
    if m == "GE":
        ge += 1
    elif m == "Siemens":
        siemens += 1
    elif m == "Snayder":
        snayder += 1

print("GE:", ge)
print("Siemens:", siemens)
print("Snayder:", snayder)

mayor = list_c[0]
pos = 0

for i in range(len(list_c)):
    if list_c[i] > mayor:
        mayor = list_c[i]
        pos = i
print("\nDepartamento de mayor consumo:")
print("Departamento:", list_d[pos])
print("Consumo:", mayor)
input("Preciona enter para salir: ")