def encontrar_par_suma_k_hash(A, K):
    """
    Determina si existe un par de números en el arreglo A que sumen K,
    utilizando una tabla hash (set) para optimizar la búsqueda.

    Args:
        A (list): Un arreglo de números enteros.
        K (int): El valor objetivo de la suma.

    Returns:
        bool: True si se encuentra un par, False en caso contrario.
    """
    # Usamos un conjunto (set) para un tiempo de búsqueda promedio O(1)
    vistos = set()

    for num in A:
        # Calculamos el complemento que necesitamos para que la suma sea K
        complemento = K - num
        
        # Si el complemento ya está en nuestro conjunto de 'vistos',
        # significa que encontramos un par.
        if complemento in vistos:
            return True
        
        # Si no, añadimos el número actual al conjunto para futuras comparaciones
        vistos.add(num)
        
    # Si el bucle termina sin encontrar un par, no existe tal par
    return False

# Ejemplos de uso
arreglo1 = [1, 4, 6, 8, 10, 12]
k1 = 14
print(f"Arreglo: {arreglo1}, K: {k1}. ¿Existe un par que sume {k1}? {encontrar_par_suma_k_hash(arreglo1, k1)}")  # Salida: True (4 + 10 = 14)

arreglo2 = [1, 2, 3, 9]
k2 = 8
print(f"Arreglo: {arreglo2}, K: {k2}. ¿Existe un par que sume {k2}? {encontrar_par_suma_k_hash(arreglo2, k2)}")  # Salida: False

arreglo3 = [1, 7, 3, 5]
k3 = 10
print(f"Arreglo: {arreglo3}, K: {k3}. ¿Existe un par que sume {k3}? {encontrar_par_suma_k_hash(arreglo3, k3)}")  # Salida: True (7 + 3 = 10)