"""
Genera los archivos de origen del proyecto:
- data/raw/transacciones.csv  -> lo que exporta el sistema de ventas
- data/raw/productos.xlsx     -> el catálogo que mantiene el área comercial

Los datos tienen errores a propósito (nulos, una fecha inválida, un producto
que no existe en el catálogo)
para poder practicar la limpieza.
"""
import pandas as pd

# --- Transacciones (CSV) ---
transacciones = pd.DataFrame({
    "id_transaccion": range(1, 16),
    "id_producto": [101, 102, 103, 101, 104, 105, 102, None, 103, 101, 106, 104, 105, 102, 103],
    "cantidad":    [2, 1, 5, 3, None, 2, 4, 1, 2, 1, 3, 2, 6, 1, 2],
    "fecha": ["2024-03-01", "2024-03-01", "2024-03-02", "2024-03-02", "2024-03-03",
              "2024-03-03", "2024-03-04", "2024-03-04", "2024-03-05", "fecha_invalida",
              "2024-03-06", "2024-03-06", "2024-03-07", "2024-03-07", "2024-03-08"],
})
transacciones.to_csv("data/raw/transacciones.csv", index=False)

# --- Maestro de productos (Excel) ---
productos = pd.DataFrame({
    "id_producto": [101, 102, 103, 104, 105],
    "nombre_producto": ["Mouse", "Teclado", "Auriculares", None, "Webcam"],
    "precio_unitario": [15000.0, 32000.0, 45000.0, 120000.0, None],
})
productos.to_excel("data/raw/productos.xlsx", index=False)

print("Archivos generados en data/raw/")