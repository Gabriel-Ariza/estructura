# Estructura de cada registro de paquete
{
  'id': int,              # Identificador único del paquete
  'peso_kg': float,       # Peso del paquete en kilogramos
  'prioridad': int,       # 1 = urgente, 2 = normal, 3 = economico
  'ciudad_destino': str,  # Nombre de la ciudad de destino
  'tiempo_estimado': int  # Horas estimadas de entrega
}


def ordenar_por_prioridad(paquetes):
    """Bubble Sort - Ordena paquetes por prioridad (O(n²))"""
    n = len(paquetes)
    for i in range(n):
        for j in range(0, n - i - 1):
            if paquetes[j]['prioridad'] > paquetes[j+1]['prioridad']:
                paquetes[j], paquetes[j+1] = paquetes[j+1], paquetes[j]
    return paquetes



def merge_paquetes(izquierda, derecha):
    resultado = []
    i = j = 0
    
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i]['prioridad'] <= derecha[j]['prioridad']:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
    
    while i < len(izquierda):
        resultado.append(izquierda[i])
        i += 1
    
    while j < len(derecha):
        resultado.append(derecha[j])
        j += 1
    return resultado


def mergesort_paquetes(paquetes):

    if len(paquetes) <= 1:
        return paquetes
    
    medio = len(paquetes) // 2
    izquierda = paquetes[:medio]
    derecha = paquetes[medio:]
    
    izquierda_ordenada = mergesort_paquetes(izquierda)
    derecha_ordenada = mergesort_paquetes(derecha)
    
    return merge_paquetes(izquierda_ordenada, derecha_ordenada)



def shellsort_paquetes_por_peso(paquetes):
    n = len(paquetes)
    
    gap = n // 2
    
    while gap > 0:
        for i in range(gap, n):
            # Guardar el paquete actual
            paquete_actual = paquetes[i]
            j = i
            
            while j >= gap and paquetes[j - gap]['peso_kg'] > paquete_actual['peso_kg']:
                paquetes[j] = paquetes[j - gap]
                j -= gap
            
            paquetes[j] = paquete_actual
        
        gap //= 2
    
    return paquetes


