""" Manual de ejecución (README)
1.	Instalar Python 3.10 o una versión posterior recomendada.
2.	No se requiere instalar paquetes externos.
3.	Guardar torres_hanoi_poo_ia.py en una carpeta.
4.	Abrir la terminal en esa carpeta.
5.	Ejecutar: python torres_hanoi_poo_ia.py
6.	Ingresar un entero mayor o igual a 1.
7.	Para una demostración en clase se recomienda n=3, n=4 o n=5; valores grandes producen muchas salidas.
 """

class Pila:
    

    def __init__(self, nombre):
        self.__nombre = nombre
        self.__discos = []

    @property
    def nombre(self):
        return self.__nombre

    def apilar(self, disco):
        """Coloca un disco sobre la torre respetando la regla del tamaño."""
        if self.__discos and disco > self.__discos[-1]:
            raise ValueError(
                f"No se puede colocar el disco {disco} sobre el disco "
                f"{self.__discos[-1]}."
            )
        self.__discos.append(disco)

    def desapilar(self):
        """Retira y devuelve el disco superior."""
        if not self.__discos:
            raise IndexError(f"La torre {self.__nombre} está vacía.")
        return self.__discos.pop()

    def cima(self):
        """Devuelve el disco superior sin retirarlo."""
        return self.__discos[-1] if self.__discos else None

    def __len__(self):
        return len(self.__discos)

    def __str__(self):
        return f"{self.__nombre}: {self.__discos}"


class TorreDeHanoi:
    

    def __init__(self, numero_discos):
        if not isinstance(numero_discos, int) or numero_discos < 1:
            raise ValueError("El número de discos debe ser un entero mayor que 0.")

        self.__numero_discos = numero_discos
        self.__torres = {
            "A": Pila("A"),
            "B": Pila("B"),
            "C": Pila("C")
        }
        self.__movimientos = 0

        # El disco más grande tiene el número mayor.
        for disco in range(numero_discos, 0, -1):
            self.__torres["A"].apilar(disco)

    @property
    def numero_discos(self):
        return self.__numero_discos

    @property
    def movimientos(self):
        return self.__movimientos

    def mover(self, origen, destino):
        """Realiza un movimiento legal entre dos torres."""
        torre_origen = self.__torres[origen]
        torre_destino = self.__torres[destino]

        disco = torre_origen.desapilar()
        try:
            torre_destino.apilar(disco)
        except Exception:
            torre_origen.apilar(disco)
            raise

        self.__movimientos += 1
        print(
            f"Movimiento {self.__movimientos:>4}: "
            f"disco {disco} | {origen} -> {destino}"
        )

    def resolver_recursivo(self, n, origen, auxiliar, destino):
        """Resuelve Hanoi mediante la estrategia recursiva óptima."""
        if n == 1:
            self.mover(origen, destino)
            return

        self.resolver_recursivo(n - 1, origen, destino, auxiliar)
        self.mover(origen, destino)
        self.resolver_recursivo(n - 1, auxiliar, origen, destino)

    def resolver(self):
        """Inicia la resolución completa."""
        self.resolver_recursivo(
            self.__numero_discos, "A", "B", "C"
        )

    def mostrar_estado(self):
        print("\nEstado final:")
        for torre in self.__torres.values():
            print(torre)


def solicitar_discos():
    """Solicita y valida la entrada del usuario."""
    while True:
        try:
            n = int(input("Ingrese el número de discos (>= 1): "))
            if n >= 1:
                return n
            print("Debe ingresar un número mayor o igual a 1.")
        except ValueError:
            print("Entrada inválida. Escriba un número entero.")


def main():
    print("=" * 60)
    print("TORRES DE HANOI - POO + PILAS + RESOLUCIÓN DE PROBLEMAS")
    print("=" * 60)

    n = solicitar_discos()
    hanoi = TorreDeHanoi(n)

    movimientos_minimos = 2 ** n - 1
    print(f"\nDiscos: {n}")
    print(f"Movimientos mínimos esperados: {movimientos_minimos}")
    print("\nSecuencia de solución:")

    hanoi.resolver()
    hanoi.mostrar_estado()

    print(f"\nMovimientos realizados: {hanoi.movimientos}")
    print("¿Solución óptima?:", hanoi.movimientos == movimientos_minimos)


if __name__ == "__main__":
    main()
