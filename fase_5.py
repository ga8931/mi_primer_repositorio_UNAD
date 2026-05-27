# =====================================================================
# DATOS INICIALES (Matriz con 6 productos)
# Estructura: [Nombre, Categoría, Precio Base]
# =====================================================================
inventario_menu = [
    ["Hamburguesa Especial", "Comida Rápida", 18000],
    ["Papas Fritas", "Acompañamientos", 6000],
    ["Perro Caliente", "Comida Rápida", 12000],
    ["Jugo Natural", "Bebidas", 5000],
    ["Pizza Personal", "Comida Rápida", 15000],
    ["Gaseosa 350ml", "Bebidas", 4000]
]

# Definición de variables para la promoción (Parámetros configurables)
CATEGORIA_OBJETIVO = "Comida Rápida"
UMBRAL_PRECIO = 10000
DESCUENTO = 0.15 # 15%

# =====================================================================
# MÓDULO / FUNCIÓN: Calcular el precio final
# =====================================================================
def calcular_precio_final(producto, cat_objetivo, umbral):
    """
    Recibe un producto [nombre, categoria, precio_base] y las condiciones.
    Devuelve el precio final aplicando la lógica de negocio.
    """
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Lógica de Negocio: Verificar condiciones
    if categoria == cat_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        precio_final = precio_base
        
    return precio_final

# =====================================================================
# PROCESAMIENTO Y SALIDA DE DATOS
# =====================================================================
def generar_informe_promocion(matriz, cat_objetivo, umbral):
    print("\n" + "="*60)
    print(f"   INFORME DE PROMOCIÓN - Categoría: {cat_objetivo} (> ${umbral})")
    print("="*60)
    # Encabezados de la tabla con formato para que se vea ordenado
    print(f"{'Producto':<25} | {'Precio Base':<12} | {'Precio Final':<12}")
    print("-"*60)
    
    # Recorrer la matriz fila por fila
    for producto in matriz:
        nombre = producto[0]
        precio_base = producto[2]
        
        # Llamar al módulo para calcular el precio de cada fila
        precio_final = calcular_precio_final(producto, cat_objetivo, umbral)
        
        # Mostrar los resultados formateados
        print(f"{nombre:<25} | ${precio_base:<11,.0f} | ${precio_final:<11,.0f}")
    
    print("="*60)

# Ejecutar la función principal
generar_informe_promocion(inventario_menu, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)