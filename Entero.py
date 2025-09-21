def contar_digitos(numero):
  """
  Cuenta el número de dígitos en un entero positivo usando recursividad.

  Args:
    numero: Un número entero positivo.

  Returns:
    El número de dígitos.
  """
  # Nos aseguramos de trabajar con el valor absoluto por si ingresan un negativo.
  numero = abs(numero)

  # Caso base: Si el número es menor que 10, solo tiene 1 dígito.
  if numero < 10:
    return 1
  # Paso recursivo: Si es mayor o igual a 10, es 1 dígito más
  # la cantidad de dígitos del número dividido entre 10.
  else:
    return 1 + contar_digitos(numero // 10)

# --- Programa principal ---
try:
  numero_ingresado = int(input("Ingresa un número entero positivo: "))
  
  if numero_ingresado <= 0:
      print("Por favor, ingresa un número positivo.")
  else:
      cantidad = contar_digitos(numero_ingresado)
      print(f"El número {numero_ingresado} tiene {cantidad} dígitos. ✨")

except ValueError:
  print("Error: Debes ingresar un número entero válido.")