from selenium import webdriver 
from selenium.webdriver.remote.webdriver import WebDriver 
from selenium.webdriver.support.ui import WebDriverWait, Select 
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys 
from selenium.webdriver.support import expected_conditions as EC 
from selenium.common.exceptions import TimeoutException 
import time
from typing import Optional
import pandas as pd

def Inicializar_Controlador_Chrome() -> webdriver.Chrome:

    """
    Inicializa una instancia del WebDriver de Chrome con opciones específicas.

    Retorna:
        Una instancia del WebDriver de Chrome.

    Ejemplo:
        >>> driver = Inicializar_Controlador_Chrome()

    """

    Opciones = webdriver.ChromeOptions()
    Opciones.add_argument('--ignore-certificate-errors')
    Opciones.add_argument('--ignore-ssl-errors')

    Driver = webdriver.Chrome(options=Opciones)
    Driver.maximize_window()
    
    return Driver

def Iniciar_Sesion_En_AFIP(Driver: webdriver.Chrome, Usuario: str, Contrasena: str) -> webdriver.Chrome:
    
    """
    Inicia sesión en la plataforma de AFIP.

    Parámetros:
        Driver: La instancia del WebDriver de Selenium.
        Usuario: El nombre de usuario de AFIP.
        Contrasena: La contraseña de AFIP.

    Retorna:
        La instancia del WebDriver después de iniciar sesión.

    Ejemplo:
        >>> Iniciar_Sesion_En_AFIP(driver, "usuario@ejemplo.com", "contrasena123")

    """

    URL_Inicio_Sesion = 'https://auth.afip.gob.ar/contribuyente_/login.xhtml'
    Driver.get(URL_Inicio_Sesion)

    WebDriverWait(Driver, 10).until(
        EC.presence_of_element_located((By.ID, 'F1:username'))
    )

    Campo_Usuario = Driver.find_element(By.ID, 'F1:username')
    Campo_Usuario.send_keys(Usuario)
    Campo_Usuario.send_keys(Keys.RETURN)

    WebDriverWait(Driver, 10).until(
        EC.presence_of_element_located((By.ID, 'F1:password'))
    )

    Campo_Contrasena = Driver.find_element(By.ID, 'F1:password')
    Campo_Contrasena.send_keys(Contrasena)
    Campo_Contrasena.send_keys(Keys.RETURN)

    return Driver

def Navegar_Seccion_Facturas(Driver: webdriver.Chrome) -> webdriver.Chrome:
   
   """
   Navega a la sección de facturas y cambia a la nueva ventana.

   Parámetros:
   Driver (webdriver.Chrome): Instancia del controlador de Chrome.

   Retorna:
   webdriver.Chrome: El mismo controlador de Chrome después de navegar.

   Procesos:
   - Espera y hace clic en el enlace de facturas
   - Cambia a la nueva ventana

   """
   
   WebDriverWait(Driver, 10).until(EC.presence_of_element_located(
       (By.CSS_SELECTOR, 'h3.roboto-font.regular.p-y-0.m-y-0.h4')))
   Enlace_Facturas = Driver.find_element(By.CSS_SELECTOR, 'h3.roboto-font.regular.p-y-0.m-y-0.h4')
   Enlace_Facturas.click()

   WebDriverWait(Driver, 10).until(EC.number_of_windows_to_be(2))
   Ventanas = Driver.window_handles
   Driver.switch_to.window(Ventanas[1])

   return Driver

def Seleccionar_Empresa(Driver: webdriver.Chrome, Empresa: str) -> webdriver.Chrome:
   
   """
   Selecciona una empresa en una interfaz web.

   Parámetros:
   Driver (webdriver.Chrome): Instancia del controlador de Chrome.
   Empresa (str): Nombre o valor de la empresa a seleccionar.

   Retorna:
   webdriver.Chrome: El mismo controlador de Chrome después de seleccionar la empresa.

   """
   
   XPath_Empresa = f"//input[@value='{Empresa}']"  
   Boton_Empresa = Driver.find_element(By.XPATH, XPath_Empresa)
   Boton_Empresa.click()

   return Driver

def Hacer_Clic_Boton_Generar_Comprobantes(Driver: webdriver.Chrome) -> webdriver.Chrome:
   
   """
   Hace clic en el botón para iniciar el proceso de generación de comprobantes.

   Parámetros:
       Driver (webdriver.Chrome): Instancia del controlador de Selenium WebDriver.

   Retorna:
       webdriver.Chrome

   Ejemplo:
       >>> Hacer_Clic_Boton_Generar_Comprobantes(Driver)

   """

   WebDriverWait(Driver, 10).until(EC.presence_of_element_located(
       (By.XPATH, "//span[@class='ui-button-text' and text()='Generar Comprobantes']")))
   Boton_Generar = Driver.find_element(By.XPATH, 
       "//span[@class='ui-button-text' and text()='Generar Comprobantes']")
   Boton_Generar.click()
   
   time.sleep(1)

   return Driver

def Configurar_Etapa_Cero(Driver: webdriver.Chrome, Punto_Venta: str, 
                          Comprobante: int) -> webdriver.Chrome:
   
   """
   Configura los ajustes de punto de venta y tipo de comprobante.

   Parámetros:
       Driver (webdriver.Chrome): Instancia del controlador de Selenium WebDriver.
       Punto_Venta (str): Identificador del punto de venta.
       Comprobante (int): Tipo de comprobante a generar.

   Retorna:
       webdriver.Chrome: El mismo controlador de Chrome después de pasar la etapa.

   Ejemplo:
       >>> Configurar_Etapa_Cero(Driver, "0001", 2)

   """

   # Seleccionar Punto de Venta. 
   WebDriverWait(Driver, 10).until(EC.presence_of_element_located((By.ID, "puntodeventa")))
   Lista_Punto_Venta = Driver.find_element(By.ID, "puntodeventa")
   Opcion_Punto_Venta = Lista_Punto_Venta.find_element(By.XPATH, 
       f"//option[contains(text(), '{Punto_Venta}')]")
   Opcion_Punto_Venta.click()

   # Seleccionar Tipo de Comprobante. 
   WebDriverWait(Driver, 10).until(EC.presence_of_element_located(
       (By.ID, "universocomprobante")))
   Lista_Comprobante = Driver.find_element(By.ID, "universocomprobante")
   time.sleep(1)
   Select(Lista_Comprobante).select_by_value(str(Comprobante))

   # Presionar Botón de Continuar.
   Boton_Continuar = Driver.find_element(By.XPATH, "//input[@value='Continuar >']")
   Boton_Continuar.click()

   return Driver

def Configurar_Etapa_Uno(Driver: webdriver.Chrome, 
                         Fecha: str, 
                         Concepto: int,
                         Moneda_Extranjera: bool = False, 
                         Tipo_Moneda_Extranjera: Optional[str] = None,
                         Tasa_Cambio: Optional[float] = None, 
                         Pago_En_Misma_Moneda: bool = False,
                         Periodo_Facturacion_Inicio: Optional[str] = None, 
                         Periodo_Facturacion_Fin: Optional[str] = None,
                         Fecha_Vencimiento_Pago: Optional[str] = None, 
                         IDs_Actividades_Asociadas: Optional[list] = None,
                         Referencias_Comerciales: Optional[list] = None) -> webdriver.Chrome:
    
    """
    Completa todos los campos posibles en la primera etapa de generación de comprobantes.

    Parámetros:
        Driver (webdriver.Chrome): Instancia del controlador de Selenium WebDriver.
        Fecha (str): Fecha del comprobante en formato "YYYY-MM-DD".
        Concepto (int): Tipo de concepto (1: Productos, 2: Servicios, 3: Productos y Servicios).
        Moneda_Extranjera (bool): Indica si se usa moneda extranjera. Por defecto es False.
        Moneda (str): Código de moneda si Moneda_Extranjera es True.
        Tasa_Cambio (float): Tasa de cambio si Moneda_Extranjera es True.
        Pago_En_Misma_Moneda (bool): Si el pago se realiza en la misma moneda extranjera.
        Periodo_Facturacion_Inicio (str): Fecha de inicio del periodo de facturación.
        Periodo_Facturacion_Fin (str): Fecha de fin del periodo de facturación.
        Fecha_Vencimiento_Pago (str): Fecha de vencimiento del pago.
        IDs_Actividades_Asociadas (list): Lista de IDs de actividades a asociar.
        Referencias_Comerciales (list): Lista de referencias comerciales a añadir.

    Retorna:
        webdriver.Chrome: El mismo controlador de Chrome después de pasar la etapa.

    Ejemplo:
        >>> Configurar_Etapa_Uno(
        ...     Driver = Driver,
        ...     Fecha = "2024-12-26",
        ...     Concepto = 2,
        ...     Moneda_Extranjera = True,
        ...     Tipo_Moneda_Extranjera = "DOL",
        ...     Tasa_Cambio = 900.50,
        ...     Pago_En_Misma_Moneda = True,
        ...     Periodo_Facturacion_Inicio = "2024-12-01",
        ...     Periodo_Facturacion_Fin = "2024-12-31",
        ...     Fecha_Vencimiento_Pago = "2025-01-15",
        ...     IDs_Actividades_Asociadas = ["477470"],
        ...     Referencias_Comerciales = ["INV-001", "PO-002"]
        ... )

    """

    # Configurar Fecha del Comprobante.
    WebDriverWait(Driver, 10).until(EC.presence_of_element_located((By.ID, "fc")))
    Campo_Fecha = Driver.find_element(By.ID, "fc")
    Campo_Fecha.clear()
    time.sleep(1)
    Campo_Fecha.send_keys(Fecha)

    # Configurar Tipo de Concepto.
    Lista_Concepto = Driver.find_element(By.ID, "idconcepto")
    time.sleep(1)
    Select(Lista_Concepto).select_by_value(str(Concepto))

    # Manejar Moneda Extranjera.
    if Moneda_Extranjera:
        Checkbox_Moneda_Extranjera = Driver.find_element(By.ID, "monedaextranjera")
        Checkbox_Moneda_Extranjera.click()
        time.sleep(1)

        if Tipo_Moneda_Extranjera:
            Select_Moneda = Driver.find_element(By.ID, "moneda")
            Select(Select_Moneda).select_by_value(Tipo_Moneda_Extranjera)
            time.sleep(1)

        if Pago_En_Misma_Moneda:
            Checkbox_Pago_En_Misma_Moneda = Driver.find_element(By.ID, "cancelacionMonedaExtranjera")
            Checkbox_Pago_En_Misma_Moneda.click()
            time.sleep(1)

        if Tasa_Cambio:
            Campo_Tasa_Cambio = Driver.find_element(By.ID, "tipocambio")
            Campo_Tasa_Cambio.clear()
            Campo_Tasa_Cambio.send_keys(str(Tasa_Cambio))
            time.sleep(1)

    # Configurar Periodo de Facturación.
    if Concepto in [2, 3]:
        if Periodo_Facturacion_Inicio:
            Campo_Fecha_Inicio = Driver.find_element(By.ID, "fsd")
            Campo_Fecha_Inicio.clear()
            Campo_Fecha_Inicio.send_keys(Periodo_Facturacion_Inicio)
            time.sleep(1)

        if Periodo_Facturacion_Fin:
            Campo_Fecha_Fin = Driver.find_element(By.ID, "fsh")
            Campo_Fecha_Fin.clear()
            Campo_Fecha_Fin.send_keys(Periodo_Facturacion_Fin)
            time.sleep(1)

        if Fecha_Vencimiento_Pago:
            Campo_Fecha_Vencimiento = Driver.find_element(By.ID, "vencimientopago")
            Campo_Fecha_Vencimiento.clear()
            Campo_Fecha_Vencimiento.send_keys(Fecha_Vencimiento_Pago)
            time.sleep(1)

    # Configurar Actividades Asociadas.
    if IDs_Actividades_Asociadas and not pd.isna(IDs_Actividades_Asociadas):

        IDs_Lista = []
        for ID in IDs_Actividades_Asociadas:
            try:
                IDs_Lista.append(int(ID))
            except ValueError:
                IDs_Lista.append(str(ID))

        for Indice, ID_Actividad in enumerate(IDs_Lista):
            if Indice > 0:
                Boton_Agregar_Actividad = Driver.find_element(By.XPATH, "//input[@value='+']")
                Boton_Agregar_Actividad.click()
                time.sleep(1)

            Select_Actividad = Driver.find_element(By.ID, "actiAsociadaId")
            Select(Select_Actividad).select_by_value(str(ID_Actividad))
            time.sleep(1)

    # Configurar Referencias Comerciales.
    if Referencias_Comerciales and not pd.isna(Referencias_Comerciales):
        for Indice, Referencia in enumerate(Referencias_Comerciales[:5]):
            if Indice > 0:
                Boton_Agregar_Referencia = Driver.find_element(By.XPATH, "//input[@value='+']")
                Boton_Agregar_Referencia.click()
                time.sleep(1)

            Campo_Referencia = Driver.find_element(By.ID, "refComEmisor")
            Campo_Referencia.clear()
            Campo_Referencia.send_keys(Referencia)
            time.sleep(1)

    # Continuar a la siguiente etapa.
    Boton_Continuar = Driver.find_element(By.XPATH, "//input[@value='Continuar >']")
    Boton_Continuar.click()

    return Driver

def Configurar_Etapa_Dos(Driver: webdriver.Chrome, 
                        Tipo_IVA: str,
                        Tipo_DNI: str, 
                        Numero_DNI: str,
                        Nombre_Empresa: str = "",
                        Direccion: str = "",
                        Correo: str = "",
                        Tipo_Pago: list = [],
                        Compradores_Multiples: bool = False,
                        Compradores_Adicionales: list = [],
                        Documentos_Asociados: list = [],
                        Datos_Adicionales: dict = {}) -> webdriver.Chrome:
    
    """
    Configura la segunda etapa del proceso de generación de comprobantes AFIP.
    
    Args:
        Driver (webdriver.Chrome): Instancia del driver de Chrome.
        Tipo_IVA (str): Condición frente al IVA.
        Tipo_DNI (str): Tipo de documento del receptor.
        Numero_DNI (str): Número de documento del receptor.
        Nombre_Empresa (str): Razón social. Por defecto "".
        Direccion (str): Domicilio comercial. Por defecto "".
        Correo (str): Email del receptor. Por defecto "".
        Tipo_Pago (list): Lista de métodos de pago. Por defecto [].
        Compradores_Multiples (bool): Habilitar múltiples compradores. Por defecto False.
        Compradores_Adicionales (list): Lista de compradores adicionales. Por defecto [].
        Documentos_Asociados (list): Lista de remitos asociados. Por defecto [].
        Datos_Adicionales (dict): Datos adicionales para regímenes especiales. Por defecto {}.
    
    Returns:
        webdriver.Chrome: Driver con la etapa configurada.
    
    Example:
        Driver = Configurar_Etapa_Dos(Driver, "1", "96", "12345678", 
                                    Nombre_Empresa = "Mi Empresa",
                                    Correo = "empresa@mail.com",
                                    Tipo_Pago = ["1"])

    """
    
    # Configurar datos principales del receptor.
    if pd.notna(Tipo_IVA):
        Lista_IVA = Driver.find_element(By.ID, "idivareceptor")
        Select(Lista_IVA).select_by_value(str(Tipo_IVA))
        time.sleep(1)
    
    if pd.notna(Tipo_DNI) and pd.notna(Numero_DNI):
        Lista_Tipo_Documento = Driver.find_element(By.ID, "idtipodocreceptor")
        Select(Lista_Tipo_Documento).select_by_value(str(Tipo_DNI))
        time.sleep(1)
        
        Campo_Documento = Driver.find_element(By.ID, "nrodocreceptor")
        Campo_Documento.send_keys(str(Numero_DNI))
        time.sleep(1)

    # Configurar datos secundarios del receptor.
    if pd.notna(Nombre_Empresa):
        Campo_Nombre = Driver.find_element(By.ID, "razonsocialreceptor")
        if not Campo_Nombre.get_attribute("readonly"):
            Campo_Nombre.clear()
            Campo_Nombre.send_keys(str(Nombre_Empresa))
            time.sleep(1)

    if pd.notna(Direccion):
        Campo_Direccion = Driver.find_element(By.ID, "domicilioreceptor")
        if not Campo_Direccion.get_attribute("readonly"):
            Campo_Direccion.clear()
            Campo_Direccion.send_keys(str(Direccion))
            time.sleep(1)
            
    if pd.notna(Correo):
        Campo_Correo = Driver.find_element(By.ID, "email")
        Campo_Correo.send_keys(str(Correo))
        time.sleep(1)
    
    # Configurar métodos de pago.
    if isinstance(Tipo_Pago, list):
        for Tipo in Tipo_Pago:
            if pd.notna(Tipo):
                try:
                    # Asegurarnos que Tipo sea string y sin corchetes.
                    Tipo_String = str(Tipo).strip("[]'")
                    Boton_Metodo = Driver.find_element(
                        By.CSS_SELECTOR, 
                        f"input[id='formadepago{Tipo_String}']"
                    )
                    Driver.execute_script("arguments[0].click();", Boton_Metodo)
                    time.sleep(1)
                except Exception as e:
                    print(f"Error al seleccionar método de pago {Tipo}: {str(e)}")
                    continue

    # Configurar compradores múltiples.
    if Compradores_Multiples and pd.notna(Compradores_Multiples):
        Select_Compradores = Driver.find_element(By.ID, "selectCompradoresMultiples")
        Select(Select_Compradores).select_by_value("S")
        time.sleep(1)
        
        if Compradores_Adicionales:
            for Comprador in Compradores_Adicionales:
                if pd.notna(Comprador):
                    # Agregar nuevo comprador.
                    Boton_Agregar = Driver.find_element(By.XPATH, "//input[@value='Agregar']")
                    Boton_Agregar.click()
                    time.sleep(1)
                    
                    # Completar datos del comprador adicional.
                    Campo_Tipo_DNI = Driver.find_element(By.ID, "idtipodoccomprador")
                    Select(Campo_Tipo_DNI).select_by_value(str(Comprador['Tipo_DNI']))
                    time.sleep(1)
                    
                    Campo_Numero_DNI = Driver.find_element(By.ID, "nrodoccomprador") 
                    Campo_Numero_DNI.send_keys(str(Comprador['Numero_DNI']))
                    time.sleep(1)
                    
                    Campo_Porcentaje = Driver.find_element(By.ID, "porcentajetitularidad")
                    Campo_Porcentaje.send_keys(str(Comprador['Porcentaje']))
                    time.sleep(1)

    # Configurar remitos asociados.
    if isinstance(Documentos_Asociados, list) and Documentos_Asociados:
        for Doc in Documentos_Asociados:
            if isinstance(Doc, dict) and all(key in Doc for key in ['Tipo', 'Punto_Venta', 'Numero']):
                try:
                    # Agregar nuevo remito.
                    Boton_Agregar = Driver.find_element(By.XPATH, "//input[@value='+']")
                    Boton_Agregar.click()
                    time.sleep(1)
                    
                    # Completar datos del remito.
                    Tipo_Remito = Driver.find_element(By.ID, "cmp_asoc_tipo")
                    Select(Tipo_Remito).select_by_value(str(Doc['Tipo']))
                    time.sleep(1)
                    
                    Campo_Punto_Venta = Driver.find_element(By.ID, "cmpAsociadoPtoVta")
                    Campo_Punto_Venta.send_keys(str(Doc['Punto_Venta']))
                    time.sleep(1)
                    
                    Campo_Numero = Driver.find_element(By.ID, "cmpAsociadoNro")
                    Campo_Numero.send_keys(str(Doc['Numero']))
                    time.sleep(1)
                except Exception as Error:
                    print(f"Error al procesar remito: {Error}")
                    continue


    # Continuar al siguiente paso.
    Boton_Continuar = Driver.find_element(By.XPATH, "//input[@value='Continuar >']")
    Boton_Continuar.click()

    return Driver

def Configurar_Etapa_Tres(Driver: webdriver.Chrome, 
                          Productos: list,
                          Otros_Impuestos: list = [],
                          Decimales_Cantidad: int = 2, 
                          Decimales_Precio: int = 2) -> webdriver.Chrome:
   
    """
    Configura los detalles y precios de productos/servicios en la tercera etapa.

    Parámetros:
        Driver (webdriver.Chrome): Instancia del controlador de Selenium WebDriver.
        Productos (list): Lista de diccionarios con detalles de productos.
        Otros_Impuestos (list, opcional): Lista de información adicional de impuestos.
        Decimales_Cantidad (int): Lugares decimales para cantidades.
        Decimales_Precio (int): Lugares decimales para precios.

    Retorna:
        webdriver.Chrome: El mismo controlador de Chrome después de pasar la etapa.

    Ejemplo:
        >>> Configurar_Etapa_Tres(
        ...     Driver = Driver,
        ...     Productos = [{
        ...         'Codigo': '0001',
        ...         'Descripcion': 'Servicio Profesional',
        ...         'Cantidad': 1,
        ...         'Unidad': '7',
        ...         'Precio_Unitario': 1000.00,
        ...         'Bonificacion_Porcentual': 10,
        ...         'Bonificacion_Monto': 100.00
        ...     }],
        ...     Otros_Impuestos = [{
        ...         'Detalle_Tributo': 'Impuesto Municipal',
        ...         'Base_Imponible_Tributo': 1000.00,
        ...         'Alicuota_Tributo': 3.5,
        ...         'Monto_Tributo': 35.00
        ...     }]
        ... )

    """

    # Configurar lugares decimales.
    Mapeo_Decimales = {2: "2", 4: "4", 6: "6"}

    # Decimales con valores por defecto.
    Decimales_Cantidad = 2 if not isinstance(Decimales_Cantidad, (int, float)) or pd.isna(Decimales_Cantidad) else Decimales_Cantidad
    Decimales_Precio = 2 if not isinstance(Decimales_Precio, (int, float)) or pd.isna(Decimales_Precio) else Decimales_Precio

    # Convertir a string para el select.
    Valor_Select_Cantidad = Mapeo_Decimales.get(Decimales_Cantidad, "2")
    Valor_Select_Precio = Mapeo_Decimales.get(Decimales_Precio, "2")

    # Esperar a que los elementos estén presentes.
    WebDriverWait(Driver, 10).until(
        EC.presence_of_element_located((By.ID, "numdecimalescantidad"))
    )

    Select_Cantidad = Driver.find_element(By.ID, "numdecimalescantidad")
    Select(Select_Cantidad).select_by_value(Valor_Select_Cantidad)
    time.sleep(1)

    WebDriverWait(Driver, 10).until(
        EC.presence_of_element_located((By.ID, "numdecimalespreciounit"))  
    )

    Select_Precio = Driver.find_element(By.ID, "numdecimalespreciounit") 
    Select(Select_Precio).select_by_value(Valor_Select_Precio)
    time.sleep(1)

    # Procesar productos.
    for Indice, Producto in enumerate(Productos, 1):
        if pd.isna(Producto['Descripcion']) or pd.isna(Producto['Precio_Unitario']):
            continue
            
        if Indice > 1:
            Boton_Agregar = Driver.find_element(
                By.XPATH, "//input[@value = 'Agregar línea descripción']")
            Boton_Agregar.click()
            time.sleep(1)
            
        # Código de producto.
        if Producto.get('Codigo') and not pd.isna(Producto['Codigo']):
            Campo_Codigo = Driver.find_element(
                By.NAME, "detalleCodigoArticulo")
            Campo_Codigo.send_keys(str(Producto['Codigo']))
            time.sleep(1)
            
        # Descripción.
        Campo_Descripcion = Driver.find_element(
            By.ID, f"detalle_descripcion{Indice}")
        Campo_Descripcion.clear()
        Campo_Descripcion.send_keys(str(Producto['Descripcion']))
        time.sleep(1)

        # Cantidad.
        Campo_Cantidad = Driver.find_element(
            By.ID, f"detalle_cantidad{Indice}")
        Campo_Cantidad.clear()
        Campo_Cantidad.send_keys(str(Producto['Cantidad']))
        time.sleep(1)

        # Unidad de medida.
        Select_Unidad = Driver.find_element(By.ID, f"detalle_medida{Indice}")
        Select(Select_Unidad).select_by_value(str(Producto['Unidad']))
        time.sleep(1)

        # Precio unitario.
        WebDriverWait(Driver, 10).until(
            EC.presence_of_element_located((By.ID, f"detalle_precio{Indice}"))
        )
        Campo_Precio_Unitario = Driver.find_element(By.ID, f"detalle_precio{Indice}")
        Campo_Precio_Unitario.clear()

        Precio_String = "{:.2f}".format(float(Producto['Precio_Unitario'])) # Formato decimal con 2 decimales.
        Campo_Precio_Unitario.send_keys(Precio_String)
        time.sleep(1)

        # Descuento porcentual.
        if Producto.get('Bonificacion_Porcentual') and not pd.isna(Producto['Bonificacion_Porcentual']):
            Campo_Descuento_Porcentual = Driver.find_element(
                By.ID, f"detalle_porcentaje{Indice}")
            Campo_Descuento_Porcentual.clear()
            Campo_Descuento_Porcentual.send_keys(str(Producto['Bonificacion_Porcentual']))
            time.sleep(1)
            
        # Descuento monto.
        if Producto.get('Bonificacion_Monto') and not pd.isna(Producto['Bonificacion_Monto']):
            Campo_Descuento_Monto = Driver.find_element(
                By.ID, f"detalle_importe_bonificacion{Indice}")
            Campo_Descuento_Monto.clear() 
            Campo_Descuento_Monto.send_keys(str(Producto['Bonificacion_Monto']))
            time.sleep(1)

    # Procesar otros impuestos.
    if Otros_Impuestos:
        for Indice, Impuesto in enumerate(Otros_Impuestos, 1):
            if pd.isna(Impuesto.get('Detalle_Tributo')) or pd.isna(Impuesto.get('Monto_Tributo')):
                continue
                
            if Indice > 1:
                Boton_Agregar_Impuesto = Driver.find_element(
                    By.XPATH, "//input[@value = 'Agregar otro Tributo']")
                Boton_Agregar_Impuesto.click()
                time.sleep(1)
                
            # Encontrar última fila de la tabla de impuestos.
            Filas_Impuestos = Driver.find_elements(
                By.XPATH, "//table[@id = 'impuestos']/tbody/tr")
            Ultima_Fila = len(Filas_Impuestos)
            
            # Configurar detalles de impuestos.
            Campo_Detalle = Driver.find_element(
                By.NAME, f"impDescripcion{Ultima_Fila}")
            Campo_Detalle.send_keys(str(Impuesto['Detalle_Tributo']))
            
            if Impuesto.get('Base_Imponible_Tributo') and not pd.isna(Impuesto['Base_Imponible_Tributo']):
                Campo_Base = Driver.find_element(
                    By.NAME, f"impBaseImponible{Ultima_Fila}")
                Campo_Base.send_keys(str(Impuesto['Base_Imponible_Tributo']))
                
            if Impuesto.get('Alicuota_Tributo') and not pd.isna(Impuesto['Alicuota_Tributo']):
                Campo_Tasa = Driver.find_element(
                    By.NAME, f"impAlicuota{Ultima_Fila}")
                Campo_Tasa.send_keys(str(Impuesto['Alicuota_Tributo']))
                
            Campo_Monto = Driver.find_element(
                By.NAME, f"impImporte{Ultima_Fila}")
            Campo_Monto.send_keys(str(Impuesto['Monto_Tributo']))
            time.sleep(1)

    # Continuar a la siguiente etapa.
    Boton_Continuar = Driver.find_element(
        By.XPATH, "//input[@value = 'Continuar >']")
    Boton_Continuar.click()

    return Driver

def Confirmar_Etapa_Cuatro(Driver: webdriver.Chrome) -> webdriver.Chrome:

    """
    Confirma la generación de comprobantes y regresa al menú principal.

    Parámetros:
        Driver (webdriver.Chrome): Instancia del controlador de Selenium WebDriver.

    Retorna:
        webdriver.Chrome: La instancia del WebDriver después de completar el proceso.

    Ejemplo:
        >>> Confirmar_Etapa_Cuatro(Driver)

    """

    # Botón Confirmar.
    WebDriverWait(Driver, 10).until(EC.presence_of_element_located(
        (By.XPATH, "//input[@value='Confirmar Datos...']")))
    Boton_Confirmar = Driver.find_element(By.XPATH, 
        "//input[@value='Confirmar Datos...']")
    time.sleep(1)
    Boton_Confirmar.click()

    # Aceptar Alerta.
    Alerta = WebDriverWait(Driver, 10).until(EC.alert_is_present())
    Alerta.accept()

    # Volver al Menú Principal.
    Boton_Menu = Driver.find_element(By.XPATH, "//input[@value='Menú Principal']")
    time.sleep(1)
    Boton_Menu.click()

    return Driver

def Generar_Comprobante(Driver: webdriver.Chrome,
                        Punto_Venta: str, 
                        Comprobante: int, 
                        Fecha: str, 
                        Concepto: int, 
                        Tipo_IVA: int, 
                        Tipo_DNI: str,
                        Numero_DNI: str, 
                        Tipo_Pago: str, 
                        Descripcion: str, 
                        Precio_Unitario: float,
                        Moneda_Extranjera: bool = False,
                        Tipo_Moneda_Extranjera: Optional[str] = None,
                        Tasa_Cambio: Optional[float] = None,
                        Pago_En_Misma_Moneda: bool = False,
                        Periodo_Facturacion_Inicio: Optional[str] = None,
                        Periodo_Facturacion_Fin: Optional[str] = None,
                        Fecha_Vencimiento_Pago: Optional[str] = None,
                        IDs_Actividades_Asociadas: Optional[list] = None,
                        Referencias_Comerciales: Optional[list] = None,
                        Compradores_Multiples: bool = False,
                        Compradores_Adicionales: Optional[list] = None,
                        Documentos_Asociados: Optional[list] = None,
                        Decimales_Cantidad: int = 2,
                        Decimales_Precio: int = 2,
                        Otros_Impuestos: Optional[list] = None) -> webdriver.Chrome:
    
    """
    Genera un comprobante utilizando el sistema en línea de AFIP.

    Parámetros:
        Todos los parámetros de las etapas anteriores de generación de comprobantes.

    Retorna:
        webdriver.Chrome: La instancia del WebDriver después de completar el proceso.

    Ejemplo:
        >>> Generar_Comprobante(Driver, "Carolina Marquez", "0001", 2, "2024-12-26", 2, 1, 
        ...                 "80", "12345678", "Contado", "Servicio", 1000.0)
        
    """

    Hacer_Clic_Boton_Generar_Comprobantes(Driver)

    Configurar_Etapa_Cero(Driver, Punto_Venta, Comprobante)

    Configurar_Etapa_Uno(Driver, Fecha, Concepto, 
                         Moneda_Extranjera = Moneda_Extranjera, 
                         Tipo_Moneda_Extranjera = Tipo_Moneda_Extranjera, 
                         Tasa_Cambio = Tasa_Cambio,
                         Pago_En_Misma_Moneda = Pago_En_Misma_Moneda,
                         Periodo_Facturacion_Inicio = Periodo_Facturacion_Inicio,
                         Periodo_Facturacion_Fin = Periodo_Facturacion_Fin,
                         Fecha_Vencimiento_Pago = Fecha_Vencimiento_Pago,
                         IDs_Actividades_Asociadas = IDs_Actividades_Asociadas,
                         Referencias_Comerciales = Referencias_Comerciales)
    
    Configurar_Etapa_Dos(Driver, str(Tipo_IVA), Tipo_DNI, Numero_DNI, 
                         Tipo_Pago = [Tipo_Pago],
                         Compradores_Multiples = Compradores_Multiples,
                         Compradores_Adicionales = Compradores_Adicionales or [],
                         Documentos_Asociados = Documentos_Asociados or [])
    
    Configurar_Etapa_Tres(Driver, 
                          Productos = [{'Descripcion': Descripcion, 'Cantidad': 1, 'Unidad': '7', 'Precio_Unitario': Precio_Unitario}],
                          Otros_Impuestos = Otros_Impuestos or [],
                          Decimales_Cantidad = Decimales_Cantidad,
                          Decimales_Precio = Decimales_Precio)
    
    return Confirmar_Etapa_Cuatro(Driver)

def Cerrar_Todas_Las_Pestanas_Chrome(Driver: WebDriver) -> None:
   
   """
   Cierra todas las pestañas de Chrome abiertas por la instancia de WebDriver.

   Parámetros:
       Driver: La instancia de Selenium WebDriver que controla el navegador.

   Retorna:
       None

   Ejemplo:
       >>> Cerrar_Todas_Las_Pestanas_Chrome(driver)

   """

   # Cerrar todas las pestañas cerrando la sesión de WebDriver.
   Driver.quit()