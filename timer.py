#!/usr/bin/env python3

import sys
import time

nombre_tarea = sys.argv[1]
duracion_tarea = sys.argv[2]

def cronometro(nombre_tarea, duracion_tarea):
    minutos = int(duracion_tarea)
    segundos = minutos * 60
    print(f"Comenzando la Tarea: {nombre_tarea}...")

    while segundos >= 0:
        min = segundos // 60
        seg = segundos % 60

        print(f"\rTiempo Restante: {min:02}:{seg:02}", end=" ")

        time.sleep(1)

        segundos = segundos - 1

    print(f"\nTiempo de la Tarea: \"{nombre_tarea}\" ha terminado.")

cronometro(nombre_tarea, duracion_tarea)