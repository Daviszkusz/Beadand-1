import time
import sys


def memoria_terhelo():
    print("--- Memória (RAM) Stresszteszt indítása ---")
    print("FIGYELEM: A gép lefagyhat, mielőtt a rendszer leállítja a folyamatot.")
    print("A leállításhoz használd a Ctrl+C kombinációt.")

    memoria_tarolo = []
    blokk_meret = 100 * 1024 * 1024

    try:
        szamlalo = 1
        while True:
            memoria_tarolo.append(bytearray(blokk_meret))

            print(f"Lefoglalva: {szamlalo * 100} MB")
            szamlalo += 1

            time.sleep(0.1)

    except MemoryError:
        print("\n--- A memória megtelt! (MemoryError) ---")
    except KeyboardInterrupt:
        print("\n--- Leállítás... Memória felszabadítása folyamatban ---")
    finally:
        del memoria_tarolo


if __name__ == '__main__':
    memoria_terhelo()