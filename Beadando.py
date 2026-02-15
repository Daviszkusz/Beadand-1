import multiprocessing
import time


def cpu_terhelo(x):
    while True:
        x * x


if __name__ == '__main__':

    magok_szama = multiprocessing.cpu_count()
    print(f"--- CPU Stresszteszt indítása {magok_szama} magon ---")
    print("A leállításhoz használd a Ctrl+C kombinációt a terminálban.")

    processzek = []

    try:
        for i in range(magok_szama):
            p = multiprocessing.Process(target=cpu_terhelo, args=(i,))
            processzek.append(p)
            p.start()

        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n--- Leállítás... ---")
        for p in processzek:
            p.terminate()
            p.join()
        print("Minden folyamat leállítva.")