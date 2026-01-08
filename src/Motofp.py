import csv

from datetime import datetime
from typing import NamedTuple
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



