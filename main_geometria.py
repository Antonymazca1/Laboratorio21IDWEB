# main_geometria.py
from geometria import Rectangulo, Triangulo, Circulo

if __name__ == "__main__":
    figuras = [
        Rectangulo(8, 2),
        Triangulo(6, 6, 6),
        Circulo(3),
    ]

    for f in figuras:
        print(type(f).__name__, "-> área:", round(f.area(), 2), "| perímetro:", round(f.perimetro(), 2))
