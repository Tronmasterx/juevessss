calificaciones = [10, 7, 5, 9, 6]
aprobados = 0

for c in calificaciones:
    if c >= 6:
        aprobados += 1

print("Aprobados:", aprobados)


producto = {"nombre": "Laptop", "precio": 15000, "stock": 5}

for clave, valor in producto.items():
    print(clave, ":", valor)


ips = ["192.168.1.1", "10.0.0.5", "203.0.113.45"]

for ip in ips:
    if ip.startswith("203"):
        print("🚨 IP externa sospechosa:", ip)

distancia = 100  # cm

while distancia > 30:
    print("Robot avanzando...")
    distancia -= 10  # simulación del sensor

print("Obstáculo detectado. Robot detenido.")

senal = 0

while senal < 80:
    senal += 15
    print("Leyendo señal muscular:", senal)

print("Contracción suficiente: mover prótesis")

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

    time.sleep(1)

tasa_contagio = 0.02
tasa_recuperacion = 0.1
    S = 990
I = 10
R = 0
dia = 0

while I > 0:
    dia += 1
    nuevos_infectados = int(0.02 * S * I / 1000)
    nuevos_recuperados = int(0.1 * I)

    S -= nuevos_infectados
    I += nuevos_infectados - nuevos_recuperados
    R += nuevos_recuperados

    print(f"Día {dia}: Infectados = {I}")

