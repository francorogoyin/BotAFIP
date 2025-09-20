from Globales import *
from Validacion import *
from Paquetes.PaqPago import Generador_Pagos_Recurrentes
import json

# Obtención del ID de usuario desde el archivo JSON de configuración.
with open(Json_Usuario, 'r', encoding = 'utf-8') as Archivo_Usuario:
    Json_Datos_Usuario = json.load(Archivo_Usuario)

Identificador_Usuario = Json_Datos_Usuario.get("User_Data", {}).get(
    "ID", 
    None
)

# Información del producto para la suscripción premium.
Informacion_Producto = {
    'Title': 'BotAFIP Premium',
    'Unit_Price': 2999.99,
    'Currency_Id': 'ARS'
}

# Creación del objeto generador de pagos recurrentes.
Generador_Recurrente = Generador_Pagos_Recurrentes(Token_Acceso_MP)

# Generación del enlace de pago para la suscripción.
try:
    Enlace_Suscripcion = (
        Generador_Recurrente.Crear_Enlace_Suscripcion_Mensual(
            Informacion_Producto, 
            Identificador_Usuario
        )
    )
except Exception as Error_Generacion:
    print(f"Error al generar el enlace de suscripción: {Error_Generacion}")