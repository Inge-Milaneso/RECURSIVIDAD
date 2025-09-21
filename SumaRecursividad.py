def suma_recursiva(lista):
  """
  Calcula la suma de los elementos de una lista de enteros de forma recursiva.

  Args:
    lista: Una lista de números enteros.

  Returns:
    La suma de los elementos de la lista.
  """
  # Caso base: si la lista está vacía, la suma es 0.
  if not lista:
    return 0
  # Paso recursivo: suma el primer elemento con la suma del resto de la lista.
  else:
    return lista[0] + suma_recursiva(lista[1:])

# --- Ejemplo de uso ---

# 1. Crear una lista de enteros
mi_lista = [1, 2, 3, 4, 5]

# 2. Llamar a la función y mostrar el resultado
resultado = suma_recursiva(mi_lista)
print(f"La lista es: {mi_lista}")
print(f"La suma recursiva es: {resultado}")

# --- Otro ejemplo con una lista diferente ---
otra_lista = [10, 20, 30]
resultado_dos = suma_recursiva(otra_lista)
print(f"\nLa lista es: {otra_lista}")
print(f"La suma recursiva es: {resultado_dos}")