import csv
import datetime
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
        for fecha_hora, circuito, pais, seco, tiempo,Nombre_ganador, maraca_ganador, Noombre_segundo_ganador, marca_segundo_ganador, nombre_tercero_ganador, marca_tercero_ganador in lector:
            fecha_hora = datetime.strptime(fecha_hora, "%Y-%m-%d %H:%M")
            seco = parsea_seco(seco)
            tiempo = float(tiempo)
            podio = parsea_podio(podio)
            
            
def parsea_seco(seco:str)->bool:
    if seco.lower() == seco:
        seco = True
    else:
        seco = False
    return seco

def parsea_podio(podio:str)->list[Piloto]:
    lista = []
    for p in podio:
        tupla = Piloto()