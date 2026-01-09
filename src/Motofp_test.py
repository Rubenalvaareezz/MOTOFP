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

#Ejericicio 3
ejercicio3 = piloto_mas_podios_por_circuito(ejercicio1)
for e in ejercicio3.items():
    print(e)
    
#Ejercicio 4
ejercicio4 = escuderias_con_solo_un_piloto(ejercicio1)
print(ejercicio4)

#Ejercicio 5
ejercicio5 = piloto_racha_mas_larga_victorias_consecutivas(ejercicio1, 2024)
print(ejercicio5)

#Ejericio 6
ejercicio6 = ultimos_ganadores_por_circuito(ejercicio1,n=2,estado=False)
for e in ejercicio6.items():
    print(e)