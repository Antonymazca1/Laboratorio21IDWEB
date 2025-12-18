# ejercicio5
class OperadorInvalidoError(Exception):
    pass

def calcular(expresion: str) -> float:
    partes = expresion.strip().split()
    if len(partes) != 3:
        raise ValueError("Formato inválido. Usa: numero1 operador numero2 (ej: '10 / 2')")

    n1_str, op, n2_str = partes

    try:
        n1 = float(n1_str)
        n2 = float(n2_str)
    except ValueError:
        raise ValueError("Valores inválidos: numero1 y numero2 deben convertirse a float")

    if op not in {"+", "-", "*", "/"}:
        raise OperadorInvalidoError(f"Operador inválido: {op}")

    if op == "+":
        return n1 + n2
    if op == "-":
        return n1 - n2
    if op == "*":
        return n1 * n2
    # op == "/"
    if n2 == 0:
        raise ZeroDivisionError("No se puede dividir entre cero")
    return n1 / n2


if __name__ == "__main__":
    expr = input("Ingresa operación (ej: 10 / 2): ")

    try:
        r = calcular(expr)
        print("Resultado:", r)
    except ZeroDivisionError as e:
        print("Error:", e)
    except OperadorInvalidoError as e:
        print("Error:", e)
    except ValueError as e:
        print("Error:", e)
