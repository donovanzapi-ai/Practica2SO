import multiprocessing
import time
import random


def Productor(Memoria: multiprocessing.Array, Semaforo: multiprocessing.Semaphore, Total: int) -> None:
    for i in range(Total):
        Valor = random.randint(1, 100)

        Semaforo.acquire()          # wait(S)
        Memoria[i] = Valor
        print(f"Productor escribió: {Valor} en posición {i}")
        Semaforo.release()          # signal(S)

        time.sleep(0.15)


def Consumidor(Memoria: multiprocessing.Array, Semaforo: multiprocessing.Semaphore, Total: int) -> None:
    for i in range(Total):
        time.sleep(0.2)

        Semaforo.acquire()          # wait(S)
        print(f"Consumidor leyó: {Memoria[i]} de posición {i}")
        Semaforo.release()          # signal(S)


if __name__ == "__main__":

    Total = 10

    # MEMORIA COMPARTIDA
    Memoria = multiprocessing.Array('i', Total)

    # SEMÁFORO
    Semaforo = multiprocessing.Semaphore(1)

    # PROCESOS
    P = multiprocessing.Process(target=Productor, args=(Memoria, Semaforo, Total))
    C = multiprocessing.Process(target=Consumidor, args=(Memoria, Semaforo, Total))

    P.start()
    C.start()

    P.join()
    C.join()

    print("Proceso terminado")