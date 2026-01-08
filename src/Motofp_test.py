from Motofp import *
ruta = "C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/PROGRAMACIIÓN/MOTOFP/data/CSV de la sesión 1"

#Ejercicio 1
ejercicio1 = lee_carreras(ruta)
print(f"El número de carreras leídas: {len(ejercicio1)}")
print(f"\n---Las dos primeras---")
for e in ejercicio1[:2]:
    print(e)
    
#Ejercicio 2
ejercicio2 = maximo_dias_sin_ganar(ejercicio1, "Marc Marquez")
print(f"Para Marc Marquez: {ejercicio2}")
ejercicio2 = maximo_dias_sin_ganar(ejercicio1, "Jorge Martin")
print(f"Para Jorge Mrtin: {ejercicio2}")