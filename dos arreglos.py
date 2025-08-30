def encontrar_par_suma_k(A, K):
    """
    Determina si existe un par de números en el arreglo A que sumen K.
    La solución está basada en el uso de dos arreglos.

    Args:
        A (list): Un arreglo de números enteros.
        K (int): El valor objetivo de la suma.

    Returns:
        bool: True si se encuentra un par, False en caso contrario.
    """
    n = len(A)
    # Arreglo para almacenar los "complementos"
    complementos = [0] * n

    # Llenar el arreglo de complementos
    for i in range(n):
        complementos[i] = K - A[i]

    # Comparar los elementos del arreglo original con los complementos
    for i in range(n):
        for j in range(n):
            # Condición de par: A[i] == complementos[j]
            # La condición i != j asegura que no se use el mismo elemento dos veces
            # a menos que haya un duplicado en el arreglo.
            if A[i] == complementos[j] and i != j:
                # Se encontró un par. Por ejemplo: A[i] + A[j] = K
                # Esto se debe a que A[i] == K - A[j], lo cual es lo mismo que A[i] + A[j] = K.
                return True
    
    # No se encontró ningún par después de revisar todas las combinaciones
    return False

# Ejemplos de uso
arreglo1 = [1, 4, 6, 8, 10, 12]
k1 = 14
print(f"Arreglo: {arreglo1}, K: {k1}. ¿Existe un par que sume {k1}? {encontrar_par_suma_k(arreglo1, k1)}")  # Salida esperada: True (4 + 10 = 14)

arreglo2 = [1, 2, 3, 9]
k2 = 8
print(f"Arreglo: {arreglo2}, K: {k2}. ¿Existe un par que sume {k2}? {encontrar_par_suma_k(arreglo2, k2)}")  # Salida esperada: False

arreglo3 = [1, 7, 3, 5]
k3 = 10
print(f"Arreglo: {arreglo3}, K: {k3}. ¿Existe un par que sume {k3}? {encontrar_par_suma_k(arreglo3, k3)}")  # Salida esperada: True (7 + 3 = 10)