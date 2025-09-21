def es_palindromo(cadena):
  """
  Verifica si una cadena es un palíndromo usando recursividad.

  Args:
    cadena: La cadena de texto a verificar.

  Returns:
    True si la cadena es un palíndromo, False en caso contrario.
  """
  # Preprocesamiento: convertir a minúsculas y quitar espacios para ser más flexible.
  cadena = cadena.lower().replace(" ", "")

  # --- Caso Base ---
  # Si la cadena tiene 0 o 1 caracteres, se considera un palíndromo.
  # Este es el punto donde la recursión se detiene.
  if len(cadena) <= 1:
    return True
  
  # --- Paso Recursivo ---
  # Compara el primer y el último carácter.
  if cadena[0] == cadena[-1]:
    # Si son iguales, llama a la función con la subcadena interior.
    # Ejemplo: para "reconocer", la siguiente llamada será con "econo".
    return es_palindromo(cadena[1:-1])
  else:
    # Si son diferentes, sabemos inmediatamente que no es un palíndromo.
    return False

# --- Programa Principal (Ejemplo de uso) ---
if __name__ == "__main__":
    cadena1 = "Anita lava la tina"
    cadena2 = "Reconocer"
    cadena3 = "Hola Mundo"
    cadena4 = "oso"

    print(f"¿'{cadena1}' es un palíndromo? -> {es_palindromo(cadena1)} ✅")
    print(f"¿'{cadena2}' es un palíndromo? -> {es_palindromo(cadena2)} ✅")
    print(f"¿'{cadena3}' es un palíndromo? -> {es_palindromo(cadena3)} ❌")
    print(f"¿'{cadena4}' es un palíndromo? -> {es_palindromo(cadena4)} ✅")

    # Ejemplo interactivo
    palabra_usuario = input("\nIngresa una palabra o frase para verificar: ")
    if es_palindromo(palabra_usuario):
        print(f"¡'{palabra_usuario}' sí es un palíndromo!")
    else:
        print(f"'{palabra_usuario}' no es un palíndromo.")