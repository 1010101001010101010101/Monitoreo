from django.shortcuts import render

def panel(request):
    dispositivos = [
        {"nombre": "Sensor Temperatura", "consumo": 50},
        {"nombre": "Medidor Solar",      "consumo": 120},
        {"nombre": "Sensor Movimiento",  "consumo": 30},
        {"nombre": "Calefactor",         "consumo": 200},
    ]
    consumo_maximo = 100

    return render(
        request,
        "dispositivos/panel2.html",   # tu template para el compa
        {"dispositivos": dispositivos, "consumo_maximo": consumo_maximo},
    )
