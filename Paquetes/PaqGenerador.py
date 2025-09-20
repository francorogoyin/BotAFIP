import pandas as pd
import json
import datetime
import dateutil.parser
from typing import Any

# 1. Importar_Documento: Importa el archivo como un DataFrame.
def Importar_Documento(Ruta_Archivo):

    """
    Importa un documento en formato CSV o Excel como DataFrame según la 
    extensión del archivo.

    Args:
        Ruta_Archivo (str): Ruta al archivo a importar.

    Returns:
        pd.DataFrame: DataFrame importado desde el archivo.

    Raises:
        ValueError: Si la extensión del archivo no está soportada.

    Example:
        Datos = Importar_Documento("archivo.csv")

    """

    if Ruta_Archivo.endswith(".csv"):
        return pd.read_csv(Ruta_Archivo)
    elif Ruta_Archivo.endswith(".xlsx"):
        return pd.read_excel(Ruta_Archivo)
    elif Ruta_Archivo.endswith(".xls"):
        return pd.read_excel(Ruta_Archivo)
    else:
        raise ValueError(
            "Extensión de archivo no soportada. Use '.csv', '.xls' o '.xlsx'."
        )
    
# 2. Leer_Columnas: Lee las columnas del DataFrame.
def Leer_Columnas(DataFrame_Entrada):

    """
    Lee y retorna la lista de columnas de un DataFrame.

    Args:
        DataFrame_Entrada (pd.DataFrame): El DataFrame de entrada.

    Returns:
        list: Lista con los nombres de las columnas.

    Example:
        Columnas = Leer_Columnas(Datos)

    """

    return DataFrame_Entrada.columns.tolist()

# 3. Crear_DataFrame_Final: Crea un DataFrame vacío con columnas predefinidas.
def Crear_DataFrame_Final(Columnas):

    """
    Crea un DataFrame vacío con las columnas especificadas.

    Args:
        Columnas (list): Lista de nombres de columnas para el DataFrame.

    Returns:
        pd.DataFrame: DataFrame vacío con las columnas predefinidas.

    Example:
        DataFrame_Final = Crear_DataFrame_Final(["Col1", "Col2"])

    """
    
    return pd.DataFrame(columns = Columnas)

# 4. Cargar_Diccionario_Equivalencias: Carga el diccionario de equivalencias.
def Cargar_Diccionario_Equivalencias(Ruta_Json):

    """
    Carga un diccionario de equivalencias de columnas desde un archivo JSON.

    Args:
        Ruta_Json (str): Ruta al archivo JSON.

    Returns:
        dict: Diccionario de equivalencias cargado.

    Example:
        Diccionario_Equivalencias = Cargar_Diccionario_Equivalencias(
            "equivalencias.json"
        )

    """

    with open(Ruta_Json, 'r') as Archivo:
        return json.load(Archivo)
    
# 5. Mapear_Columnas: Mapea columnas entre DataFrames.
def Mapear_Columnas(DataFrame_Origen, DataFrame_Destino, 
                    Diccionario_Equivalencias):

    """
    Mapea las columnas del DataFrame origen al DataFrame destino según el 
    diccionario de equivalencias.

    Args:
        DataFrame_Origen (pd.DataFrame): DataFrame de entrada.
        DataFrame_Destino (pd.DataFrame): DataFrame de destino.
        Diccionario_Equivalencias (dict): Diccionario de equivalencias.

    Returns:
        pd.DataFrame: DataFrame destino con las columnas mapeadas.

    Example:
        DataFrame_Final = Mapear_Columnas(
            DataFrame_Origen, 
            DataFrame_Final,
            Diccionario_Equivalencias
        )

    """
    
    for Columna_Destino, Columna_Origen in Diccionario_Equivalencias.items():
        if Columna_Origen in DataFrame_Origen.columns:
            DataFrame_Destino[Columna_Destino] = (
                DataFrame_Origen[Columna_Origen]
            )
    return DataFrame_Destino

# 6. Cargar_Diccionario_Valores_Predeterminados: Carga valores por defecto.
def Cargar_Diccionario_Valores_Predeterminados(Ruta_Json):

    """
    Carga un diccionario de valores predeterminados para el DataFrame 
    destino.

    Args:
        Ruta_Json (str): Ruta al archivo JSON.

    Returns:
        dict: Diccionario de valores predeterminados.

    Example:
        Valores_Predeterminados = (
            Cargar_Diccionario_Valores_Predeterminados("default.json")
        )

    """

    with open(Ruta_Json, 'r') as Archivo:
        return json.load(Archivo)
    
# 7. Rellenar_Valores_Predeterminados: Rellena valores faltantes.
def Rellenar_Valores_Predeterminados(DataFrame_Destino, 
                                   Diccionario_Valores_Predeterminados):

    """
    Rellena los valores faltantes en el DataFrame destino según el 
    diccionario de valores predeterminados. Solo rellena celdas vacías, 
    preservando los valores existentes.

    Args:
        DataFrame_Destino (pd.DataFrame): DataFrame destino.
        Diccionario_Valores_Predeterminados (dict): Diccionario de valores.

    Returns:
        pd.DataFrame: DataFrame destino con los valores rellenados.

    Example:
        DataFrame_Final = Rellenar_Valores_Predeterminados(
            DataFrame_Final, 
            Valores_Predeterminados
        )

    """
    
    # Crear copia limpia del DataFrame de entrada.
    DataFrame_Resultado = DataFrame_Destino.copy()
    
    for Columna, Valor_Predeterminado in (
        Diccionario_Valores_Predeterminados.items()
    ):
        if (Columna in DataFrame_Resultado.columns and 
            Valor_Predeterminado is not None):
            
            # Convertir listas a strings si están presentes.
            if isinstance(Valor_Predeterminado, list):
                Valor_Predeterminado = str(Valor_Predeterminado)
            
            # Verificar si la columna está completamente vacía.
            Esta_Vacia = DataFrame_Resultado[Columna].isna().all()
            
            if Esta_Vacia:
                # Si la columna está vacía, rellenar con valor predeterminado.
                DataFrame_Resultado[Columna] = Valor_Predeterminado
            else:
                # Si la columna tiene valores, solo rellenar valores NA.
                DataFrame_Resultado.loc[
                    DataFrame_Resultado[Columna].isna(), 
                    Columna
                ] = Valor_Predeterminado
    
    return DataFrame_Resultado

# 8. Eliminar valores del diccionario de errores.
def Eliminar_Valor_Especifico(
   Diccionario: dict, 
   Valor_A_Eliminar: Any
) -> dict:

   """
   Elimina recursivamente todos los pares clave-valor donde el valor coincide 
   con el especificado.

   Args:
       Diccionario (dict): Diccionario a procesar.
       Valor_A_Eliminar (Any): Valor a buscar y eliminar.

   Returns:
       dict: Diccionario procesado sin los pares que contenían el valor.

   Examples:
       >>> D = {'a': 1, 'b': {'c': 1, 'd': 2}, 'e': {'f': {'g': 1}}}
       >>> Eliminar_Valor_Especifico(D, 1)
       {'b': {'d': 2}, 'e': {}}

   """

   Diccionario_Limpio = {}
   
   for Clave, Valor in Diccionario.items():
       if isinstance(Valor, dict):
           Resultado = Eliminar_Valor_Especifico(Valor, Valor_A_Eliminar)
           if Resultado:
               Diccionario_Limpio[Clave] = Resultado
       elif Valor != Valor_A_Eliminar:
           Diccionario_Limpio[Clave] = Valor
           
   return Diccionario_Limpio

# 9. Eliminar claves del diccionario de errores.
def Eliminar_Clave_Especifica(
    Diccionario: dict, 
    Clave_A_Eliminar: str
) -> dict:

    """
    Elimina recursivamente todos los pares donde la clave coincide con 
    la especificada.

    Args:
        Diccionario (dict): Diccionario a procesar.
        Clave_A_Eliminar (str): Clave a buscar y eliminar.

    Returns:
        dict: Diccionario procesado sin los pares que contenían la clave.

    Examples:
        >>> D = {'a': 1, 'b': {'a': 2, 'c': 3}, 'd': {'e': {'a': 4}}}
        >>> Eliminar_Clave_Especifica(D, 'a')
        {'b': {'c': 3}, 'd': {'e': {}}}

    """

    Diccionario_Limpio = {}
    
    for Clave, Valor in Diccionario.items():
        if Clave != Clave_A_Eliminar:
            if isinstance(Valor, dict):
                Diccionario_Limpio[Clave] = Eliminar_Clave_Especifica(Valor, Clave_A_Eliminar)
            else:
                Diccionario_Limpio[Clave] = Valor
            
    return Diccionario_Limpio

# 10. Filtrar por fechas.
def Filtrar_DataFrame_Por_Fechas(df: pd.DataFrame, 
                                 Columna_Fecha: str, 
                                 Fecha_Inicio: datetime.datetime, 
                                 Fecha_Final: datetime.datetime):

    """
    Filtra un DataFrame para incluir solo las filas dentro de un rango de fechas.
    
    Parámetros:
    df (pandas.DataFrame): DataFrame a filtrar
    Columna_Fecha (str): Nombre de la columna con fechas
    Fecha_Inicio (datetime): Fecha de inicio del rango
    Fecha_Final (datetime): Fecha final del rango
    
    Retorna:
    pandas.DataFrame: DataFrame filtrado

    """

    # Convertir la columna a datetime con parseo flexible.
    if df[Columna_Fecha].dtype == 'object':
        df[Columna_Fecha] = df[Columna_Fecha].apply(dateutil.parser.parse)
    
    # Filtrar el DataFrame.
    df_Filtrado = df[(df[Columna_Fecha] >= Fecha_Inicio) & (df[Columna_Fecha] <= Fecha_Final)].copy()
    df_Filtrado[Columna_Fecha] = df_Filtrado[Columna_Fecha].dt.strftime('%d/%m/%Y')
    
    return df_Filtrado

# 11. Extraer_Unicos_Y_Eliminar_Columna: Extraer usuario y contraseña.
def Extraer_Unicos_Y_Eliminar_Columna(df, Nombre_Columna):

    """
    Extrae los valores únicos de una columna de un DataFrame y luego elimina esa columna.
    
    Args:
        df (pandas.DataFrame): El DataFrame del cual extraer los valores únicos y eliminar la columna.
        Nombre_Columna (str): El nombre de la columna a procesar.
        
    Returns:
        tuple: Una tupla que contiene dos elementos:
            - Una lista con los valores únicos de la columna especificada.
            - El DataFrame original con la columna especificada eliminada.
            
    Example:
        >>> import pandas as pd
        >>> df = pd.DataFrame({'A': [1, 2, 3, 3, 4], 'B': [5, 6, 7, 8, 9]})
        >>> Unicos, df_modificado = Extraer_Unicos_Y_Eliminar_Columna(df, 'A')
        >>> print(Unicos)
        [1, 2, 3, 4]
        >>> print(df_modificado)
           B
        0  5
        1  6
        2  7
        3  8
        4  9

    """
    
    Valores_Unicos = df[Nombre_Columna].unique().tolist()
    df = df.drop(columns = [Nombre_Columna])
    
    return Valores_Unicos, df

# 12. Partir DataFrame por Empresa y Punto de Venta.
def Partir_DataFrame_Por_Columna(df, Columna):

    """
    Divide un DataFrame en varios DataFrames según los valores únicos de una columna especificada.

    Args:
    DF (pandas.DataFrame): El DataFrame a dividir.
    Columna (str): El nombre de la columna por la cual dividir el DataFrame.
    
    Returns:
        list: Una lista de diccionarios, donde cada diccionario contiene dos claves:
            - La primera clave es el nombre de la columna y su valor es un valor único de la columna.
            - La segunda clave es 'DF' y su valor es el DataFrame filtrado sin la columna especificada.
            
    Example:
        >>> import pandas as pd
        >>> df = pd.DataFrame({'Categoria': ['A', 'B', 'A', 'C', 'B'], 'Valor': [1, 2, 3, 4, 5]})
        >>> Resultado = Partir_DataFrame_Por_Columna(df, 'Categoria')
        >>> print(Resultado)

        [{'Categoria': 'A', 'df': df_A}, 
        {'Categoria': 'B', 'df': df_B},
        {'Categoria': 'C', 'df': df_C}]

    """

    Valores_Unicos = df[Columna].unique()
    Lista_Resultados = []

    for Valor in Valores_Unicos:
        
        DF_Filtrado = df[df[Columna] == Valor]
        DF_Filtrado = DF_Filtrado.drop(columns = [Columna])
        
        Diccionario_Resultado = {
            Columna: Valor,
            'df': DF_Filtrado
        }
        
        Lista_Resultados.append(Diccionario_Resultado)
        
    return Lista_Resultados


    """
    Ordena un DataFrame por su columna de fechas de forma ascendente.

    Args:
        DataFrame_Entrada (pd.DataFrame): DataFrame a ordenar con columna 'Fecha'.

    Returns:
        pd.DataFrame: DataFrame ordenado por fecha de forma ascendente.

    Example:
        >>> DataFrame_Final = Ordenar_DataFrame_Por_Fechas(DataFrame_Final)

    """

    # Crear copia para no modificar el original.
    DataFrame_Ordenado = DataFrame_Entrada.copy()

    # Convertir fechas a datetime para asegurar ordenamiento correcto.
    DataFrame_Ordenado['Fecha'] = pd.to_datetime(
        DataFrame_Ordenado['Fecha'], 
        format = '%d/%m/%Y'
    )

    # Ordenar por fecha de forma ascendente.
    DataFrame_Ordenado = DataFrame_Ordenado.sort_values('Fecha')

    # Volver a convertir fechas al formato original.
    DataFrame_Ordenado['Fecha'] = DataFrame_Ordenado['Fecha'].dt.strftime(
        '%d/%m/%Y'
    )

    return DataFrame_Ordenado