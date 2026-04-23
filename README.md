

# 1.A. ¿Qué algoritmo de ordenamiento implementa este código? Describe brevemente su lógica.

```py
def ordenar_por_prioridad(paquetes):
    n = len(paquetes)
    for i in range(n):
        for j in range(0, n - i - 1):
            if paquetes[j]['prioridad'] > paquetes[j+1]['prioridad']:
                paquetes[j], paquetes[j+1] = paquetes[j+1], paquetes[j]
    return paquetes
```

Utiliza un método de ordenamiento burbuja, clasificando los paquetes de menor a mayor prioridad. Su logica consiste en comparar elemento por elemento hasta dejar al lado izquierdo los números menores.


# 1.B. Determina la complejidad temporal. Muestra tu razonamiento contando las operaciones relevantes para n = 200.000 paquetes.

## peor caso:
#### para este algoritmo es $O(n^2)$ Complejidad Cuadrática.  El bucle externo se ejecuta $n$ veces, y el bucle interno se ejecuta aproximadamente $n$ veces por cada iteración del externo por ende $(200.000^2)$ nos da 20.000.000 de comparaciones e intercambios.

## Caso Favorable (Arreglo ya ordenado):
#### La complejidad temporal es $O(n^2)$ ya que no existe una instrucción de parada temprana. Por lo tanto, se realizan 20,000,000,000 de comparaciones.

## Caso Promedio (Arreglo aleatorio):
#### La complejidad temporal es $O(n^2)$ Se realizan 20.000.000 de comparaciones y 10.000.000 de intercambios


# 1.C. Completa la siguiente tabla calculando el número aproximado de comparaciones

| n (paquetes) | Burbuja O(n²) | Merge/Quick O(n log n) | ¿Cuántas veces más lento burbuja? |
|---|---|---|---|
| 1.000 | 1,000,000 | 9,966 | **100.4x** |
| 10.000 | 100,000,000 | 132,877 | **752.6x** |
| 200.000 | 40,000,000,000 | 3,521,897 | **11,362x** |
| 1.000.000 | 1,000,000,000,000 | 19,931,569 | **50,171x** |


**Conclusión:** El algoritmo burbuja es exponencialmente más lento a medida que aumenta el tamaño de los datos. Por ende, estoy de acuerdo con la decision del lider tecnico


# 2.A. Implementa Merge Sort en para ordenar la lista de paquetes de LogisticaRapida por el campo 'prioridad'.
Aceptar una lista de diccionarios con la estructura del caso de estudio.
Dividir correctamente la lista.
Combinar (merge) respetando el orden ascendente por prioridad.
Retornar la lista ordenada.

```py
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
```


# 2.B. Implementa Quicksort, Usa el último elemento como pivote.
Seleccionar el pivote correctamente.
Particionar la lista en menores y mayores al pivote.
Aplicar recursividad en cada partición.
Manejar el caso en que el pivote sea el elemento más pequeño o el más grande.

```py
def quicksort_paquetes(paquetes):

    if len(paquetes) <= 1:
        return paquetes
    
    pivote = paquetes[-1]
    pivote_prioridad = pivote['prioridad']
    
    menores = []      # Prioridad más urgente
    iguales = []      # Prioridad == pivote
    mayores = []      # Prioridad menos urgentes
    
    for paquete in paquetes[:-1]:
        if paquete['prioridad'] < pivote_prioridad:
            menores.append(paquete)
        elif paquete['prioridad'] == pivote_prioridad:
            iguales.append(paquete)
        else:
            mayores.append(paquete)
    
    return quicksort_paquetes(menores) + iguales + quicksort_paquetes(mayores)

```

# 2.C ¿Qué ocurre con Quicksort si todos los 200.000 paquetes tienen la misma prioridad? ¿Cuál es su complejidad en ese caso?

**Respuesta:** Se crean `menores = []`, `iguales = [todos]`, `mayores = []`. Sin recursión, solo una pasada.

**Complejidad: O(n)** - Solo 200,000 comparaciones

---

# 2.D. ¿En cuál escenario preferirías Merge Sort sobre Quicksort para LogisticaRapida? Justifica.

**Garantía de Tiempos de Respuesta:**
Quicksort posee una degradación de rendimiento a $O(n^2)$ en su peor caso pudiendo tardar hasta 40 segundos para 200,000 paquetes, Merge Sort garantiza una complejidad de $O(n \log n)$ en todos los escenarios. Esto asegura que el sistema responda siempre en aproximadamente 0.35 segundos, eliminando la incertidumbre en horas pico

**Alta Frecuencia de Datos Duplicados:**
Muchos paquetes comparten la misma prioridad. Quicksort tiende a degenerar su eficiencia cuando el pivote no logra particionar equitativamente elementos idénticos, mientras que Merge Sort procesa duplicados sin perder su eficiencia.

**Preservación del Orden Original:**
Merge Sort permite mantener un orden FIFO (First In, First Out) dentro de una misma categoría de prioridad. Si dos paquetes tienen prioridad "1", el sistema procesará primero el que llegó antes al registro, garantizando equidad para los clientes.




# 3.A. Shell Sort para ordenar paquetes por 'peso_kg'.
Empezar con gap = n // 2 y reducirlo a la mitad en cada iteración.
Aplicar inserción por saltos (gap) en cada ronda.
Terminar cuando gap = 0.

```py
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
```


# 3.B. Traza paso a paso: Algoritmo Shell Sort

**Estado Inicial del Arreglo:**
`[12.5, 3.2, 8.7, 1.1, 15.0, 6.4, 9.9, 2.3]`
*(n = 8)*

---

#### Ronda 1: Gap = 4
*Se comparan elementos a 4 posiciones de distancia: (0,4), (1,5), (2,6) y (3,7).*
* (12.5 vs 15.0), (3.2 vs 6.4), (8.7 vs 9.9), (1.1 vs 2.3).
* No se requieren intercambios en esta fase ya que los pares están en orden relativo.

**Arreglo resultante (Gap 4):**
`[12.5, 3.2, 8.7, 1.1, 15.0, 6.4, 9.9, 2.3]`

---

#### Ronda 2: Gap = 2
*Se comparan elementos a 2 posiciones de distancia (se crean dos sublistas intercaladas).*
* **Sublista índices pares (0,2,4,6):** `[12.5, 8.7, 15.0, 9.9]` → Se ordena a `[8.7, 9.9, 12.5, 15.0]`.
* **Sublista índices impares (1,3,5,7):** `[3.2, 1.1, 6.4, 2.3]` → Se ordena a `[1.1, 2.3, 3.2, 6.4]`.

**Arreglo resultante (Gap 2):**
`[8.7, 1.1, 9.9, 2.3, 12.5, 3.2, 15.0, 6.4]`

---

#### Ronda 3: Gap = 1 (Inserción Final)
*Se aplica un ordenamiento por inserción estándar sobre el arreglo pre-ordenado.*
* El algoritmo realiza los desplazamientos finales para colocar cada elemento en su posición absoluta.

**Arreglo resultante (Gap 1):**
`[1.1, 2.3, 3.2, 6.4, 8.7, 9.9, 12.5, 15.0]`

---


**¿Está correctamente ordenado al final?**

**Si.** Shell Sort garantiza el ordenamiento correcto porque su última iteración siempre se realiza con un **Gap = 1**, lo cual equivale a un **Ordenamiento por Inserción (Insertion Sort)**. La eficiencia radica en que las pasadas previas (Gaps mayores) reducen drásticamente la cantidad de movimientos necesarios en la pasada final, dejando los elementos muy cerca de su posición de destino.



# 4.A. Complete la tabla de recomendación

| Criterio | Escenario A | Escenario B | Escenario C |
| :--- | :--- | :--- | :--- |
| **Contexto** | 500 paquetes (Tiempo real) | 2,000,000 registros (Histórico) | 10,000 paquetes (Casi ordenados) |
| **Algoritmo Recomendado** | **Quicksort** | **Merge Sort** | **Shell Sort** |
| **Complejidad en este caso** | **$O(n \log n)$** | **$O(n \log n)$** | **$O(n \log n)$** |
| **Justificación** | Para volúmenes pequeños y consultas inmediatas, Quicksort es el más eficiente en promedio y consume mínima memoria adicional. | Merge Sort garantiza un tiempo de ejecución constante y estabilidad, evitando el riesgo del peor caso de Quicksort en bases de datos masivas. | Shell Sort supera a otros algoritmos complejos cuando los datos ya poseen un orden parcial, optimizando los saltos de comparación. |

---

# 4.B. Informe Ejecutivo


La elección del algoritmo de ordenamiento es un factor crítico que impacta directamente en la rentabilidad y escalabilidad de **LogisticaRapida S.A.** Al migrar de una solución ineficiente como Burbuja ($O(n^2)$), que para 200,000 registros puede tardar hasta 40 segundos, hacia algoritmos de alta eficiencia como Merge Sort o Quicksort ($O(n \log n)$), logramos reducir el tiempo de procesamiento a milisegundos.

Técnicamente, esto se traduce en una **optimización de recursos de servidor** y una **reducción de latencia** en las consultas de los clientes. Una mala elección técnica ante el crecimiento proyectado de 1,000,000 de paquetes resultaría en un colapso del sistema y un incremento exponencial en costos operativos. La implementación de los algoritmos recomendados asegura que la infraestructura sea capaz de soportar la demanda en horas pico, garantizando la estabilidad operativa y el cumplimiento de los tiempos de entrega prometidos a nuestros usuarios.

---



## Est: Jose Gabriel Plata Ariza
## Código: 01240372047
