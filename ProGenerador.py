import Paquetes.PaqGenerador as df
from Globales import *
from datetime import datetime, timedelta
from Validacion import *
import ast
from pprint import pprint

# ---------------------------------------------------------------------- #
# Database del usuario: DataFrame_Documento.
# ---------------------------------------------------------------------- #

Ruta_Archivo = Base_Datos_Facturacion
DataFrame_Documento = df.Importar_Documento(Ruta_Archivo)

# ---------------------------------------------------------------------- #
# Columnas de usuario: Lista_Columnas_Documento.
# ---------------------------------------------------------------------- #

Lista_Columnas_Documento = df.Leer_Columnas(DataFrame_Documento)

# ---------------------------------------------------------------------- #
# Datos de equivalencias de columnas: Diccionario_Equivalencias.
# ---------------------------------------------------------------------- #

Ruta_Equivalencias = Json_Equivalencias
Diccionario_Equivalencias = (
    df.Cargar_Diccionario_Equivalencias(Ruta_Equivalencias)
)

# ---------------------------------------------------------------------- #
# Datos de valores por defecto: Diccionario_Valores_Predeterminados.
# ---------------------------------------------------------------------- #

# JSON de opciones por defecto a diccionario.
Ruta_Valores_Predeterminados = Json_Valores_Predeterminados
Diccionario_Valores_Predeterminados = (
    df.Cargar_Diccionario_Valores_Predeterminados(
        Ruta_Valores_Predeterminados
    )
)

# ---------------------------------------------------------------------- #
# Columnas de la database final a facturar: Lista_Columnas_Final.
# ---------------------------------------------------------------------- #
 
Lista_Columnas_Final = [
    "Usuario_AFIP",
    "Contrasena_AFIP",
    
    "Empresa",
    
    "Punto_Venta", 
    "Comprobante",
    
    "Fecha",
    "Concepto",
    "Moneda_Extranjera",
    "Pago_En_Misma_Moneda",
    "Tipo_Moneda_Extranjera",
    "Tipo_Cambio", 
    "Actividad_Asociada",
    "Referencia",
    
    "IVA",
    "Tipo_DNI",
    "Numero_DNI",
    "Apellido_Nombre_Razon_Social",
    "Domicilio_Comercial",
    "Correo_Electronico",
    "Tipo_Pago",
    "Tipo_Debito",
    "Numero_Debito",
    "Tipo_Credito", 
    "Numero_Credito",
    "Mas_Un_Comprador",
    "Tipo_Remito",
    "Punto_Venta_Remito",
    "Comprobante_Remito",
    "Fecha_Remito",
    
    "Codigo",
    "Producto",
    "Cantidad",
    "Unidad_Medida",
    "Precio_Unitario",
    "Bonificacion_Porcentual",
    "Bonificacion_Monto",
    "Decimales_Precio",
    "Decimales_Cantidad",
    "Tipo_Tributo",
    "Detalle_Tributo",
    "Base_Imponible_Tributo",
    "Alicuota_Tributo"
]

# ---------------------------------------------------------------------- #
# Databases finales a facturar: DataFrames_Finales.
# ---------------------------------------------------------------------- #

# Creación de DataFrame_Final vacío.
DataFrame_Final = df.Crear_DataFrame_Final(Lista_Columnas_Final)

# Rellenar columnas de DataFrame_Final.
DataFrame_Final = df.Mapear_Columnas(
    DataFrame_Documento, 
    DataFrame_Final, 
    Diccionario_Equivalencias
)

# Rellenar valores vacíos restantes.
DataFrame_Final = df.Rellenar_Valores_Predeterminados(
    DataFrame_Final, 
    Diccionario_Valores_Predeterminados
)

# ---------------------------------------------------------------------- #
# Extraer días y calcular fechas.
# ---------------------------------------------------------------------- #

# Calcular día de hoy.
Fecha_Hoy = datetime.now()

if Diccionario_Valores_Predeterminados['Dias_Previos'] is not None:
    Fecha_Inicio = (
        Fecha_Hoy - timedelta(
            days = Diccionario_Valores_Predeterminados['Dias_Previos']
        )
    )

if Diccionario_Valores_Predeterminados['Ignorar_Dia_Actual'] == True:
    Fecha_Final = (Fecha_Hoy - timedelta(days = 1))
else:
    Fecha_Final = Fecha_Hoy

# ---------------------------------------------------------------------- #
# Formatear columnas.
# ---------------------------------------------------------------------- #

Columnas_Lista = [
   'Actividad_Asociada', 'Referencia', 
   'Tipo_Pago', 'Tipo_Debito', 'Tipo_Credito',
   'Tipo_Remito', 'Punto_Venta_Remito', 'Comprobante_Remito', 'Fecha_Remito',
   'Tipo_Tributo', 'Detalle_Tributo', 'Base_Imponible_Tributo', 'Alicuota_Tributo',
   "Codigo", "Producto", "Cantidad", "Unidad_Medida", "Precio_Unitario",
   "Bonificacion_Porcentual", "Bonificacion_Monto"
]

DataFrame_Final[Columnas_Lista] = DataFrame_Final[Columnas_Lista].apply(
    lambda Columna: Columna.apply(
        lambda x: [] if pd.isna(x) else [str(x).strip()]
    )
)

# Pasar a string la columna fechas.
DataFrame_Final['Fecha'] = DataFrame_Final['Fecha'].apply(
    lambda x: x.strftime('%d/%m/%Y') 
    if isinstance(x, (pd.Timestamp, datetime)) 
    else x
)

# ---------------------------------------------------------------------- #
# Validar datos del DataFrame_Final.
# ---------------------------------------------------------------------- #

# Validación de columnas.

# Inicio.
Resultado_Comprobante = DataFrame_Final['Comprobante'].apply(lambda x: Validar_Contenido_En_Iterable([x], Comprobantes))
Resultado_Fecha = DataFrame_Final['Fecha'].apply(Validar_Fecha)

# Tipo de producto.
Resultado_Concepto = DataFrame_Final['Concepto'].apply(lambda x: Validar_Contenido_En_Iterable([x], Conceptos))

# Moneda extranjera.
Resultado_Moneda_Extranjera = DataFrame_Final['Moneda_Extranjera'].apply(lambda x: isinstance(x, bool))
Resultado_Pago_En_Misma_Moneda = DataFrame_Final['Pago_En_Misma_Moneda'].apply(lambda x: isinstance(x, bool))
Resultado_Tipo_Moneda_Extranjera = DataFrame_Final['Tipo_Moneda_Extranjera'].apply(lambda x: Validar_Contenido_En_Iterable([x], Monedas))
Resultado_Tipo_Cambio = DataFrame_Final['Tipo_Cambio'].apply(lambda x: Validar_Float_Rango(x, Minimo = 0))

# Actividad y referencia.
Resultado_Actividad_Asociada = DataFrame_Final['Actividad_Asociada'].apply(Validar_Lista)
Resultado_Referencia = DataFrame_Final['Referencia'].apply(Validar_Lista)

# Comprador.
Resultado_IVA = DataFrame_Final['IVA'].apply(lambda x: Validar_Contenido_En_Iterable([x], IVAS))
Resultado_Tipo_DNI = DataFrame_Final['Tipo_DNI'].apply(lambda x: Validar_Contenido_En_Iterable([x], Tipos_DNI))
Resultado_Numero_DNI = DataFrame_Final.apply(
    lambda row: (
        Validar_Pasaporte(row['Numero_DNI']) 
        if row['Tipo_DNI'] == 'Pasaporte'
        else Validar_Int_Rango(row['Numero_DNI'], Minimo=0) and len(str(row['Numero_DNI'])) == 11
        if row['Tipo_DNI'] in ['CUIT', 'CUIL', 'CDI']
        else Validar_Int_Rango(row['Numero_DNI'], Minimo=0) and len(str(row['Numero_DNI'])) in [7, 8]
        if row['Tipo_DNI'] in ['DNI', 'LE', 'LC']
        else True  # Para el resto de tipos, aceptamos cualquier valor por ahora.
    ), 
    axis = 1
)
Resultado_Apellido_Nombre = DataFrame_Final['Apellido_Nombre_Razon_Social'].apply(lambda x: isinstance(x, str))
Resultado_Domicilio = DataFrame_Final['Domicilio_Comercial'].apply(Validar_Domicilio)
Resultado_Email = DataFrame_Final['Correo_Electronico'].apply(Validar_Correo_Electronico)

# Pago.
Resultado_Tipo_Pago = DataFrame_Final['Tipo_Pago'].apply(lambda x: Validar_Lista(x) and Validar_Elementos_Lista(x, lambda y: Validar_Contenido_En_Iterable([y], Tipos_Pago)))
Resultado_Tipo_Debito = DataFrame_Final['Tipo_Debito'].apply(lambda x: Validar_Lista(x) and Validar_Elementos_Lista(x, lambda y: Validar_Contenido_En_Iterable([y], Tipos_Debito)))
Resultado_Numero_Debito = DataFrame_Final['Numero_Debito'].apply(lambda x: Validar_Tarjeta_Credito_Debito(x))
Resultado_Tipo_Credito = DataFrame_Final['Tipo_Credito'].apply(lambda x: Validar_Lista(x) and Validar_Elementos_Lista(x, lambda y: Validar_Contenido_En_Iterable([y], Tipos_Credito)))
Resultado_Numero_Credito = DataFrame_Final['Numero_Credito'].apply(lambda x: Validar_Tarjeta_Credito_Debito(x))
Resultado_Mas_Un_Comprador = DataFrame_Final['Mas_Un_Comprador'].apply(lambda x: isinstance(x, bool))

# Remitos.
Resultado_Tipo_Remito = DataFrame_Final['Tipo_Remito'].apply(lambda x: Validar_Lista(x) and Validar_Elementos_Lista(x, lambda y: Validar_Contenido_En_Iterable([y], Tipos_Remito)))
Resultado_Punto_Venta_Remito = DataFrame_Final['Punto_Venta_Remito'].apply(Validar_Lista)
Resultado_Comprobante_Remito = DataFrame_Final['Comprobante_Remito'].apply(Validar_Lista)
Resultado_Fecha_Remito = DataFrame_Final['Fecha_Remito'].apply(lambda x: Validar_Lista(x) and Validar_Elementos_Lista(x, Validar_Fecha))

# Productos.
Resultado_Codigo = DataFrame_Final['Codigo'].apply(lambda x: Validar_Int_Rango(x, Minimo = 0))
Resultado_Cantidad = DataFrame_Final['Cantidad'].apply(lambda x: Validar_Elementos_Lista(x, lambda y: Validar_Float_Rango(y, Minimo = 1)))
Resultado_Unidad_Medida = DataFrame_Final['Unidad_Medida'].apply(lambda x: Validar_Elementos_Lista(x, lambda y: Validar_Contenido_En_Iterable([y], Unidades_Medida)))
Resultado_Precio_Unitario = DataFrame_Final['Precio_Unitario'].apply(lambda x: Validar_Elementos_Lista(x, lambda y: Validar_Float_Rango(y, Minimo = 1, Maximo = 100000)))
Resultado_Bonificacion_Porcentual = DataFrame_Final['Bonificacion_Porcentual'].apply(lambda x: Validar_Elementos_Lista(x, lambda y: Validar_Float_Rango(y, Minimo=1)))
Resultado_Bonificacion_Monto = DataFrame_Final['Bonificacion_Monto'].apply(lambda x: Validar_Elementos_Lista(x, lambda y: Validar_Float_Rango(y, Minimo = 1)))
Resultado_Decimales_Precio = DataFrame_Final['Decimales_Precio'].apply(lambda x: Validar_Contenido_En_Iterable([x], Decimales_Precio))
Resultado_Decimales_Cantidad = DataFrame_Final['Decimales_Cantidad'].apply(lambda x: Validar_Contenido_En_Iterable([x], Decimales_Cantidad))

# Tributos.
Resultado_Tipo_Tributo = DataFrame_Final['Tipo_Tributo'].apply(lambda x: Validar_Lista(x) and Validar_Elementos_Lista(x, lambda y: Validar_Contenido_En_Iterable([y], Tipos_Tributo)))
Resultado_Detalle_Tributo = DataFrame_Final['Detalle_Tributo'].apply(Validar_Lista)
Resultado_Base_Imponible = DataFrame_Final['Base_Imponible_Tributo'].apply(lambda x: Validar_Lista(x) and Validar_Elementos_Lista(x, lambda y: Validar_Float_Rango(y, Minimo=1)))
Resultado_Alicuota = DataFrame_Final['Alicuota_Tributo'].apply(lambda x: Validar_Lista(x) and Validar_Elementos_Lista(x, lambda y: Validar_Float_Rango(y, Minimo=0)))

# ---------------------------------------------------------------------- #
# Recoger errores.
# ---------------------------------------------------------------------- #

# Calcular errores.
# Diccionario para almacenar los errores.
Errores = {}

# Recorrer cada resultado de validación.
for Nombre_Validacion, Resultado_Validacion in [
   ('Comprobante', Resultado_Comprobante),
   ('Fecha', Resultado_Fecha),
   ('Concepto', Resultado_Concepto),
   ('Moneda_Extranjera', Resultado_Moneda_Extranjera),
   ('Pago_En_Misma_Moneda', Resultado_Pago_En_Misma_Moneda),
   ('Tipo_Moneda_Extranjera', Resultado_Tipo_Moneda_Extranjera),
   ('Tipo_Cambio', Resultado_Tipo_Cambio),
   ('Actividad_Asociada', Resultado_Actividad_Asociada),
   ('Referencia', Resultado_Referencia),
   ('IVA', Resultado_IVA),
   ('Tipo_DNI', Resultado_Tipo_DNI),
   ('Numero_DNI', Resultado_Numero_DNI),
   ('Apellido_Nombre_Razon_Social', Resultado_Apellido_Nombre),
   ('Domicilio_Comercial', Resultado_Domicilio),
   ('Correo_Electronico', Resultado_Email),
   ('Tipo_Pago', Resultado_Tipo_Pago),
   ('Tipo_Debito', Resultado_Tipo_Debito),
   ('Numero_Debito', Resultado_Numero_Debito),
   ('Tipo_Credito', Resultado_Tipo_Credito),
   ('Numero_Credito', Resultado_Numero_Credito),
   ('Mas_Un_Comprador', Resultado_Mas_Un_Comprador),
   ('Tipo_Remito', Resultado_Tipo_Remito),
   ('Punto_Venta_Remito', Resultado_Punto_Venta_Remito),
   ('Comprobante_Remito', Resultado_Comprobante_Remito),
   ('Fecha_Remito', Resultado_Fecha_Remito),
   ('Codigo', Resultado_Codigo),
   ('Cantidad', Resultado_Cantidad),
   ('Unidad_Medida', Resultado_Unidad_Medida),
   ('Precio_Unitario', Resultado_Precio_Unitario),
   ('Bonificacion_Porcentual', Resultado_Bonificacion_Porcentual),
   ('Bonificacion_Monto', Resultado_Bonificacion_Monto),
   ('Decimales_Precio', Resultado_Decimales_Precio),
   ('Decimales_Cantidad', Resultado_Decimales_Cantidad),
   ('Tipo_Tributo', Resultado_Tipo_Tributo),
   ('Detalle_Tributo', Resultado_Detalle_Tributo),
   ('Base_Imponible_Tributo', Resultado_Base_Imponible),
   ('Alicuota_Tributo', Resultado_Alicuota)
]:
   # Obtener índices donde hay False.
   Indices_False = Resultado_Validacion[~Resultado_Validacion].index
   
   # Si hay errores en esta columna.
   if len(Indices_False) > 0:
       Errores[Nombre_Validacion] = {}
       
       # Para cada error encontrado.
       for i, Indice in enumerate(Indices_False, 1):
           Errores[Nombre_Validacion][f'Error_{i}'] = {
               'Fila': Indice,
               'Valor': DataFrame_Final.loc[Indice, Nombre_Validacion]
           }

# Columnas mapeadas en el archivo de equivalencias.
Diccionario_Columnas_Mapeadas = df.Eliminar_Valor_Especifico(
   Diccionario_Equivalencias, 
   None
)

Lista_Columnas_Mapeadas = list(Diccionario_Columnas_Mapeadas.keys())

assert ['Fecha', 'Descripcion', 'Precio_Unitario'] not in Lista_Columnas_Mapeadas, f'En el Excel falta alguna columna esencial: Fecha, Descripción del producto, o Precio unitario. O, en todo caso, no se emparejó correctamente. Los emparejamientos son los siguientes: {Diccionario_Equivalencias}.'

Lista_Columnas_No_Mapeadas = list(set(Lista_Columnas_Final) - set(Lista_Columnas_Mapeadas))

# Borrar columnas analizadas en la validación que no están mapeadas.
for Columna in Lista_Columnas_No_Mapeadas:
    Errores = df.Eliminar_Clave_Especifica(
                                Errores, 
                                Columna
                                )

if len(Errores) > 0:
    print("Errores:")
    pprint(Errores, indent = 4)

#assert len(Errores) == 0, 'Errores de validación encontrados.'

# ---------------------------------------------------------------------- #
# Filtrar DataFrame_Final por fechas.
# ---------------------------------------------------------------------- #

DataFrame_Final = df.Filtrar_DataFrame_Por_Fechas(DataFrame_Final, 
                                                  'Fecha', 
                                                  Fecha_Inicio, 
                                                  Fecha_Final)

# ---------------------------------------------------------------------- #
# Mapear DataFrame_Final con diccionarios.
# ---------------------------------------------------------------------- #

Columnas_A_Mapear = ['Comprobante', 'Concepto', 'IVA']
Mapeos = [Mapeo_Comprobantes, Mapeo_Conceptos, Mapeo_IVAS]

for i in range(0, len(Columnas_A_Mapear)):
    Columna_Mapeada = DataFrame_Final[Columnas_A_Mapear[i]].map(Mapeos[i])
    Mascara_Na = Columna_Mapeada.isna()
    DataFrame_Final.loc[Mascara_Na, Columnas_A_Mapear[i]] = DataFrame_Final.loc[Mascara_Na, Columnas_A_Mapear[i]]
    DataFrame_Final[Columnas_A_Mapear[i]] = DataFrame_Final[Columnas_A_Mapear[i]].infer_objects()
    
# Mapear lista de métodos de pago a sus valores numéricos. 
for Indice, Fila in DataFrame_Final.iterrows():
    Lista_Tipos_Pago = Fila['Tipo_Pago']
    Nueva_Lista_Tipos_Pago = [Mapeo_Tipos_Pago[Tipo_Pago] for Tipo_Pago in Lista_Tipos_Pago]
    DataFrame_Final.at[Indice, 'Tipo_Pago'] = Nueva_Lista_Tipos_Pago

# ---------------------------------------------------------------------- #
# Por las dudas, convertir todas las columnas a string.
# ---------------------------------------------------------------------- #

#for Columna in DataFrame_Final.columns:
#   Mascara_No_Nulos = DataFrame_Final[Columna].notna()
#   DataFrame_Final.loc[Mascara_No_Nulos, Columna] = DataFrame_Final.loc[Mascara_No_Nulos, Columna].astype(str)

# ---------------------------------------------------------------------- #
# Extraer Usuario y Contraseña.
# ---------------------------------------------------------------------- #

Usuario, DataFrame_Final = df.Extraer_Unicos_Y_Eliminar_Columna(DataFrame_Final, 'Usuario_AFIP')
Contrasena, DataFrame_Final = df.Extraer_Unicos_Y_Eliminar_Columna(DataFrame_Final, 'Contrasena_AFIP')

Usuario = Usuario
Contrasena = Contrasena

# ---------------------------------------------------------------------- #
# Ordenar DataFrame_Final por fecha.
# ---------------------------------------------------------------------- #

DataFrame_Final = DataFrame_Final.sort_values(by = 'Fecha')

# ---------------------------------------------------------------------- #
# Partir DataFrame_Final en Empresas y Puntos de Venta.
# ---------------------------------------------------------------------- #

# Creamos los df pertinentes para cada Empresa.
Lista_dfs_Empresas = df.Partir_DataFrame_Por_Columna(DataFrame_Final, 'Empresa')

# Creamos los df pertinentes para cada Punto de venta.
for Empresa in Lista_dfs_Empresas:
    df_Empresa = Empresa['df']
    Empresa['Puntos_Venta'] = df.Partir_DataFrame_Por_Columna(DataFrame_Final, 'Punto_Venta')
    del Empresa['df']
