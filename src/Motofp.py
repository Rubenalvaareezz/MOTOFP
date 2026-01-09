from collections import defaultdict
import csv

from datetime import datetime
from typing import Counter, NamedTuple
Piloto=NamedTuple("Piloto", [("nombre", str),("escuderia", str)])
CarreraFP=NamedTuple("CarreraFP",[
            ("fecha_hora",datetime),
            ("circuito",str),
            ("pais",str),
            ("seco",bool), # True si el asfalto estuvo seco, False si estuvo mojado
            ("tiempo",float),
            ("podio", list[Piloto])])

def lee_carreras(filename: str) -> list[CarreraFP]:
    with open(filename, encoding="utf-8") as f:
        lector = csv.reader(f, delimiter=",")
        next(lector)
        lista_final = []
        for fecha_hora, circuito, pais, seco, tiempo,Nombre_ganador, marca_ganador, Nombre_segundo_ganador, marca_segundo_ganador, nombre_tercero_ganador, marca_tercero_ganador in lector:
            fecha_hora = datetime.strptime(fecha_hora, "%Y-%m-%d %H:%M")
            seco = parsea_seco(seco)
            tiempo = float(tiempo)
            p1 = Piloto(Nombre_ganador, marca_ganador)
            p2 = Piloto(Nombre_segundo_ganador, marca_segundo_ganador)
            p3= Piloto(nombre_tercero_ganador,marca_tercero_ganador)
            podio = [p1,p2,p3]
            tupla = CarreraFP(fecha_hora,circuito,pais,seco,tiempo,podio)
            lista_final.append(tupla)
    return lista_final
            
            
def parsea_seco(seco:str)->bool:
    if seco == "Seco":
        seco = True
    else:
        seco = False
    return seco

#Ejercicio 2
def maximo_dias_sin_ganar(carreras: list[CarreraFP], nombre_piloto: str)-> int:
    lista_fechas = []
    for c in carreras:
        if c.podio[0].nombre == nombre_piloto:
            lista_fechas.append(c.fecha_hora)
    if len(lista_fechas) < 2:
        return None
    max_dias = 0
    for i in range(len(lista_fechas)-1):
        diferencia = lista_fechas[i+1] - lista_fechas[i]
        dias = diferencia.days
        if dias > max_dias:
            max_dias = dias
    return max_dias

#Ejercicio 3
def piloto_mas_podios_por_circuito(carreras: list[CarreraFP]) ->dict[str,str]:
    conteo_por_circuito = defaultdict(Counter)
    for e in carreras:
        for c in e.podio:
            conteo_por_circuito[e.circuito][c.nombre] +=1
    diccionario = {}
    for circuito, contador_pilotos in conteo_por_circuito.items():
        piloto_top = contador_pilotos.most_common(1)[0][0]
        diccionario[circuito] = piloto_top
    return diccionario

#Ejercicio 4
def escuderias_con_solo_un_piloto(carreras: list[CarreraFP]) ->list[str]:
    diccionario = defaultdict(set)
    for e in carreras:
        for c in e.podio:
            diccionario[c.escuderia].add(c.nombre)      
    resultado = []
    for escuderia, nombre in diccionario.items():
        if len(nombre) == 1:
            resultado.append(escuderia)
    return resultado

#Ejercicio 5
def piloto_racha_mas_larga_victorias_consecutivas(carreras:list[CarreraFP], año: int|None = None) -> tuple[str, int]:
    carreras_filtradas = [c for c in carreras if c.fecha_hora.year == None or c.fecha_hora.year == año]
    carreras_ordenadas = sorted(carreras_filtradas, key= lambda t:t.fecha_hora)
    
    racha_actual = defaultdict(int)
    racha_max = defaultdict(int)
    
    pilotos_ganadores = {c.podio[0].nombre for c in carreras_ordenadas}
    
    for c in carreras_ordenadas:
        ganador_hoy = c.podio[0].nombre 
        racha_actual[ganador_hoy] += 1
        if racha_actual[ganador_hoy] > racha_max[ganador_hoy]:
            racha_max[ganador_hoy] = racha_actual[ganador_hoy]
        
        for piloto in pilotos_ganadores:
            if piloto != ganador_hoy:
                racha_actual[piloto] = 0
                
    if not racha_max:
        return ("", 0)

    piloto_ganador = max(racha_max, key=lambda p: racha_max[p])
    return (piloto_ganador, racha_max[piloto_ganador])

#Ejercicio6
def ultimos_ganadores_por_circuito(carreras:list[CarreraFP], n: int,estado: str) -> dict[str, list[str]]:
    dicc = defaultdict(list)
    aux = sorted(carreras, key = lambda t: t.fecha_hora, reverse=True)
    for e in aux:
        if e.seco == estado:
            ganador = e.podio[0].nombre
            dicc[e.circuito].append(ganador)
    resultado = {}
    for circuito, piloto in dicc.items():
        resultado[circuito] = piloto[:n]
    return resultado
    



    
    
    
            

