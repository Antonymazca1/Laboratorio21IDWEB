# ejercicio8.py
import json

equipos = [
    {"Nombre": "Universitario", "país": "Perú", "nivelAtaque": 78, "nivelDefensa": 74},
    {"Nombre": "Alianza Lima", "país": "Perú", "nivelAtaque": 76, "nivelDefensa": 72},
    {"Nombre": "Boca Juniors", "país": "Argentina", "nivelAtaque": 80, "nivelDefensa": 77},
    {"Nombre": "Real Madrid", "país": "España", "nivelAtaque": 92, "nivelDefensa": 85},
]

json_str = json.dumps(equipos, ensure_ascii=False, indent=2)
print(json_str)
