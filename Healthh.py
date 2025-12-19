import random
import time

# Umbral mínimo para activar la prótesis
UMBRAL = 50


while True:
    señal_muscular = random.randint(0, 100)
    print("Señal EMG:", señal_muscular)

    if señal_muscular > UMBRAL:
        print(" Mano biónica: CERRAR")
    else:
        print(" Mano biónica: ABRIR")

    #time.sleep()

