# Pipeline_Ingesta_eccomerce
Es un worfklow que carga los datos de airbnb, los limpia y los almacena en un archivo parquet para ahorro de memoria

# Pipeline ETL con Pandas

Pipeline de extracción, transformación y carga sobre un dataset de ventas de un e-commerce minorista (≈540 mil transacciones). Lee el CSV optimizando tipos de datos, limpia nulos y duplicados, normaliza nombres de columnas y exporta el resultado a Parquet.

## Estructura

```
├── main.py            # ejecuta el pipeline
├── src/
│   ├── extract.py     # lectura del CSV con tipos optimizados
│   ├── transform.py   # limpieza de datos
│   └── load.py        # exportación a Parquet
└── data/              # no incluida en el repo (ver .gitignore)
    ├── raw/
    └── processed/
```

## Instalación

Requiere Python 3. Instalar las dependencias:

```
pip install pandas pyarrow
```

`pyarrow` es la librería que usa Pandas para escribir archivos Parquet.

## Datos

El dataset no está en el repositorio. Descargarlo de Kaggle: [(https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data?resource=download)]

Guardar el archivo como `data/raw/data.csv`.

## Ejecución

```
python main.py
```

El resultado se guarda en `data/processed/data.parquet`.

## Etapas del pipeline

### 1. Extracción (`extract.py`)

Lee el CSV definiendo el tipo de cada columna al momento de la lectura, para no cargar primero todo en memoria:

- `StockCode`, `Description`, `Country` → `category` (texto con muchos valores repetidos)
- `Quantity` → `int32`, `UnitPrice` y `CustomerID` → `float32`
- `InvoiceDate` → fecha
- `InvoiceNo` se mantiene como texto: es un identificador, y el prefijo "C" indica cancelaciones.

Resultado: el uso de memoria bajó de 173 MB a 42 MB (−76%).

### 2. Transformación (`transform.py`)

**Valores nulos**
- `Description`: 1.454 filas vacías (0,3%). Se eliminan por su bajo volumen.
- `CustomerID`: 135.080 filas vacías (25%). Se analizaron y corresponden a 2.256 facturas completas sin cliente identificado, con un promedio de ≈60 productos por ticket contra ≈21 del total. Se conservan porque representan una parte importante de las ventas, y se completan con `0` (= sin cliente). Sin vacíos, la columna pasa a `int32`.

**Duplicados**
Se encontraron 5.268 filas idénticas. Al revisar una factura de ejemplo (536409), las repeticiones no aparecen consecutivas y el mismo producto figura incluso con cantidades distintas en líneas separadas. Esto indica productos escaneados más de una vez, no errores de carga. Por eso no se eliminan: se consolidan las líneas del mismo producto en la misma factura sumando `Quantity`. Quedan 530.354 filas y el total de unidades (5.190.059) no cambia.

**Nombres de columnas**
Se normalizan a snake_case (`InvoiceNo` → `invoice_no`, `UnitPrice` → `unit_price`, etc.).

### 3. Carga (`load.py`)

Exporta el resultado a Parquet. Es más eficiente que CSV para Machine Learning porque:

- Guarda los datos por columna: un modelo puede leer solo las columnas que necesita.
- Está comprimido: el archivo final pesa 3,4 MB frente a 44 MB del CSV original (−92%).
- Conserva los tipos de datos: al leerlo, las columnas ya vienen como `category`, `int32` o fecha, sin volver a definirlas.

## Posibles mejoras

- Validar al inicio de `transform()` que el DataFrame tenga las columnas esperadas, para mostrar un error claro en lugar de un `KeyError`.
