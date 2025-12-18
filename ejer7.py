# ejercicio7.py
from pathlib import Path

def copiar_texto(origen: str, destino: str, encoding: str = "utf-8") -> None:
    origen_p = Path(origen)
    destino_p = Path(destino)

    with origen_p.open("r", encoding=encoding) as f_in:
        contenido = f_in.read()

    with destino_p.open("w", encoding=encoding) as f_out:
        f_out.write(contenido)

def copiar_binario(origen: str, destino: str, buffer_size: int = 1024 * 1024) -> None:
    origen_p = Path(origen)
    destino_p = Path(destino)

    with origen_p.open("rb") as f_in, destino_p.open("wb") as f_out:
        while True:
            chunk = f_in.read(buffer_size)
            if not chunk:
                break
            f_out.write(chunk)

if __name__ == "__main__":
    print("Listo.")
