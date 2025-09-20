import mercadopago as mp
import json
from pathlib import Path

# Ubicación de este script.
Ruta_Script = Path.cwd()
Ruta_Carpeta_Botafip = str(Ruta_Script.parent.absolute())

import sys
sys.path.append(Ruta_Carpeta_Botafip)
from Globales import *

class Generador_Pagos_Recurrentes:

    """
    Clase para generar enlaces de pago recurrentes para Mercado Pago.

    Esta clase maneja la creación de enlaces de pago basados en 
    suscripciones con facturación mensual recurrente.

    Attributes:
        Token_Acceso (str): Token de acceso a la API de Mercado Pago.
        Cliente_Sdk (mp.SDK): Cliente SDK para interacciones con la API.

    """

    def __init__(self, Token_Acceso: str):

        """
        Inicializa el Generador de Pagos Recurrentes.

        Args:
            Token_Acceso (str): Token de acceso a la API de Mercado Pago.

        Raises:
            ValueError: Si Token_Acceso no se proporciona o es inválido.

        """

        if not Token_Acceso:
            raise ValueError(
                "Se requiere un Token de Acceso válido de Mercado Pago."
            )
        
        self.Cliente_Sdk = mp.SDK(Token_Acceso)

    def Crear_Enlace_Suscripcion_Mensual(
        self, 
        Detalles_Producto: dict, 
        Id_Usuario: int
    ) -> dict:
        
        """
        Genera un enlace de pago recurrente mensual.

        Args:
            Detalles_Producto (dict): Diccionario con detalles del producto.
                Claves esperadas:
                - 'Title': Nombre del producto
                - 'Unit_Price': Precio mensual
                - 'Currency_Id': Moneda (ej: 'ARS', 'USD')
            Id_Usuario (int): Identificador del usuario.

        Returns:
            dict: Detalles del enlace de pago incluyendo URL e identificador.

        Raises:
            Exception: Si falla la creación del enlace.

        """

        try:

            # Configuración de la preferencia de suscripción.
            Preferencia_Suscripcion = {
                "items": [
                    {
                        "title": Detalles_Producto['Title'],
                        "quantity": 1,
                        "unit_price": Detalles_Producto['Unit_Price'],
                        "currency_id": Detalles_Producto.get(
                            'Currency_Id', 
                            'ARS'
                        )
                    }
                ],
                "auto_recurring": {
                    "frequency": 1,
                    "frequency_type": "months",
                    "transaction_amount": Detalles_Producto['Unit_Price'],
                    "currency_id": Detalles_Producto.get(
                        'Currency_Id', 
                        'ARS'
                    ),
                    "start_date": "2025-01-01T00:00:00.000-03:00",
                    "end_date": "2025-12-31T00:00:00.000-03:00"
                },
                "payer_email": "test_user@test.com",
                "back_url": "https://www.yoursite.com",
                "reason": Detalles_Producto['Title'],
                "metadata": {
                    "User_Id": Id_Usuario
                }
            }

            # Crear la preferencia de suscripción.
            Respuesta_Preferencia = self.Cliente_Sdk.preference().create(
                Preferencia_Suscripcion
            )

            return {
                "Url_Pago": Respuesta_Preferencia['response']['init_point'],
                "Id_Pago": Respuesta_Preferencia['response']['id']
            }

        except Exception as Error_Creacion:
            print(f"Error al crear enlace de suscripción: {Error_Creacion}")
            raise

    def Actualizar_Datos_Usuario(self, Id_Pago: str):

        """
        Actualiza los datos del usuario en el archivo JSON según la 
        información del pago.

        Este método obtiene los detalles del pago usando el Id_Pago 
        proporcionado, extrae el ID del usuario de los metadatos del pago, 
        lee el archivo User.json, actualiza los datos de suscripción y el 
        historial de pagos, y escribe los datos actualizados en el archivo.

        Args:
            Id_Pago (str): El ID del pago para obtener la información.

        Raises:
            Exception: Si hay un error al actualizar los datos del usuario.

        """

        try:
            
            # Obtener detalles del pago.
            Informacion_Pago = self.Cliente_Sdk.payment().get(Id_Pago)

            # Obtener ID de usuario de los metadatos del pago.
            Id_Usuario = Informacion_Pago['response']['metadata']['User_Id']

            # Leer archivo JSON.
            with open(Json_Usuario, 'r') as Archivo:
                Datos_Usuario = json.load(Archivo)

            # Actualizar datos de suscripción e historial de pagos.
            Datos_Usuario['User_Data']['Subscription'] = {
                'Status': 'Active',
                'Start_Date': Informacion_Pago['response']['date_created'],
                'End_Date': Informacion_Pago['response']['date_approved'],
                'Subscription_Id': Informacion_Pago['response']['id']
            }

            Datos_Usuario['User_Data']['Payment_History'].append({
                'Date': Informacion_Pago['response']['date_approved'],
                'Amount': Informacion_Pago['response']['transaction_amount'],
                'Payment_Id': Informacion_Pago['response']['id']
            })

            # Escribir datos actualizados en el archivo JSON.
            with open(Json_Usuario, 'w') as Archivo:
                json.dump(
                    Datos_Usuario, 
                    Archivo, 
                    indent = 4
                )

        except Exception as Error_Actualizacion:
            print(
                f'Error al actualizar datos de usuario: {Error_Actualizacion}'
            )
            raise

# Cuentas de prueba.
# TESTUSER1734379007 - XXtQpaALPW
# TESTUSER169073733 - k5jTSpv0hI