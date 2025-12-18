# ejercicio9.py
import random
import time
import threading
import asyncio
import multiprocessing as mp

def consulta_remota_sync(i: int) -> float:
    t = random.randint(1, 5)
    time.sleep(t)
    return t

def ejecutar_hilos():
    resultados = [None] * 3

    def worker(idx: int):
        resultados[idx] = consulta_remota_sync(idx)

    inicio = time.perf_counter()
    threads = [threading.Thread(target=worker, args=(i,)) for i in range(3)]
    for th in threads: th.start()
    for th in threads: th.join()
    fin = time.perf_counter()

    return resultados, fin - inicio

async def consulta_remota_async(i: int) -> int:
    t = random.randint(1, 5)
    await asyncio.sleep(t)
    return t

async def ejecutar_asyncio():
    inicio = time.perf_counter()
    resultados = await asyncio.gather(*(consulta_remota_async(i) for i in range(3)))
    fin = time.perf_counter()
    return resultados, fin - inicio

def consulta_remota_proceso(_i: int) -> int:
    t = random.randint(1, 5)
    time.sleep(t)
    return t

def ejecutar_procesos():
    inicio = time.perf_counter()
    with mp.Pool(processes=3) as pool:
        resultados = pool.map(consulta_remota_proceso, [0, 1, 2])
    fin = time.perf_counter()
    return resultados, fin - inicio


if __name__ == "__main__":
    random.seed()  # tiempos variables

    print("=== HILOS ===")
    res, dur = ejecutar_hilos()
    print("Tiempos individuales:", res)
    print("Tiempo total:", round(dur, 3), "s")

    print("\n=== ASYNCIO ===")
    res, dur = asyncio.run(ejecutar_asyncio())
    print("Tiempos individuales:", res)
    print("Tiempo total:", round(dur, 3), "s")

    print("\n=== PROCESOS ===")
    res, dur = ejecutar_procesos()
    print("Tiempos individuales:", res)
    print("Tiempo total:", round(dur, 3), "s")
