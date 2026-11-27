class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


def imprimir_arbol(nodo, nivel=0, prefijo="Raiz "):
    if nodo is not None:
        print("  " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel + 1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel + 1, "Derecha: ")


raiz = Nodo(input("Valor para la raiz: "))
cola = [raiz]

while cola:
    actual = cola[0]
    op = input(f"Nodo actual [{actual.valor}] - ¿Agregar (i)zquierdo, (d)erecho, (s)iguiente nodo o (t)erminar?: ")

    if op == "i":
        actual.izquierda = Nodo(input("  -> Valor para el hijo izquierdo: "))
        cola.append(actual.izquierda)
    elif op == "d":
        actual.derecha = Nodo(input("  -> Valor para el hijo derecho: "))
        cola.append(actual.derecha)
    elif op == "s":
        cola.pop(0)
    elif op == "t":
        break

imprimir_arbol(raiz)