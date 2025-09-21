# Paso 1: Definir la clase para el ADT Pila
class Pila:
    """Una implementación simple del ADT Pila usando una lista de Python."""
    def __init__(self):
        """Inicializa una pila vacía."""
        self._items = []

    def esta_vacia(self):
        """Devuelve True si la pila está vacía."""
        return not self._items

    def apilar(self, item):
        """Agrega un elemento a la cima de la pila (push)."""
        self._items.append(item)

    def desapilar(self):
        """Elimina y devuelve el elemento de la cima de la pila (pop)."""
        if not self.esta_vacia():
            return self._items.pop()
        raise IndexError("desapilar de una pila vacía")

    def tamano(self):
        """Devuelve el número de elementos en la pila."""
        return len(self._items)

    def __str__(self):
        """Permite imprimir la pila de forma legible (cima a la derecha)."""
        return str(self._items)

# Paso 2: Crear la función para eliminar el elemento del medio
def eliminar_medio_pila(pila):
    """
    Elimina el elemento en la posición media de una pila.
    La pila se modifica directamente (in-place).

    Args:
      pila: Una instancia de la clase Pila.
    """
    tamano = pila.tamano()
    
    # No hacer nada si la pila es muy pequeña
    if tamano < 2:
        print("La pila es demasiado pequeña, no se eliminó nada.")
        return

    # Calcular cuántos elementos mover a la pila auxiliar
    # Para una pila de tamaño 5, el medio está en el índice 2. Hay que mover 2 elementos (5 // 2).
    # Para una pila de tamaño 4, el medio podría ser el índice 1 o 2.
    # Con esta lógica (4 // 2 = 2), eliminaremos el que está más cerca de la cima.
    elementos_a_mover = tamano // 2
    
    pila_auxiliar = Pila()

    # Mover la mitad superior de los elementos a la pila auxiliar
    for _ in range(elementos_a_mover):
        pila_auxiliar.apilar(pila.desapilar())

    # Ahora el elemento del medio está en la cima. Lo desapilamos para eliminarlo.
    elemento_eliminado = pila.desapilar()
    print(f"✅ Elemento eliminado: {elemento_eliminado}")

    # Restaurar los elementos desde la pila auxiliar a la pila original
    while not pila_auxiliar.esta_vacia():
        pila.apilar(pila_auxiliar.desapilar())

# --- Programa Principal (Ejemplo de uso) ---
if __name__ == "__main__":
    # --- CASO 1: Pila con un número impar de elementos ---
    print("--- Ejemplo 1: Pila con 5 elementos ---")
    mi_pila_impar = Pila()
    elementos_impar = [10, 20, 30, 40, 50]
    for elemento in elementos_impar:
        mi_pila_impar.apilar(elemento)

    print(f"Pila original: {mi_pila_impar}")
    eliminar_medio_pila(mi_pila_impar)
    print(f"Pila final:    {mi_pila_impar}\n")
    
    # --- CASO 2: Pila con un número par de elementos ---
    print("--- Ejemplo 2: Pila con 6 elementos ---")
    mi_pila_par = Pila()
    elementos_par = [1, 2, 3, 4, 5, 6]
    for elemento in elementos_par:
        mi_pila_par.apilar(elemento)
        
    print(f"Pila original: {mi_pila_par}")
    eliminar_medio_pila(mi_pila_par)
    print(f"Pila final:    {mi_pila_par}")