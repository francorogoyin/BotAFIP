import re
from typing import Callable, Dict, List, Union, Any, Optional, Iterable, TypeVar
import pandas as pd
from datetime import datetime

T = TypeVar('T')

def Validar_Columna(
    Dataframe: pd.DataFrame,
    Nombre_Columna: str,
    Funcion_Validacion: Callable[[Any], bool]
) -> Dict[str, Union[bool, List[str], List[Union[int, str]]]]:
    
    """
    Valida una columna específica del DataFrame utilizando la función de 
    validación proporcionada.

    Args:
        Dataframe (pd.DataFrame): DataFrame que contiene los datos a validar.
        Nombre_Columna (str): Nombre de la columna a validar.
        Funcion_Validacion (callable): Función que realiza la validación 
            específica.

    Returns:
        dict: Diccionario con los resultados de la validación conteniendo:
            - 'Es_Valido': bool indicando si toda la columna es válida.
            - 'Errores': lista de índices donde se encontraron errores.
            - 'Mensajes': lista de mensajes de error correspondientes.

    """

    Resultado = {
        'Es_Valido': True,
        'Errores': [] if True else None,  # Inicialización explícita.
        'Mensajes': [] if True else None  # Inicialización explícita.
    }

    try:
        if Nombre_Columna not in Dataframe.columns:
            Resultado['Es_Valido'] = False
            Resultado['Errores'].append(Nombre_Columna)
            Resultado['Mensajes'].append(
                f"La columna {Nombre_Columna} no existe en el DataFrame."
            )
            return Resultado

        for Indice, Valor in Dataframe[Nombre_Columna].items():
            try:
                Es_Valido = Funcion_Validacion(Valor)
                
                if not Es_Valido:
                    Resultado['Es_Valido'] = False
                    Resultado['Errores'].append(Indice)
                    Resultado['Mensajes'].append(
                        f"Valor inválido en fila {Indice}: {Valor}"
                    )
                    
            except Exception as Error:
                Resultado['Es_Valido'] = False
                Resultado['Errores'].append(Indice)
                Resultado['Mensajes'].append(
                    f"Error en fila {Indice}: {str(Error)}"
                )

    except Exception as Error:
        Resultado['Es_Valido'] = False
        Resultado['Errores'].append("Error_General")
        Resultado['Mensajes'].append(f"Error general: {str(Error)}")

    return Resultado

def Validar_Elementos_Lista(Lista_Valores, Funcion_Validacion):

    """
    Valida que todos los elementos de una lista cumplan con una función de validación.
    
    Parámetros:
    Lista_Valores (list): Lista de valores a validar.
    Funcion_Validacion (callable): Función de validación a aplicar a cada elemento.
    
    Retorna:
    bool: True si todos los elementos cumplen la validación, False en caso contrario.

    """

    return all(Funcion_Validacion(Valor) for Valor in Lista_Valores)

def Validar_Lista(Valor):

    """
    Valida que un Valor sea una lista.
    
    Parámetros:
    Valor: Valor a validar.
    
    Retorna:
    bool: True si el Valor es una lista, False en caso contrario.

    """

    return isinstance(Valor, list)

def Validar_Int_Rango(
   Valor: Union[int, str], 
   Minimo: Optional[int] = None, 
   Maximo: Optional[int] = None
) -> bool:
   
   """
   Valida que un valor entero esté dentro de un rango específico.
   
   Args:
       Valor (Union[int, str]): Valor a validar, puede ser entero o string 
           numérico.
       Minimo (Optional[int]): Valor mínimo permitido, exclusivo.
       Maximo (Optional[int]): Valor máximo permitido, exclusivo.
   
   Returns:
       bool: True si el valor está dentro del rango, False en caso contrario.

   Examples:
       >>> Validar_Int_Rango(5, 0, 10)      # True
       >>> Validar_Int_Rango("5", 0, 10)    # True
       >>> Validar_Int_Rango(0, 0, 10)      # False
       >>> Validar_Int_Rango(10, 0, 10)     # False
       >>> Validar_Int_Rango("abc")         # False

   """

   # Intentar convertir a entero si es string.
   if isinstance(Valor, str):
       try:
           Valor = int(Valor)
       except ValueError:
           return False

   # Validar que sea entero.
   if not isinstance(Valor, int):
       return False
       
   # Validar rango mínimo si está especificado.
   if Minimo is not None and Valor <= Minimo:
       return False
       
   # Validar rango máximo si está especificado.
   if Maximo is not None and Valor >= Maximo:
       return False
       
   return True

def Validar_Float_Rango(
   Valor: Union[float, int, str], 
   Minimo: Optional[float] = None, 
   Maximo: Optional[float] = None
) -> bool:

   """
   Valida que un valor flotante esté dentro de un rango específico.
   
   Args:
       Valor (Union[float, int, str]): Valor a validar, puede ser flotante, 
           entero o string numérico.
       Minimo (Optional[float]): Valor mínimo permitido, exclusivo.
       Maximo (Optional[float]): Valor máximo permitido, exclusivo.
   
   Returns:
       bool: True si el valor está dentro del rango, False en caso contrario.

   Examples:
       >>> Validar_Float_Rango(5.5, 0, 10)      # True
       >>> Validar_Float_Rango("5.5", 0, 10)    # True
       >>> Validar_Float_Rango(0.0, 0, 10)      # False
       >>> Validar_Float_Rango(10.0, 0, 10)     # False
       >>> Validar_Float_Rango("abc")           # False

   """

   # Intentar convertir a flotante si es string.
   if isinstance(Valor, str):
       try:
           Valor = float(Valor)
       except ValueError:
           return False

   # Validar que sea número.
   if not isinstance(Valor, (int, float)):
       return False
       
   # Validar rango mínimo si está especificado.
   if Minimo is not None and Valor <= Minimo:
       return False
       
   # Validar rango máximo si está especificado.
   if Maximo is not None and Valor >= Maximo:
       return False
       
   return True

def Validar_Contenido_En_Iterable(
   Elementos: Iterable[T],
   Contenedor: Iterable[T]
) -> bool:

   """
   Valida que todos los elementos del primer iterable estén contenidos 
   en el segundo.

   Args:
       Elementos (Iterable[T]): Elementos a buscar.
       Contenedor (Iterable[T]): Iterable donde buscar los elementos.

   Returns:
       bool: True si todos los elementos están contenidos,
           False en caso contrario.

   Examples:
       >>> Validar_Contenido_En_Iterable([1, 2], [1, 2, 3])     # True
       >>> Validar_Contenido_En_Iterable([1, 4], [1, 2, 3])     # False
       >>> Validar_Contenido_En_Iterable("abc", "abcdef")       # True
       >>> Validar_Contenido_En_Iterable([], [1, 2, 3])         # True
       >>> Validar_Contenido_En_Iterable([1, 1], [1, 2, 3])     # True

   """

   try:
       # Convertir el contenedor a conjunto para búsqueda más eficiente.
       Conjunto_Contenedor = set(Contenedor)
       
       # Verificar cada elemento.
       return all(Elemento in Conjunto_Contenedor for Elemento in Elementos)
       
   except TypeError:
       # Si los elementos no son hasheables, usar lista.
       return all(Elemento in Contenedor for Elemento in Elementos)

# -------------------------------------------------------------------------------- #
# Columnas de la tabla de datos.
# -------------------------------------------------------------------------------- #

def Validar_Fecha(Valor: Union[str, None]) -> bool:

   """
   Valida que una fecha esté en formato dd/mm/yyyy y sea una fecha válida.

   Args:
       Valor (Union[str, None]): Fecha a validar en formato dd/mm/yyyy.
           Puede ser None o string vacío.

   Returns:
       bool: True si la fecha es válida y tiene el formato correcto,
           False en caso contrario.

   Examples:
       >>> Validar_Fecha("31/12/2023")    # True
       >>> Validar_Fecha("31/13/2023")    # False (mes inválido)
       >>> Validar_Fecha("32/12/2023")    # False (día inválido)
       >>> Validar_Fecha("01-12-2023")    # False (formato incorrecto)
       >>> Validar_Fecha("")              # True
       >>> Validar_Fecha(None)            # True

   """

   # Permitir valores vacíos o None.
   if Valor is None or Valor == "":
       return True

   # Validar que sea string.
   if not isinstance(Valor, str):
       return False

   # Validar el formato dd/mm/yyyy.
   if not re.match(r"^\d{2}/\d{2}/\d{4}$", Valor):
       return False

   try:
       # Convertir string a fecha para validar que sea una fecha real.
       datetime.strptime(Valor, "%d/%m/%Y")
       return True
   except ValueError:
       return False

def Validar_Correo_Electronico(Valor: Union[str, None]) -> bool:

   """
   Valida que un correo electrónico tenga un formato válido.

   Args:
       Valor (Union[str, None]): Correo electrónico a validar.
           Puede ser None o string vacío.

   Returns:
       bool: True si el formato es válido, False en caso contrario.

   Examples:
       >>> Validar_Correo_Electronico("usuario@dominio.com")      # True
       >>> Validar_Correo_Electronico("usuario.nombre@dom.co.uk") # True
       >>> Validar_Correo_Electronico("usuario@dominio")          # False
       >>> Validar_Correo_Electronico("@dominio.com")             # False
       >>> Validar_Correo_Electronico("")                         # False
       >>> Validar_Correo_Electronico(None)                       # True

   """

   if Valor is None or Valor == "":
       return False

   if not isinstance(Valor, str):
       return False

   Patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
   return bool(re.match(Patron, Valor))

def Validar_Tarjeta_Credito_Debito(Valor: Union[str, int]) -> bool:

    """
    Valida que un número de tarjeta de crédito/débito esté en el formato 
    correcto.

    Args:
        Valor (Union[str, int]): Número de tarjeta a validar. Puede ser una 
            cadena de texto o un número entero.

    Returns:
        bool: True si el número de tarjeta es válido, False en caso 
            contrario.

    """

    # Si es entero, convertir a string.
    if isinstance(Valor, int):
        Valor = str(Valor)
    
    # Si no es string después de la conversión, no es válido.
    if not isinstance(Valor, str):
        return False
    
    # Eliminar espacios y guiones si existen.
    Valor_Limpio = Valor.replace(' ', '').replace('-', '')
    
    # Verificar que solo contenga dígitos.
    if not Valor_Limpio.isdigit():
        return False
    
    # Verificar longitud (la mayoría de las tarjetas tienen 16 dígitos,
    # pero algunas pueden tener entre 13 y 19).
    if not (13 <= len(Valor_Limpio) <= 19):
        return False
    
    return True

def Validar_Pasaporte(Valor: Union[str, None]) -> bool:

   """
   Valida que un número de pasaporte tenga un formato válido.

   Args:
       Valor (Union[str, None]): Número de pasaporte a validar.
           Puede ser None o string vacío.

   Returns:
       bool: True si el formato es válido, False en caso contrario.

   Examples:
       >>> Validar_Pasaporte("AAA123456")     # True
       >>> Validar_Pasaporte("AA12345678")    # True
       >>> Validar_Pasaporte("123456")        # False
       >>> Validar_Pasaporte("AA123")         # False
       >>> Validar_Pasaporte("")              # True
       >>> Validar_Pasaporte(None)            # True

   """

   if Valor is None or Valor == "":
       return False

   if not isinstance(Valor, str):
       return False

   # Formato: 2-3 letras seguidas de 6-8 números.
   Patron = r'^[A-Z]{2,3}\d{6,8}$'
   return bool(re.match(Patron, Valor))

def Validar_Domicilio(Valor: Union[str, None]) -> bool:

    """
    Valida que un domicilio tenga un formato válido.

    Args:
        Valor (Union[str, None]): Domicilio a validar.
            Puede ser None o string vacío.

    Returns:
        bool: True si el formato es válido, False en caso contrario.

    Examples:
        >>> Validar_Domicilio("Av. Rivadavia 1234")          # True
        >>> Validar_Domicilio("Calle 123 4B")                # True
        >>> Validar_Domicilio("Av. Del Libertador 1234 8°A") # True
        >>> Validar_Domicilio("A")                           # False
        >>> Validar_Domicilio("   ")                         # False
        >>> Validar_Domicilio("")                            # True
        >>> Validar_Domicilio(None)                          # True

    """

    if Valor is None or Valor == "":
        return True

    if not isinstance(Valor, str):
        return False

    # Remover espacios al inicio y final.
    Valor = Valor.strip()
    
    # Verificar longitud mínima después de remover espacios.
    if len(Valor) < 3:
        return False
    
    # Validar que no sean solo espacios o caracteres especiales.
    if not any(c.isalnum() for c in Valor):
        return False
    
    # Permitir letras, números, espacios y caracteres especiales comunes
    # en direcciones.
    Patron = r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ0-9\s\.,#°\-()]{3,100}$'
    return bool(re.match(Patron, Valor))

