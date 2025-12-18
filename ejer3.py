# ej3_figuras.py
from math import pi, sqrt

class Figura:
    def area(self) -> float:
        raise NotImplementedError

    def perimetro(self) -> float:
        raise NotImplementedError

    def datos(self) -> str:
        return f"{self.__class__.__name__}: área={self.area():.2f}, perímetro={self.perimetro():.2f}"


class Rectangulo(Figura):
    def __init__(self, base: float, altura: float):
        if base <= 0 or altura <= 0:
            raise ValueError("Base y altura deben ser > 0")
        self.base = base
        self.altura = altura

    def area(self) -> float:
        return self.base * self.altura

    def perimetro(self) -> float:
        return 2 * (self.base + self.altura)


class Circulo(Figura):
    def __init__(self, radio: float):
        if radio <= 0:
            raise ValueError("Radio debe ser > 0")
        self.radio = radio

    def area(self) -> float:
        return pi * self.radio**2

    def perimetro(self) -> float:
        return 2 * pi * self.radio


class Triangulo(Figura):
    """
    Triángulo por lados (a, b, c). Área con fórmula de Herón.
    """
    def __init__(self, a: float, b: float, c: float):
        if a <= 0 or b <= 0 or c <= 0:
            raise ValueError("Lados deben ser > 0")
        # Validación desigualdad triangular
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("No cumple desigualdad triangular")
        self.a = a
        self.b = b
        self.c = c

    def perimetro(self) -> float:
        return self.a + self.b + self.c

    def area(self) -> float:
        s = self.perimetro() / 2
        return sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))


if __name__ == "__main__":
    figuras = [
        Rectangulo(10, 5),
        Triangulo(3, 4, 5),
        Circulo(7),
    ]

    for f in figuras:
        print(f.datos())
