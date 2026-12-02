# Adquisición y Normalización de Datos con Pandas

Integra datos de ventas de dos fuentes con distinto formato (CSV de transacciones y Excel con el catálogo de productos), los limpia, los une y exporta un dataset consolidado en formato Parquet.

## Estructura

* `data/raw/`: datos de origen (no se modifican)
* `data/processed/`: dataset final (`ventas_consolidadas.parquet`)
* `generar_datos.py`: genera los archivos de origen
* `adquisicion_normalizacion.ipynb`: limpieza, merge y exportación

## Cómo reproducirlo

1. Clonar el repositorio.
2. Crear un entorno con Python 3.11 e instalar dependencias:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Ejecutar todas las celdas de `adquisicion_normalizacion.ipynb` *(los datos de origen ya están en `data/raw/`; para regenerarlos: `python generar_datos.py`)*.

## Decisiones de limpieza

* Fechas convertidas a `datetime`; las inválidas se descartan.
* Se eliminan transacciones sin producto, cantidad o fecha (no se pueden imputar sin inventar ventas).
* Productos sin nombre → `"Sin nombre"` (no afecta el cálculo).
* Productos sin precio → eliminados (imputarlos alteraría los ingresos).
* Merge `inner` por `id_producto`, con ambas claves como entero. Se descartan las ventas de productos que no están en el catálogo o no tienen precio.

## Resultado

Dataset de 9 ventas con la columna calculada `total_venta = cantidad * precio_unitario`.