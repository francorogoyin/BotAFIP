from Ventanas.Base import *
from ProPago import Enlace_Suscripcion
from Ventanas.Emparejador import *

class Ventana_Configuracion(Ventana_Base):

    """
    Ventana_Configuracion implementa una interfaz completa de configuración 
    para los ajustes de BotAFIP, organizada en secciones lógicas siguiendo 
    la estructura JSON.

    Las secciones incluyen:
        - Configuración de Archivos y Rutas
        - Autenticación AFIP
        - Información de Empresa
        - Configuración de Facturas
        - Detalles de Operación
        - Métodos de Pago
        - Información de Productos

    Attributes:
        Ancho (int): El tamaño horizontal de la ventana en píxeles.
        Alto (int): El tamaño vertical de la ventana en píxeles.
        Ruta_Icono (str): Ruta completa al archivo de ícono.
        Color_Fondo (str): Código de color hexadecimal para el fondo.
        Marcos_Dinamicos (dict): Almacena marcos para contenido dinámico.

    Example:
        Configuracion = Ventana_Configuracion(
            Ancho = 800,
            Alto = 600,
            Ruta_Icono = "assets/icon.ico"
        )
        Configuracion.Iniciar()

    """

    def __init__(
        self, 
        Ancho, 
        Alto, 
        Ruta_Icono, 
        Color_Fondo = "#f5f5f7"
    ):
        # Inicializar ventana padre.
        super().__init__(
            Ancho, 
            Alto, 
            "Configuración", 
            Ruta_Icono, 
            Color_Fondo
        )

        # Cargar información de los JSONs primero.
        with open(Json_Opciones, 'r', encoding = "utf-8") as Archivo:
            self.Opciones = json.load(Archivo)

        with open(Json_Estaticos, 'r', encoding = "utf-8") as Archivo:
            self.Estadisticas = json.load(Archivo)

        with open(Json_Usuario, 'r', encoding = "utf-8") as Archivo:
            self.Datos_Usuario = json.load(Archivo)

        # Almacenar propiedades de instancia.
        self.Ancho = Ancho
        self.Alto = Alto
        self.Ruta_Icono = Ruta_Icono
        
        # Diccionario para almacenar marcos dinámicos.
        self.Marcos_Dinamicos = {}

        # Definir colores del tema.
        self.Colores_Tema = {
            "Texto": "#000000"  # Color de texto por defecto.
        }

        # Configurar estilos modernos.
        self.Configurar_Estilos()
        
        # Crear sistema de pestañas.
        self.Crear_Sistema_Pestanas()
        
        # Crear todas las secciones de configuración.
        self.Crear_Pestana_Cuenta()
        self.Crear_Pestana_Opciones()
        self.Crear_Pestana_Facturacion()
        self.Crear_Pestana_Estadisticas()
        
        # Crear botones de control.
        self.Crear_Botones_Control()
        
        # Cargar valores guardados.
        self.Cargar_Valores_Predeterminados()

    def Configurar_Estilos(self):

        """
        Configura estilos personalizados para todos los widgets usando un 
        lenguaje de diseño moderno.

        Example:
            self.Configurar_Estilos()

        """
        
        Estilo = ttk.Style()
        
        # Configurar estilo de pestaña moderna.
        Estilo.configure(
            "Moderno.TNotebook",
            background = "#f5f5f7",
            borderwidth = 0
        )
        Estilo.configure(
            "Moderno.TNotebook.Tab",
            padding = [20, 10],
            background = "#f5f5f7",
            foreground = "#1C1C1E",
            font = ("Segoe UI", 11)
        )
        Estilo.map(
            "Moderno.TNotebook.Tab",
            background = [
                ("selected", "#FFFFFF"),
                ("active", "#FFFFFF")
            ],
            foreground = [
                ("selected", "#007AFF"),
                ("active", "#007AFF")
            ]
        )
        
        # Configurar estilo de marco moderno.
        Estilo.configure(
            "Moderno.TFrame",
            background = "#FFFFFF"
        )
        
        # Configurar estilo de marco con etiqueta moderno.
        Estilo.configure(
            "Moderno.TLabelframe",
            background = "#FFFFFF",
            foreground = "#1C1C1E",
            font = ("Segoe UI", 11)
        )
        Estilo.configure(
            "Moderno.TLabelframe.Label",
            background = "#FFFFFF",
            foreground = "#1C1C1E",
            font = ("Segoe UI", 11, "bold")
        )
        
        # Configurar estilo de entrada moderno.
        Estilo.configure(
            "Moderno.TEntry",
            fieldbackground = "#FFFFFF",
            padding = 5
        )

        # Configurar estilo de entrada de solo lectura.
        Estilo.configure(
            "SoloLectura.TEntry",
            fieldbackground = "#F0F0F0",
            foreground = "#1C1C1E",
            padding = 5
        )
        
        # Configurar estilo de botón moderno.
        Estilo.configure(
            "Moderno.TButton",
            padding = [15, 8],
            background = "#007AFF",
            font = ("Segoe UI", 10)
        )

        # Configurar estilo de botón premium.
        Estilo.configure(
            "Premium.TButton",
            background = "#007AFF",
            foreground = "#FFFFFF",
            font = ("Segoe UI", 11, "bold"),
            padding = [20, 10],
            borderwidth = 0
        )
        Estilo.map(
            "Premium.TButton",
            background = [
                ("pressed", "#005DC2"),
                ("active", "#1E90FF")
            ],
            foreground = [
                ("pressed", "#FFFFFF"),
                ("active", "#FFFFFF")
            ]
        )

    def Crear_Sistema_Pestanas(self):

        """
        Crea el sistema de interfaz con pestañas para Cuenta, Opciones, 
        Facturación y Estadísticas.

        Example:
            self.Crear_Sistema_Pestanas()

        """
        
        self.Control_Pestanas = ttk.Notebook(
            self.Ventana,
            style = "Moderno.TNotebook"
        )
        
        # Crear marcos de pestañas.
        self.Marco_Cuenta = ttk.Frame(
            self.Control_Pestanas,
            style = "Moderno.TFrame",
            padding = 20
        )
        self.Marco_Opciones = ttk.Frame(
            self.Control_Pestanas,
            style = "Moderno.TFrame",
            padding = 20
        )
        self.Marco_Facturacion = ttk.Frame(
            self.Control_Pestanas,
            style = "Moderno.TFrame",
            padding = 20
        )
        self.Marco_Estadisticas = ttk.Frame(
            self.Control_Pestanas,
            style = "Moderno.TFrame",
            padding = 20
        )
        
        # Agregar pestañas al notebook.
        self.Control_Pestanas.add(
            self.Marco_Cuenta,
            text = "Cuenta"
        )
        self.Control_Pestanas.add(
            self.Marco_Opciones,
            text = "Opciones"
        )
        self.Control_Pestanas.add(
            self.Marco_Facturacion,
            text = "Facturación"
        )
        self.Control_Pestanas.add(
            self.Marco_Estadisticas,
            text = "Estadísticas"
        )
        
        # Seleccionar pestaña de Facturación por defecto.
        self.Control_Pestanas.select(2)
        
        # Empaquetar el notebook.
        self.Control_Pestanas.pack(
            expand = True,
            fill = "both",
            padx = 10,
            pady = 10
        )

        # Crear contenedores con desplazamiento para cada pestaña.
        self.Contenedor_Cuenta = self.Crear_Contenedor_Desplazable(
            self.Marco_Cuenta,
            Agregar_Desplazamiento = True
        )
        self.Contenedor_Opciones = self.Crear_Contenedor_Desplazable(
            self.Marco_Opciones,
            Agregar_Desplazamiento = True
        )
        self.Contenedor_Facturacion = self.Crear_Contenedor_Desplazable(
            self.Marco_Facturacion, 
            Agregar_Desplazamiento = True
        )
        self.Contenedor_Estadisticas = self.Crear_Contenedor_Desplazable(
            self.Marco_Estadisticas,
            Agregar_Desplazamiento = True
        )

        # Almacenar referencias a los contenedores.
        self.Contenedores_Pestanas = {
            "Cuenta": self.Contenedor_Cuenta,
            "Opciones": self.Contenedor_Opciones,
            "Facturacion": self.Contenedor_Facturacion,
            "Estadisticas": self.Contenedor_Estadisticas
        }

    def Crear_Contenedor_Desplazable(
        self, 
        Marco_Padre, 
        Agregar_Desplazamiento = False
    ):

        """
        Crea el contenedor para las opciones de configuración.

        Args:
            Marco_Padre (ttk.Frame): El marco padre que contendrá el 
            contenido.
            Agregar_Desplazamiento (bool): Si se debe agregar capacidad de 
            desplazamiento.

        Example:
            self.Crear_Contenedor_Desplazable(self.Marco_Facturacion, True)

        """

        if Agregar_Desplazamiento:
            # Crear canvas y barra de desplazamiento.
            Canvas = Tk.Canvas(
                Marco_Padre,
                background = "#FFFFFF",
                highlightthickness = 0
            )
            Barra_Desplazamiento = ttk.Scrollbar(
                Marco_Padre, 
                orient = "vertical", 
                command = Canvas.yview
            )
            Canvas.configure(yscrollcommand = Barra_Desplazamiento.set)

            # Crear marco principal.
            Marco_Desplazable = ttk.Frame(
                Canvas,
                style = "Moderno.TFrame"
            )
            
            # Configurar desplazamiento.
            Barra_Desplazamiento.pack(side = "right", fill = "y")
            Canvas.pack(side = "left", fill = "both", expand = True)
            Canvas.create_window(
                (0, 0), 
                window = Marco_Desplazable, 
                anchor = "nw",
                width = Canvas.winfo_width()
            )
            
            # Actualizar región de desplazamiento cuando cambia el tamaño.
            Marco_Desplazable.bind(
                "<Configure>", 
                lambda e: Canvas.configure(
                    scrollregion = Canvas.bbox("all")
                )
            )
            Canvas.bind(
                "<Configure>", 
                lambda e: Canvas.itemconfig(
                    Canvas.find_withtag("all")[0],
                    width = e.width
                )
            )
            
            return Marco_Desplazable
        else:
            Marco_Contenido = ttk.Frame(
                Marco_Padre,
                style = "Moderno.TFrame"
            )
            Marco_Contenido.pack(fill = "both", expand = True)
            return Marco_Contenido

    def Al_Configurar_Marco(self, Evento):

        """
        Actualiza la región de desplazamiento cuando cambia el tamaño del 
        marco.

        Example:
            self.Marco_Desplazable.bind(
                "<Configure>", 
                self.Al_Configurar_Marco
            )

        """
        
        self.Canvas.configure(scrollregion = self.Canvas.bbox("all")) # type: ignore

    def Al_Configurar_Canvas(self, Evento):

        """
        Actualiza el ancho del marco cuando cambia el tamaño del canvas.

        Example:
            self.Canvas.bind(
                "<Configure>", 
                self.Al_Configurar_Canvas
            )

        """
        
        self.Canvas.itemconfig( # type: ignore
            self.Canvas.find_withtag("all")[0], # type: ignore
            width = Evento.width
        )

    def Crear_Pestana_Cuenta(self):

        """
        Crea el contenido de la pestaña de cuenta con información de 
        usuario y licencia.

        Example:
            self.Crear_Pestana_Cuenta()

        """
        
        # Sección de Licencia (solo lectura).
        Marco_Licencia = self.Crear_Marco_Seccion(
            "Información de Licencia", 
            "Cuenta"
        )
        
        # Marco de Licencia.
        Marco_Clave = ttk.Frame(Marco_Licencia)
        Marco_Clave.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Clave, 
            text = "Clave de Licencia:"
        ).pack(side = "left", padx = 5)
        
        Entrada_Clave = ttk.Entry(
            Marco_Clave,
            style = "SoloLectura.TEntry"
        )
        Entrada_Clave.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        Entrada_Clave.insert(
            0, 
            self.Datos_Usuario.get("Licencia", {}).get("Clave_Licencia", "")
        )
        Entrada_Clave.configure(state = "readonly")

        # Fecha de Compra.
        Marco_Compra = ttk.Frame(Marco_Licencia)
        Marco_Compra.pack(fill = "x", pady = 5)

        ttk.Label(
            Marco_Compra, 
            text = "Fecha de Compra:"
        ).pack(side = "left", padx = 5)

        Entrada_Compra = ttk.Entry(
            Marco_Compra,
            style = "SoloLectura.TEntry"
        )
        Entrada_Compra.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        Entrada_Compra.insert(
            0, 
            self.Datos_Usuario.get("Licencia", {}).get("Fecha_Compra", "")
        )
        Entrada_Compra.configure(state = "readonly")

        # Fecha de Vencimiento.
        Marco_Vencimiento = ttk.Frame(Marco_Licencia)
        Marco_Vencimiento.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Vencimiento,
            text = "Fecha de Vencimiento:"
        ).pack(side = "left", padx = 5)
        
        Entrada_Vencimiento = ttk.Entry(
            Marco_Vencimiento,
            style = "SoloLectura.TEntry"
        )
        Entrada_Vencimiento.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        Entrada_Vencimiento.insert(
            0,
            self.Datos_Usuario.get("Licencia", {}).get("Fecha_Vencimiento", "")
        )
        Entrada_Vencimiento.configure(state = "readonly")

        # Versión.
        Marco_Version = ttk.Frame(Marco_Licencia)
        Marco_Version.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Version, 
            text = "Versión:"
        ).pack(side = "left", padx = 5)
        
        Entrada_Version = ttk.Entry(
            Marco_Version,
            style = "SoloLectura.TEntry"
        )
        
        Entrada_Version.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        Entrada_Version.insert(
            0, 
            self.Datos_Usuario.get("Licencia", {}).get("Version", "")
        )
        Entrada_Version.configure(state = "readonly")

        # Estado.
        Marco_Estado = ttk.Frame(Marco_Licencia)
        Marco_Estado.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Estado, 
            text = "Estado:"
        ).pack(side = "left", padx = 5)
        
        Entrada_Estado = ttk.Entry(
            Marco_Estado,
            style = "SoloLectura.TEntry"
        )

        Entrada_Estado.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        Entrada_Estado.insert(
            0, 
            self.Datos_Usuario.get("Licencia", {}).get("Estado", "")
        )
        Entrada_Estado.configure(state = "readonly")

        # Verificar si el usuario no es Premium y mostrar enlace
        Estado_Licencia = self.Datos_Usuario.get("Licencia", {}).get(
            "Condicion", 
            ""
        )
        if Estado_Licencia != "Premium":
            Marco_Enlace = ttk.Frame(Marco_Licencia)
            Marco_Enlace.pack(fill = "x", pady = 10)
            
            # Contenedor para centrar el botón
            Contenedor_Boton = ttk.Frame(Marco_Enlace)
            Contenedor_Boton.pack(anchor = "center")
            
            # Ícono de estrella
            Etiqueta_Estrella = ttk.Label(
                Contenedor_Boton,
                text = "★",  # Símbolo de estrella
                foreground = "#FFD700",  # Color dorado
                font = ("Segoe UI", 14, "bold")
            )
            Etiqueta_Estrella.pack(side = "left", padx = (0, 5))
            
            # Botón con estilo moderno
            Boton_Enlace = ttk.Button(
                Contenedor_Boton,
                text = "Comprar Licencia Premium",
                style = "Premium.TButton",
                padding = (20, 10),
                command = self.Abrir_Enlace_Actualizacion
            )
            Boton_Enlace.pack(side = "left")

        # Sección de Información de Usuario.
        Marco_Usuario = self.Crear_Marco_Seccion(
            "Información Personal", 
            "Cuenta"
        )
        
        # Campo de nombre.
        Marco_Nombre = ttk.Frame(Marco_Usuario)
        Marco_Nombre.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Nombre, 
            text = "Nombre:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Nombre = ttk.Entry(Marco_Nombre)
        self.Entrada_Nombre.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Entrada_Nombre.insert(
            0, 
            self.Datos_Usuario.get("Datos_Usuario", {}).get(
                "Informacion_Personal", {}
            ).get("Nombre", "")
        )
        
        # Campo CUIT.
        Marco_Cuit = ttk.Frame(Marco_Usuario)
        Marco_Cuit.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Cuit, 
            text = "CUIT:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Cuit = ttk.Entry(Marco_Cuit)
        self.Entrada_Cuit.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Entrada_Cuit.insert(
            0, 
            self.Datos_Usuario.get("Datos_Usuario", {}).get(
                "Informacion_Personal", {}
            ).get("Cuit", "")
        )

        # Sección de Contacto.
        Marco_Contacto = self.Crear_Marco_Seccion("Contacto", "Cuenta")
        
        # Campo de correo electrónico.
        Marco_Correo_Electronico = ttk.Frame(Marco_Contacto)
        Marco_Correo_Electronico.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Correo_Electronico, 
            text = "Correo Electrónico:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Correo_Electronico_Usuario = ttk.Entry(Marco_Correo_Electronico)
        self.Entrada_Correo_Electronico_Usuario.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Entrada_Correo_Electronico_Usuario.insert(
            0, 
            self.Datos_Usuario.get("Datos_Usuario", {}).get(
                "Informacion_Personal", {}
            ).get("Correo_Electronico", "")
        )

        # Campo de teléfono.
        Marco_Telefono = ttk.Frame(Marco_Contacto)
        Marco_Telefono.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Telefono, 
            text = "Teléfono:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Telefono = ttk.Entry(Marco_Telefono)
        self.Entrada_Telefono.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Entrada_Telefono.insert(
            0, 
            self.Datos_Usuario.get("Datos_Usuario", {}).get(
                "Informacion_Personal", {}
            ).get("Numero_Telefono", "")
        )

        # Sección de Dirección.
        Marco_Direccion = self.Crear_Marco_Seccion("Dirección", "Cuenta")
        
        # Campo de calle.
        Marco_Calle = ttk.Frame(Marco_Direccion)
        Marco_Calle.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Calle, 
            text = "Calle:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Calle = ttk.Entry(Marco_Calle)
        self.Entrada_Calle.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Entrada_Calle.insert(
            0, 
            self.Datos_Usuario.get("Datos_Usuario", {}).get(
                "Informacion_Personal", {}
            ).get("Direccion", {}).get("Calle", "")
        )

        # Campo de número.
        Marco_Numero = ttk.Frame(Marco_Direccion)
        Marco_Numero.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Numero, 
            text = "Número:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Numero = ttk.Entry(Marco_Numero)
        self.Entrada_Numero.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Entrada_Numero.insert(
            0, 
            self.Datos_Usuario.get("Datos_Usuario", {}).get(
                "Informacion_Personal", {}
            ).get("Direccion", {}).get("Numero", "")
        )

        # Campo de piso (opcional).
        Marco_Piso = ttk.Frame(Marco_Direccion)
        Marco_Piso.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Piso, 
            text = "Piso:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Piso = ttk.Entry(Marco_Piso)
        self.Entrada_Piso.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        Valor_Piso = self.Datos_Usuario.get("Datos_Usuario", {}).get(
            "Informacion_Personal", {}
        ).get("Direccion", {}).get("Piso")
        self.Entrada_Piso.insert(0, Valor_Piso if Valor_Piso else "")

        # Campo de departamento (opcional).
        Marco_Departamento = ttk.Frame(Marco_Direccion)
        Marco_Departamento.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Departamento, 
            text = "Departamento:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Departamento = ttk.Entry(Marco_Departamento)
        self.Entrada_Departamento.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        Valor_Departamento = self.Datos_Usuario.get("Datos_Usuario", {}).get(
            "Informacion_Personal", {}
        ).get("Direccion", {}).get("Departamento")

        self.Entrada_Departamento.insert(
            0, 
            Valor_Departamento if Valor_Departamento else ""
        )

        # Campo de código postal.
        Marco_Codigo_Postal = ttk.Frame(Marco_Direccion)
        Marco_Codigo_Postal.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Codigo_Postal, 
            text = "Código Postal:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Codigo_Postal = ttk.Entry(Marco_Codigo_Postal)
        self.Entrada_Codigo_Postal.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Entrada_Codigo_Postal.insert(
            0, 
            self.Datos_Usuario.get("Datos_Usuario", {}).get(
                "Informacion_Personal", {}
            ).get("Direccion", {}).get("Codigo_Postal", "")
        )

        # Campo de ciudad.
        Marco_Ciudad = ttk.Frame(Marco_Direccion)
        Marco_Ciudad.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Ciudad, 
            text = "Ciudad:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Ciudad = ttk.Entry(Marco_Ciudad)
        self.Entrada_Ciudad.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Entrada_Ciudad.insert(
            0, 
            self.Datos_Usuario.get("Datos_Usuario", {}).get(
                "Informacion_Personal", {}
            ).get("Direccion", {}).get("Ciudad", "")
        )

        # Campo de provincia.
        Marco_Provincia = ttk.Frame(Marco_Direccion)
        Marco_Provincia.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Provincia, 
            text = "Provincia:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Provincia = ttk.Entry(Marco_Provincia)
        self.Entrada_Provincia.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Entrada_Provincia.insert(
            0, 
            self.Datos_Usuario.get("Datos_Usuario", {}).get(
                "Informacion_Personal", {}
            ).get("Direccion", {}).get("Provincia", "")
        )

    def Crear_Pestana_Opciones(self):

        """
        Crea el contenido de la pestaña de opciones con configuraciones de 
        la aplicación.

        Example:
            self.Crear_Pestana_Opciones()

        """
        
        # Sección de Tema.
        Marco_Tema = self.Crear_Marco_Seccion("Apariencia", "Opciones")
        
        ttk.Label(
            Marco_Tema, 
            text = "Tema:"
        ).pack(side = "left", padx = 5)
        
        self.Combo_Tema = ttk.Combobox(
            Marco_Tema,
            values = ["Claro", "Oscuro"]
        )
        self.Combo_Tema.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Combo_Tema.set(
            "Claro" if self.Opciones.get(
                "Configuracion_Aplicacion", {}
            ).get("Tema", "") == "Light" else "Oscuro"
        )

        # Sección de Idioma.
        Marco_Idioma = self.Crear_Marco_Seccion("Idioma", "Opciones")
        
        ttk.Label(
            Marco_Idioma, 
            text = "Idioma:"
        ).pack(side = "left", padx = 5)
        
        self.Combo_Idioma = ttk.Combobox(
            Marco_Idioma,
            values = ["Español", "English"]
        )
        self.Combo_Idioma.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        self.Combo_Idioma.set(
            "Español" if self.Opciones.get(
                "Configuracion_Aplicacion", {}
            ).get("Idioma", "") == "Spanish" else "English"
        )

        # Sección de Actualizaciones.
        Marco_Actualizacion = self.Crear_Marco_Seccion(
            "Actualizaciones", 
            "Opciones"
        )
        
        self.Variable_Auto_Actualizacion = Tk.BooleanVar(self.Ventana)
        self.Casilla_Auto_Actualizacion = ttk.Checkbutton(
            Marco_Actualizacion,
            text = "Actualizaciones automáticas",
            variable = self.Variable_Auto_Actualizacion
        )
        self.Casilla_Auto_Actualizacion.pack(anchor = "w", pady = 5)
        self.Variable_Auto_Actualizacion.set(
            self.Opciones.get("Configuracion_Aplicacion", {}).get(
                "Actualizaciones_Automaticas", 
                False
            )
        )

        # Sección de Programación.
        Marco_Programacion = self.Crear_Marco_Seccion(
            "Programación", 
            "Opciones"
        )
                
        # Contenedor para entradas de programación.
        self.Marco_Dinamico_Programacion = ttk.Frame(Marco_Programacion)
        self.Marco_Dinamico_Programacion.pack(fill = "x")
                
        # Almacenar entradas de programación para gestión.
        self.Entradas_Programacion = []
                
        # Agregar primera entrada si hay programaciones guardadas.
        Programacion_Guardada = self.Opciones.get(
            "Configuracion_Aplicacion", {}
        ).get("Programacion_Inicio", {}).get("Programacion", [])
                
        if Programacion_Guardada:
            for Programacion in Programacion_Guardada[:7]:
                self.Agregar_Entrada_Programacion(
                    Dia = Programacion.get("Dia"),
                    Hora = Programacion.get("Hora")
                )
        else:
            self.Agregar_Entrada_Programacion()
                
        # Botón de agregar programación.
        Boton_Agregar = ttk.Button(
            Marco_Programacion,
            text = "Agregar Horario",
            command = self.Agregar_Entrada_Programacion
        )
        Boton_Agregar.pack(anchor = "e", pady = 5, padx = 5)

    def Agregar_Entrada_Programacion(self, Dia = None, Hora = None):

        """
        Crea y agrega una nueva entrada de programación con día y hora.

        Args:
            Dia (str, opcional): Día por defecto a establecer.
            Hora (str, opcional): Hora por defecto a establecer.

        Example:
            self.Agregar_Entrada_Programacion(
                Dia = "Lunes", 
                Hora = "09:00"
            )

        """

        if len(self.Entradas_Programacion) >= 7:
            messagebox.showwarning(
                "Límite alcanzado",
                "Máximo 7 horarios permitidos."
            )
            return

        Marco_Entrada = ttk.Frame(self.Marco_Dinamico_Programacion)
        Marco_Entrada.pack(fill = "x", pady = 5)

        # Selección de día.
        Marco_Dia = ttk.Frame(Marco_Entrada)
        Marco_Dia.pack(fill = "x", pady = 2)
        
        ttk.Label(
            Marco_Dia, 
            text = "Día:"
        ).pack(side = "left", padx = 5)
        
        Combo_Dia = ttk.Combobox(
            Marco_Dia,
            values = [
                "Lunes", "Martes", "Miércoles", 
                "Jueves", "Viernes", "Sábado", "Domingo"
            ]
        )
        Combo_Dia.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        if Dia:
            Combo_Dia.set(Dia)

        # Entrada de hora con validación.
        Marco_Hora = ttk.Frame(Marco_Entrada)
        Marco_Hora.pack(fill = "x", pady = 2)
        
        ttk.Label(
            Marco_Hora, 
            text = "Hora:"
        ).pack(side = "left", padx = 5)
        
        Validar = self.Ventana.register(self.Validar_Hora)
        Entrada_Hora = ttk.Entry(
            Marco_Hora,
            validate = "key",
            validatecommand = (Validar, "%P")
        )
        Entrada_Hora.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        if Hora:
            Entrada_Hora.insert(0, Hora)

        # Botón de eliminar.
        Boton_Eliminar = ttk.Button(
            Marco_Entrada,
            text = "Eliminar",
            command = lambda: self.Eliminar_Entrada_Programacion(Marco_Entrada)
        )
        Boton_Eliminar.pack(anchor = "e", pady = 2, padx = 5)

        # Almacenar widgets de entrada.
        self.Entradas_Programacion.append({
            "Marco": Marco_Entrada,
            "Dia": Combo_Dia,
            "Hora": Entrada_Hora
        })

    def Eliminar_Entrada_Programacion(self, Marco):

        """
        Elimina una entrada de programación de la interfaz.

        Args:
            Marco (ttk.Frame): El marco a eliminar.

        Example:
            self.Eliminar_Entrada_Programacion(Marco)

        """

        # Encontrar y eliminar entrada de la lista.
        self.Entradas_Programacion[:] = [
            Entrada for Entrada in self.Entradas_Programacion 
            if Entrada["Marco"] != Marco
        ]
        
        # Destruir marco.
        Marco.destroy()

    def Validar_Hora(self, Nuevo_Valor):

        """
        Valida que el valor de hora esté en formato HH:MM y dentro del
        rango válido.

        Args:
            Nuevo_Valor (str): El valor a validar.

        Returns:
            bool: True si es válido, False en caso contrario.

        Example:
            Resultado = self.Validar_Hora("14:30")  # Retorna True

        """

        if not Nuevo_Valor:
            return True
            
        if len(Nuevo_Valor) > 5:
            return False
            
        if len(Nuevo_Valor) == 2 and Nuevo_Valor.isdigit():
            Horas = int(Nuevo_Valor)
            return 0 <= Horas <= 23
            
        if len(Nuevo_Valor) == 5 and Nuevo_Valor[2] == ":":
            try:
                Horas = int(Nuevo_Valor[:2])
                Minutos = int(Nuevo_Valor[3:])
                return (0 <= Horas <= 23) and (0 <= Minutos <= 59)
            except ValueError:
                return False
                
        return all(c in "0123456789:" for c in Nuevo_Valor)
    
    def Crear_Pestana_Estadisticas(self):

        """
        Crea el contenido de la pestaña de estadísticas con datos de uso.

        Example:
            self.Crear_Pestana_Estadisticas()

        """
        
        # Sección de Facturación.
        Marco_Facturas = self.Crear_Marco_Seccion(
            "Facturación", 
            "Estadisticas"
        )
        
        # Crear contenedor para estadísticas.
        Contenedor_Estadisticas = ttk.Frame(Marco_Facturas)
        Contenedor_Estadisticas.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Contenedor_Estadisticas, 
            text = "Total de Facturas Generadas:"
        ).pack(side = "left", padx = 5)
        
        ttk.Label(
            Contenedor_Estadisticas, 
            text = str(self.Estadisticas.get(
                "Estadisticas_Uso", {}
            ).get("Total_Facturas_Generadas", 0))
        ).pack(side = "right", padx = 5)

        # Contador de errores.
        Contenedor_Errores = ttk.Frame(Marco_Facturas)
        Contenedor_Errores.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Contenedor_Errores, 
            text = "Errores:"
        ).pack(side = "left", padx = 5)
        
        ttk.Label(
            Contenedor_Errores, 
            text = str(self.Estadisticas.get(
                "Estadisticas_Uso", {}
            ).get("Cantidad_Errores", 0))
        ).pack(side = "right", padx = 5)

        # Sección de Tiempo de Uso.
        Marco_Tiempo_Uso = self.Crear_Marco_Seccion(
            "Tiempo de Uso", 
            "Estadisticas"
        )
        
        # Contenedor de horas totales.
        Contenedor_Horas = ttk.Frame(Marco_Tiempo_Uso)
        Contenedor_Horas.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Contenedor_Horas, 
            text = "Horas Totales de Uso:"
        ).pack(side = "left", padx = 5)
        
        # Obtiene las horas totales de uso.
        Horas_Totales = self.Estadisticas.get(
            'Estadisticas_Uso', 
            {}
        ).get('Total_Horas_Ejecucion', 0)
        
        ttk.Label(
            Contenedor_Horas, 
            text = f"{Horas_Totales} hrs"
        ).pack(side = "right", padx = 5)

        # Sección de Fechas de Uso.
        Marco_Fechas = self.Crear_Marco_Seccion(
            "Fechas de Uso", 
            "Estadisticas"
        )
        
        # Contenedor de primer uso.
        Contenedor_Primer_Uso = ttk.Frame(Marco_Fechas)
        Contenedor_Primer_Uso.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Contenedor_Primer_Uso, 
            text = "Primera Fecha de Uso:"
        ).pack(side = "left", padx = 5)
        
        ttk.Label(
            Contenedor_Primer_Uso, 
            text = self.Estadisticas.get(
                "Estadisticas_Uso", {}
            ).get("Fecha_Primer_Uso", "N/A")
        ).pack(side = "right", padx = 5)

        # Contenedor de último uso.
        Contenedor_Ultimo_Uso = ttk.Frame(Marco_Fechas)
        Contenedor_Ultimo_Uso.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Contenedor_Ultimo_Uso, 
            text = "Última Fecha de Uso:"
        ).pack(side = "left", padx = 5)
        
        ttk.Label(
            Contenedor_Ultimo_Uso, 
            text = self.Estadisticas.get(
                "Estadisticas_Uso", {}
            ).get("Fecha_Ultimo_Uso", "N/A")
        ).pack(side = "right", padx = 5)

        # Contenedor de última actualización.
        Contenedor_Ultima_Actualizacion = ttk.Frame(Marco_Fechas)
        Contenedor_Ultima_Actualizacion.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Contenedor_Ultima_Actualizacion, 
            text = "Última Actualización:"
        ).pack(side = "left", padx = 5)
        
        ttk.Label(
            Contenedor_Ultima_Actualizacion, 
            text = self.Estadisticas.get("Ultima_Actualizacion", "N/A")
        ).pack(side = "right", padx = 5)

    def Crear_Pestana_Facturacion(self):

        """
        Crea la pestaña de facturación con todas las secciones de 
        configuración de facturas.

        Example:
            self.Crear_Pestana_Facturacion()

        """
        
        # Crear todas las secciones en la pestaña de facturación.
        self.Crear_Seccion_Archivo()
        self.Crear_Seccion_Autenticacion()
        self.Crear_Seccion_Empresa()
        self.Crear_Seccion_Factura()
        self.Crear_Seccion_Operacion()
        self.Crear_Seccion_Pago()
        self.Crear_Seccion_Producto()

    def Crear_Marco_Seccion(self, Titulo, Pestana = "Facturacion"):

        """
        Crea un marco moderno con etiqueta para una sección de 
        configuración.

        Args:
            Titulo (str): El título de la sección.
            Pestana (str): La pestaña donde pertenece esta sección.

        Returns:
            ttk.LabelFrame: El marco creado.

        Example:
            Marco = self.Crear_Marco_Seccion(
                "Autenticación", 
                "Facturacion"
            )
        """
        
        # Determinar qué contenedor usar.
        Mapa_Contenedores = {
            "Cuenta": self.Contenedor_Cuenta,
            "Opciones": self.Contenedor_Opciones,
            "Facturacion": self.Contenedor_Facturacion,
            "Estadisticas": self.Contenedor_Estadisticas
        }
        
        Padre = Mapa_Contenedores.get(Pestana)
        if Padre is None:
            raise ValueError(f"Nombre de pestaña inválido: {Pestana}")

        Marco = ttk.LabelFrame(
            Padre,
            text = Titulo,
            style = "Moderno.TLabelframe",
            padding = 15
        )
        Marco.pack(fill = "x", pady = 10, padx = 5)
        return Marco

    def Crear_Seccion_Archivo(self):

        """
        Crea la sección de selección de archivo con entrada para ruta y 
        botón de explorar.

        Example:
            self.Crear_Seccion_Archivo()

        """

        Marco = self.Crear_Marco_Seccion("Selección de Archivo")

        Marco_Archivo = ttk.Frame(Marco)
        Marco_Archivo.pack(fill = "x", pady = 5, padx = 5)

        # Entrada de ruta de archivo con marcador.
        self.Entrada_Archivo = ttk.Entry(Marco_Archivo)
        self.Entrada_Archivo.pack(
            side = "left", 
            fill = "x", 
            expand = True, 
            padx = (0, 5)
        )
        
        # Agregar marcador inicial o cargar ruta guardada.
        self.Agregar_Marcador_De_Posicion(
            self.Entrada_Archivo,
            "Cargar archivo con los datos a ingresar en AFIP",
            Color = "gray"
        )

        # Botón de explorar.
        self.Boton_Explorar = ttk.Button(
            Marco_Archivo,
            text = "...",
            width = 3,
            command = self.Seleccionar_Archivo
        )
        self.Boton_Explorar.pack(side = "right")

    def Seleccionar_Archivo(self):

        """
        Abre un diálogo de selección de archivos para que el usuario 
        seleccione un archivo de entrada. Soporta formatos Excel y CSV.

        Example:
            self.Seleccionar_Archivo()  # Abre diálogo de selección

        """

        Tipos_Archivo = (
            ('Excel', '*.xlsx;*.xls'),
            ('CSV', '*.csv'),
            ('Todos los archivos', '*.*')
        )
        
        Nombre_Archivo = filedialog.askopenfilename(
            title = 'Seleccionar archivo',
            filetypes = Tipos_Archivo,
            initialdir = '/'
        )
        
        if Nombre_Archivo:
            self.Entrada_Archivo.delete(0, Tk.END)
            self.Entrada_Archivo.insert(0, Nombre_Archivo)
            self.Entrada_Archivo.config(
                foreground = self.Colores_Tema["Texto"]
            )

    def Crear_Seccion_Autenticacion(self):

        """
        Crea la sección de autenticación AFIP con campos de usuario y 
        contraseña enmascarada.

        Example:
            self.Crear_Seccion_Autenticacion()

        """

        Marco = self.Crear_Marco_Seccion("Autenticación AFIP")

        # Campo de usuario.
        Marco_Usuario = ttk.Frame(Marco)
        Marco_Usuario.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Usuario, 
            text = "Usuario AFIP:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Usuario = ttk.Entry(Marco_Usuario)
        self.Entrada_Usuario.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Campo de contraseña con enmascaramiento.
        Marco_Contrasena = ttk.Frame(Marco)
        Marco_Contrasena.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Contrasena, 
            text = "Contraseña AFIP:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Contrasena = ttk.Entry(
            Marco_Contrasena, 
            show = "*"
        )
        self.Entrada_Contrasena.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

    def Crear_Seccion_Empresa(self):

        """
        Crea la sección de información de empresa incluyendo nombre y 
        detalles impositivos.

        Example:
            self.Crear_Seccion_Empresa()

        """

        Marco = self.Crear_Marco_Seccion("Información de Empresa")

        # Campo de nombre de empresa.
        Marco_Empresa = ttk.Frame(Marco)
        Marco_Empresa.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Empresa, 
            text = "Empresa:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Empresa = ttk.Entry(Marco_Empresa)
        self.Entrada_Empresa.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

    def Crear_Seccion_Factura(self):

        """
        Crea la sección de configuración de factura incluyendo punto de 
        venta, tipo, y configuración de fechas.

        Example:
            self.Crear_Seccion_Factura()

        """

        Marco = self.Crear_Marco_Seccion("Configuración de Facturación")

        # Entrada de punto de venta.
        Marco_Punto_Venta = ttk.Frame(Marco)
        Marco_Punto_Venta.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Punto_Venta, 
            text = "Punto de Venta:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Punto_Venta = ttk.Entry(Marco_Punto_Venta)
        self.Entrada_Punto_Venta.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Selección de tipo de factura.
        Marco_Factura = ttk.Frame(Marco)
        Marco_Factura.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Factura, 
            text = "Tipo de Comprobante:"
        ).pack(side = "left", padx = 5)
        
        self.Combo_Tipo_Comprobante = ttk.Combobox(
            Marco_Factura,
            values = Comprobantes
        )
        self.Combo_Tipo_Comprobante.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Entrada de días previos con validación.
        Marco_Dias = ttk.Frame(Marco)
        Marco_Dias.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Dias, 
            text = "Días Previos (0-4):"
        ).pack(side = "left", padx = 5)
        
        Validar = self.Ventana.register(self.Validar_Dias_Previos)
        self.Entrada_Dias_Previos = ttk.Entry(
            Marco_Dias,
            validate = "key",
            validatecommand = (Validar, "%P")
        )
        self.Entrada_Dias_Previos.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Casilla para ignorar día actual.
        self.Variable_Ignorar_Hoy = Tk.BooleanVar(self.Ventana)
        self.Casilla_Ignorar_Hoy = ttk.Checkbutton(
            Marco,
            text = "Ignorar día actual",
            variable = self.Variable_Ignorar_Hoy
        )
        self.Casilla_Ignorar_Hoy.pack(anchor = "w", pady = 5)

        # Selección de concepto.
        Marco_Concepto = ttk.Frame(Marco)
        Marco_Concepto.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Concepto, 
            text = "Concepto:"
        ).pack(side = "left", padx = 5)
        
        self.Combo_Concepto = ttk.Combobox(
            Marco_Concepto,
            values = Conceptos
        )
        self.Combo_Concepto.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Selección de moneda.
        Marco_Tipo_Moneda = ttk.Frame(Marco)
        Marco_Tipo_Moneda.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Tipo_Moneda, 
            text = "Tipo de Moneda Extranjera:"
        ).pack(side = "left", padx = 5)
        
        self.Combo_Tipo_Moneda_Extranjera = ttk.Combobox(
            Marco_Tipo_Moneda,
            values = Monedas
        )
        self.Combo_Tipo_Moneda_Extranjera.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        self.Combo_Tipo_Moneda_Extranjera.bind('<<ComboboxSelected>>', self.Al_Seleccionar_Moneda)

        # Casilla para pago en misma moneda.
        self.Variable_Misma_Moneda = Tk.BooleanVar(self.Ventana)
        self.Casilla_Misma_Moneda = ttk.Checkbutton(
            Marco,
            text = "Pago en misma moneda",
            variable = self.Variable_Misma_Moneda,
            command = self.Al_Cambiar_Moneda
        )
        self.Casilla_Misma_Moneda.pack(anchor = "w", pady = 5)

        # Entrada de tipo de cambio con validación.
        self.Marco_Tipo_Cambio = ttk.Frame(Marco)
        
        ttk.Label(
            self.Marco_Tipo_Cambio, 
            text = "Tipo de Cambio:"
        ).pack(side = "left", padx = 5)
        
        Validar = self.Ventana.register(Validar_Tipo_Cambio)
        self.Entrada_Tipo_Cambio = ttk.Entry(
            self.Marco_Tipo_Cambio,
            validate = "key",
            validatecommand = (Validar, "%P")
        )
        self.Entrada_Tipo_Cambio.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

    def Crear_Seccion_Operacion(self):

        """
        Crea la sección de operación de recibos incluyendo múltiples 
        entradas de recibo con funcionalidad de agregar/eliminar.

        Example:
            self.Crear_Seccion_Operacion()

        """

        Marco = self.Crear_Marco_Seccion("Datos de Operación")

        # Selección de tipo de DNI.
        Marco_DNI = ttk.Frame(Marco)
        Marco_DNI.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_DNI, 
            text = "Tipo de DNI:"
        ).pack(side = "left", padx = 5)
        
        self.Combo_Tipo_DNI = ttk.Combobox(
            Marco_DNI,
            values = Tipos_DNI
        )
        self.Combo_Tipo_DNI.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Número de DNI con validación.
        Marco_Numero = ttk.Frame(Marco)
        Marco_Numero.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Numero, 
            text = "Número de DNI:"
        ).pack(side = "left", padx = 5)

        Validar = self.Ventana.register(Validar_Numero_DNI)
        self.Entrada_Numero_DNI = ttk.Entry(
            Marco_Numero,
            validate = "key",
            validatecommand = (Validar, "%P")
        )
        self.Entrada_Numero_DNI.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Campo de nombre/razón social.
        Marco_Nombre = ttk.Frame(Marco)
        Marco_Nombre.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Nombre, 
            text = "Nombre/Razón Social:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Nombre_Negocio = ttk.Entry(Marco_Nombre)
        self.Entrada_Nombre_Negocio.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Campo de correo electrónico con validación.
        Marco_Correo_Electronico = ttk.Frame(Marco)
        Marco_Correo_Electronico.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Correo_Electronico, 
            text = "Correo Electrónico:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Correo_Electronico = ttk.Entry(Marco_Correo_Electronico)
        self.Entrada_Correo_Electronico.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Campo de IVA.
        Marco_IVA = ttk.Frame(Marco)
        Marco_IVA.pack(fill = "x", pady = 5)

        ttk.Label(
            Marco_IVA, 
            text = "Condición frente a IVA:"
        ).pack(side = "left", padx = 5)

        self.Combo_IVA = ttk.Combobox(
            Marco_IVA,
            values = IVAS
        )
        self.Combo_IVA.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Campo de actividad asociada.
        Marco_Actividad = ttk.Frame(Marco)
        Marco_Actividad.pack(fill = "x", pady = 5)

        ttk.Label(Marco_Actividad, text = "Actividad Asociada:").pack(side = "left", padx = 5)

        self.Entrada_Actividad_Asociada = ttk.Entry(Marco_Actividad)
        self.Entrada_Actividad_Asociada.pack(side = "right", fill = "x", expand = True, padx = 5)

        # Campo de referencia.
        Marco_Referencia = ttk.Frame(Marco)
        Marco_Referencia.pack(fill = "x", pady = 5)

        ttk.Label(Marco_Referencia, text = "Referencia:").pack(side = "left", padx = 5)

        self.Entrada_Referencia = ttk.Entry(Marco_Referencia)
        self.Entrada_Referencia.pack(side = "right", fill = "x", expand = True, padx = 5)

        # Campo de domicilio comercial.
        Marco_Domicilio = ttk.Frame(Marco)
        Marco_Domicilio.pack(fill = "x", pady = 5)

        ttk.Label(Marco_Domicilio, text = "Domicilio Comercial:").pack(side = "left", padx = 5)

        self.Entrada_Domicilio_Comercial = ttk.Entry(Marco_Domicilio)
        self.Entrada_Domicilio_Comercial.pack(side = "right", fill = "x", expand = True, padx = 5)

        # Casilla para múltiples compradores.
        self.Mas_Un_Comprador = Tk.BooleanVar(self.Ventana)
        self.Entrada_Mas_Un_Comprador = ttk.Checkbutton(
            Marco,
            text = "Más de un comprador",
            variable = self.Mas_Un_Comprador
        )
        self.Entrada_Mas_Un_Comprador.pack(anchor = "w", pady = 5)

        # Título de remitos.
        ttk.Label(
            Marco,
            text = "Remitos",
            font = ("Segoe UI", 10)
        ).pack(anchor = "w", padx = 5, pady = (10, 5))

        # Sección de remitos.
        Marco_Remito = ttk.Frame(Marco)
        Marco_Remito.pack(fill = "x", pady = 5)
        
        # Contenedor para entradas dinámicas de remitos.
        self.Marco_Dinamico_Remitos = ttk.Frame(Marco_Remito)
        self.Marco_Dinamico_Remitos.pack(fill = "x")
        
        # Almacenar entradas de remitos para gestión.
        self.Entradas_Remitos = []
        
        # Agregar primera entrada de remito.
        self.Agregar_Entrada_Remito()

        # Botón de agregar remito.
        Boton_Agregar = ttk.Button(
            Marco_Remito,
            text = "Agregar Remito",
            command = self.Agregar_Entrada_Remito
        )
        Boton_Agregar.pack(anchor = "e", pady = 5, padx = 5)

    def Agregar_Entrada_Remito(self):

        """
        Crea y agrega una nueva entrada de remito con tipo, punto de venta, 
        número y fecha.

        Example:
            self.Agregar_Entrada_Remito()

        """

        if len(self.Entradas_Remitos) >= 5:
            messagebox.showwarning(
                "Límite alcanzado",
                "Máximo 5 remitos permitidos."
            )
            return

        Marco_Entrada = ttk.Frame(self.Marco_Dinamico_Remitos)
        Marco_Entrada.pack(fill = "x", pady = 5)

        # Selección de tipo de remito.
        Marco_Tipo = ttk.Frame(Marco_Entrada)
        Marco_Tipo.pack(fill = "x", pady = 2)
        
        ttk.Label(
            Marco_Tipo, 
            text = "Tipo:"
        ).pack(side = "left", padx = 5)
        
        Combo_Tipo = ttk.Combobox(
            Marco_Tipo,
            values = Tipos_Remito
        )
        Combo_Tipo.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Entrada de punto de venta.
        Marco_Punto = ttk.Frame(Marco_Entrada)
        Marco_Punto.pack(fill = "x", pady = 2)
        
        ttk.Label(
            Marco_Punto, 
            text = "Punto de Venta:"
        ).pack(side = "left", padx = 5)
        
        Entrada_Punto = ttk.Entry(Marco_Punto)
        Entrada_Punto.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Entrada de número de remito.
        Marco_Numero = ttk.Frame(Marco_Entrada)
        Marco_Numero.pack(fill = "x", pady = 2)
        
        ttk.Label(
            Marco_Numero, 
            text = "Comprobante:"
        ).pack(side = "left", padx = 5)
        
        Entrada_Numero = ttk.Entry(Marco_Numero)
        Entrada_Numero.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Entrada de fecha de remito.
        Marco_Fecha = ttk.Frame(Marco_Entrada)
        Marco_Fecha.pack(fill = "x", pady = 2)
        
        ttk.Label(
            Marco_Fecha, 
            text = "Fecha:"
        ).pack(side = "left", padx = 5)
        
        Entrada_Fecha = ttk.Entry(Marco_Fecha)
        Entrada_Fecha.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Botón de eliminar.
        Boton_Eliminar = ttk.Button(
            Marco_Entrada,
            text = "Eliminar",
            command = lambda: self.Eliminar_Entrada_Remito(Marco_Entrada)
        )
        Boton_Eliminar.pack(anchor = "e", pady = 2, padx = 5)

        # Almacenar widgets de entrada.
        self.Entradas_Remitos.append({
            "Marco": Marco_Entrada,
            "Tipo": Combo_Tipo,
            "Punto": Entrada_Punto,
            "Numero": Entrada_Numero,
            "Fecha": Entrada_Fecha
        })

    def Crear_Seccion_Pago(self):

        """
        Crea la sección de métodos de pago incluyendo casillas de 
        verificación para tipos de pago y campos dinámicos para tarjetas.

        Example:
            self.Crear_Seccion_Pago()

        """

        Marco = self.Crear_Marco_Seccion("Métodos de Pago")

        # Marco contenedor para todos los métodos de pago.
        Marco_Contenedor = ttk.Frame(Marco)
        Marco_Contenedor.pack(fill = "x", pady = 5)

        self.Variables_Metodo_Pago = {}

        # Crear casillas para cada método de pago.
        for Metodo in Tipos_Pago:
            Variable = Tk.BooleanVar(self.Ventana)
            self.Variables_Metodo_Pago[Metodo] = Variable

            Marco_Metodo = ttk.Frame(Marco_Contenedor)
            Marco_Metodo.pack(fill = "x", pady = 2)

            # Crear una función específica para este checkbox.
            def Crear_Comando(Metodo_Actual=Metodo):
                return lambda: self.Al_Cambiar_Metodo_Pago(Metodo_Actual)

            Casilla = ttk.Checkbutton(
                Marco_Metodo,
                text = Metodo,
                variable = Variable,
                command = Crear_Comando()
            )
            Casilla.pack(side = "left", padx = 5)

        # Crear marcos dinámicos para tarjetas.
        self.Marco_Dinamico_Debito = ttk.LabelFrame(
            Marco,
            text = "Tarjetas de Débito",
            padding = 5
        )
        
        self.Marco_Dinamico_Credito = ttk.LabelFrame(
            Marco,
            text = "Tarjetas de Crédito",
            padding = 5
        )

        # Almacenar entradas de tarjetas.
        self.Entradas_Debito = []
        self.Entradas_Credito = []

    def Crear_Entrada_Tarjeta(
    self, 
    Marco_Padre, 
    Tipo_Tarjeta,
    Lista_Entradas,
    Lista_Tipos
    ):

        """
        Crea una nueva entrada de tarjeta con selección de tipo y número.

        Args:
            Marco_Padre (ttk.Frame): Marco para agregar la entrada.
            Tipo_Tarjeta (str): "Débito" o "Crédito".
            Lista_Entradas (list): Lista para almacenar las entradas.
            Lista_Tipos (list): Lista de tipos de tarjeta.

        Returns:
            tuple: Marco y widgets creados.

        Example:
            Marco, Widgets = self.Crear_Entrada_Tarjeta(
                Marco,
                "Débito",
                self.Entradas_Debito,
                Tipos_Debito
            )

        """

        if len(Lista_Entradas) >= 5:
            messagebox.showwarning(
                "Límite alcanzado",
                f"Máximo 5 tarjetas de {Tipo_Tarjeta} permitidas."
            )
            return None

        Marco_Entrada = ttk.Frame(Marco_Padre)
        Marco_Entrada.pack(fill = "x", pady = 5)

        # Lista desplegable de tipo de tarjeta.
        Marco_Tipo = ttk.Frame(Marco_Entrada)
        Marco_Tipo.pack(fill = "x", pady = 2)
        
        ttk.Label(
            Marco_Tipo, 
            text = "Tipo:"
        ).pack(side = "left", padx = 5)
        
        Combo_Tipo = ttk.Combobox(
            Marco_Tipo, 
            values = Lista_Tipos
        )
        Combo_Tipo.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Entrada de número de tarjeta.
        Marco_Numero = ttk.Frame(Marco_Entrada)
        Marco_Numero.pack(fill = "x", pady = 2)
        
        ttk.Label(
            Marco_Numero, 
            text = "Número:"
        ).pack(side = "left", padx = 5)
        
        Entrada_Numero = ttk.Entry(Marco_Numero)
        Entrada_Numero.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Botón de eliminar.
        Boton_Eliminar = ttk.Button(
            Marco_Entrada,
            text = "Eliminar",
            command = lambda: self.Eliminar_Entrada_Tarjeta(
                Marco_Entrada,
                Lista_Entradas
            )
        )
        Boton_Eliminar.pack(anchor = "e", pady = 2, padx = 5)

        # Almacenar widgets.
        Lista_Entradas.append({
            "Marco": Marco_Entrada,
            "Tipo": Combo_Tipo,
            "Numero": Entrada_Numero
        })

        return Marco_Entrada

    def Eliminar_Entrada_Tarjeta(self, Marco, Lista_Entradas):

        """
        Elimina una entrada de tarjeta de la interfaz.

        Args:
            Marco (ttk.Frame): Marco a eliminar.
            Lista_Entradas (list): Lista a actualizar.

        Example:
            self.Eliminar_Entrada_Tarjeta(Marco, self.Entradas_Debito)

        """

        # Encontrar y eliminar entrada de la lista.
        Lista_Entradas[:] = [
            Entrada for Entrada in Lista_Entradas 
            if Entrada["Marco"] != Marco
        ]
        
        # Destruir marco.
        Marco.destroy()

    def Al_Cambiar_Metodo_Pago(self, Metodo: str) -> None:

        """
        Maneja cambios en la selección de método de pago, mostrando/
        ocultando campos de tarjetas.

        Args:
            Metodo (str): El método de pago que cambió.

        Example:
            self.Al_Cambiar_Metodo_Pago("Tarjeta de Débito")

        """
        
        print(f"Método llamado con: {Metodo}")  # Debug.
        Valor = self.Variables_Metodo_Pago[Metodo].get()
        print(f"Valor del checkbox: {Valor}")  # Debug.

        if Metodo == "Tarjeta de Débito":
            print("Entrando en tarjeta de débito")  # Debug.
            if Valor:
                print("Checkbox de débito activado")  # Debug.
                # Primero agregar el marco si está vacío
                if not self.Entradas_Debito:
                    # Si el marco de crédito está visible, colocar después de él
                    if self.Marco_Dinamico_Credito.winfo_ismapped():
                        self.Marco_Dinamico_Debito.pack(
                            fill = "x", 
                            pady = 5, 
                            padx = 5, 
                            after = self.Marco_Dinamico_Credito
                        )
                    else:
                        self.Marco_Dinamico_Debito.pack(
                            fill = "x", 
                            pady = 5, 
                            padx = 5
                        )
                    
                    Boton_Agregar = ttk.Button(
                        self.Marco_Dinamico_Debito,
                        text = "Agregar Tarjeta",
                        command = lambda: self.Crear_Entrada_Tarjeta(
                            self.Marco_Dinamico_Debito,
                            "Débito",
                            self.Entradas_Debito,
                            Tipos_Debito
                        )
                    )
                    Boton_Agregar.pack(anchor = "e", pady = 5)
                    # Crear la primera entrada
                    self.Crear_Entrada_Tarjeta(
                        self.Marco_Dinamico_Debito,
                        "Débito",
                        self.Entradas_Debito,
                        Tipos_Debito
                    )
            else:
                self.Marco_Dinamico_Debito.pack_forget()
                for Entrada in self.Entradas_Debito:
                    Entrada["Marco"].destroy()
                self.Entradas_Debito.clear()
    
    def Eliminar_Entrada_Remito(self, Marco):

        """
        Elimina una entrada de remito de la interfaz.

        Args:
            Marco (ttk.Frame): El marco a eliminar.

        Example:
            self.Eliminar_Entrada_Remito(Marco)

        """

        # Encontrar y eliminar entrada de la lista.
        self.Entradas_Remitos[:] = [
            Entrada for Entrada in self.Entradas_Remitos 
            if Entrada["Marco"] != Marco
        ]
        
        # Destruir marco.
        Marco.destroy()

    def Crear_Botones_Control(self):

        """
        Crea los botones de control en la parte inferior de la ventana.

        Example:
            self.Crear_Botones_Control()

        """

        Marco_Botones = ttk.Frame(self.Ventana)
        Marco_Botones.pack(side = "bottom", padx = 10, pady = 10)

        Boton_Guardar = ttk.Button(
            Marco_Botones,
            text = "Guardar",
            command = self.Guardar_Opciones
        )
        Boton_Guardar.pack(side = "right", padx = 5)

        Boton_Cancelar = ttk.Button(
            Marco_Botones,
            text = "Cancelar",
            command = self.Ventana.destroy
        )
        Boton_Cancelar.pack(side = "right", padx = 5)

        Boton_Emparejar = ttk.Button(
            Marco_Botones,
            text = "Emparejar Columnas",
            command = self.Abrir_Ventana_Emparejamiento
        )
        Boton_Emparejar.pack(side = "right", padx = 5)
    
    def Abrir_Ventana_Emparejamiento(self):

        """
        Abre la ventana de emparejamiento de columnas.

        Ejemplo:
            self.Abrir_Ventana_Emparejamiento()

        """
        
        # Destruye la ventana actual.
        self.Ventana.destroy()

        try:
            Emparejador = Ventana_Emparejador(
                Ancho = self.Ancho,
                Alto = self.Alto,
                Ruta_Icono = self.Ruta_Icono,
                Ruta_Archivo = self.Entrada_Archivo.get()
            )
            Emparejador.Iniciar()
            
        except Exception as Error:
            messagebox.showerror(
                "Error",
                f"Error al abrir el emparejador: {str(Error)}"
            )

    def Establecer_Valor_Combobox(self, Combobox, Valor):

        """
        Establece un valor en un Combobox de manera segura.

        Argumentos:
            Combobox (ttk.Combobox): El Combobox a modificar.
            Valor (str): El valor a establecer.

        Ejemplo:
            self.Establecer_Valor_Combobox(self.Combo_Tema, "Claro")

        """
        
        if Valor and Valor in Combobox['values']:
            try:
                Combobox.set(Valor)
            except Exception as Error:
                print(f"Error al establecer valor en Combobox: {Error}")
    
    def Cargar_Valores_Predeterminados(self):

        """
        Carga los valores predeterminados guardados en los archivos JSON.

        Ejemplo:
            self.Cargar_Valores_Predeterminados()

        """
        
        try:
            with open(Json_Valores_Predeterminados, 'r', encoding = 'utf-8') as Archivo:
                Valores = json.load(Archivo)


            # Archivo.
            Ruta_Archivo = Valores.get("Ruta_Archivo", "")
            if Ruta_Archivo:
                self.Entrada_Archivo.delete(0, Tk.END)
                self.Entrada_Archivo.insert(0, Ruta_Archivo)
                self.Entrada_Archivo.config(foreground = self.Colores_Tema["Texto"])


            # Usuario y contraseña de AFIP.
            self.Entrada_Usuario.delete(0, Tk.END)
            self.Entrada_Usuario.insert(0, Valores.get("Usuario_AFIP") or "")
            
            self.Entrada_Contrasena.delete(0, Tk.END)
            self.Entrada_Contrasena.insert(0, Valores.get("Contrasena_AFIP") or "")
            

            # Sección empresa.
            self.Entrada_Empresa.delete(0, Tk.END)
            self.Entrada_Empresa.insert(0, Valores.get("Empresa") or "")
            

            # Sección cero.
            # Punto de venta.
            self.Entrada_Punto_Venta.delete(0, Tk.END)
            if Valores.get("Punto_Venta"):
                Punto_Venta = Valores["Punto_Venta"].split("-")[0].strip()
                self.Entrada_Punto_Venta.insert(0, Punto_Venta)

            # Comprobante.
            Comprobante = Valores["Comprobante"] if Valores["Comprobante"] is not None else "Factura C"
            if Comprobante in self.Combo_Tipo_Comprobante['values']:
                try:
                    self.Combo_Tipo_Comprobante.configure(state = 'normal')
                    self.Combo_Tipo_Comprobante.delete(0, Tk.END)
                    self.Combo_Tipo_Comprobante.insert(0, Comprobante)
                except Exception as E:
                    print(f"Error al establecer Comprobante: {E}")

            # Sección uno.
            # Fecha.
            self.Entrada_Dias_Previos.delete(0, Tk.END)
            self.Entrada_Dias_Previos.insert(0, str(Valores.get("Dias_Previos", "")))
            
            self.Variable_Ignorar_Hoy.set(Valores.get("Ignorar_Dia_Actual", False))

            # Concepto.
            Concepto = Valores.get("Concepto", "Productos")
            if Concepto and Concepto in self.Combo_Concepto['values']:
                try:
                    self.Combo_Concepto.configure(state='normal')
                    self.Combo_Concepto.delete(0, Tk.END)
                    self.Combo_Concepto.insert(0, Concepto)
                except Exception as E:
                    print(f"Error al establecer Concepto: {E}")

            try:
                # Moneda extranjera.
                if Valores.get("Moneda_Extranjera"):
                    self.Variable_Misma_Moneda.set(not Valores["Moneda_Extranjera"])
                    if Valores.get("Tipo_Moneda_Extranjera"):
                        self.Combo_Tipo_Moneda_Extranjera.configure(state='normal')
                        self.Combo_Tipo_Moneda_Extranjera.delete(0, Tk.END)
                        self.Combo_Tipo_Moneda_Extranjera.insert(0, Valores["Tipo_Moneda_Extranjera"])

                self.Variable_Misma_Moneda.set(Valores.get("Pago_En_Misma_Moneda", False))
                
                self.Entrada_Tipo_Cambio.delete(0, Tk.END)
                if Valores.get("Tipo_Cambio"):
                    self.Entrada_Tipo_Cambio.insert(0, str(Valores["Tipo_Cambio"]))

                # Actividad y referencia.
                self.Entrada_Actividad_Asociada.delete(0, Tk.END)
                self.Entrada_Actividad_Asociada.insert(
                    0, 
                    Valores.get("Actividad_Asociada", "") or ""
                )

                self.Entrada_Referencia.delete(0, Tk.END)
                self.Entrada_Referencia.insert(
                    0, 
                    Valores.get("Referencia", "") or ""
                )


                # Sección dos.
                # IVA: Incluye valor por defecto.
                self.Combo_IVA.delete(0, Tk.END)
                self.Combo_IVA.insert(0, str(Valores.get("IVA", "Consumidor Final")))

                # Datos de operación.
                if Valores.get("Tipo_DNI"):
                    self.Combo_Tipo_DNI.configure(state='normal')
                    self.Combo_Tipo_DNI.delete(0, Tk.END)
                    self.Combo_Tipo_DNI.insert(0, Valores["Tipo_DNI"])

                self.Entrada_Numero_DNI.delete(0, Tk.END)
                self.Entrada_Numero_DNI.insert(0, str(Valores.get("Numero_DNI", "")))
                
                self.Entrada_Nombre_Negocio.delete(0, Tk.END)
                self.Entrada_Nombre_Negocio.insert(
                    0, 
                    str(Valores.get("Apellido_Nombre_Razon_Social")) 
                    if Valores.get("Apellido_Nombre_Razon_Social") else ""
                )
                
                self.Entrada_Domicilio_Comercial.delete(0, Tk.END)
                self.Entrada_Domicilio_Comercial.insert(
                    0, 
                    Valores.get("Domicilio_Comercial", "") or ""
                )

                self.Entrada_Correo_Electronico.delete(0, Tk.END)
                self.Entrada_Correo_Electronico.insert(
                    0, 
                    str(Valores.get("Correo_Electronico")) 
                    if Valores.get("Correo_Electronico") else ""
                )

                # Métodos de pago: Incluye valor por defecto.
                for Variable in self.Variables_Metodo_Pago.values():
                    Variable.set(False)
                for Metodo in Valores.get("Tipo_Pago", ["Contado"]):
                    if Metodo in self.Variables_Metodo_Pago:
                        self.Variables_Metodo_Pago[Metodo].set(True)
                        # Activar los marcos correspondientes.
                        self.Al_Cambiar_Metodo_Pago(Metodo)
                
                # Tarjetas.
                if Valores.get("Tipo_Debito"):
                    if not self.Entradas_Debito:
                        self.Crear_Entrada_Tarjeta(
                            self.Marco_Dinamico_Debito, 
                            "Débito", 
                            self.Entradas_Debito, 
                            Tipos_Debito
                        )
                    self.Entradas_Debito[0]["Tipo"].set(Valores["Tipo_Debito"])
                    if Valores.get("Numero_Debito"):
                        self.Entradas_Debito[0]["Numero"].insert(0, str(Valores["Numero_Debito"]))

                if Valores.get("Tipo_Credito"):
                    if not self.Entradas_Credito:
                        self.Crear_Entrada_Tarjeta(
                            self.Marco_Dinamico_Credito, 
                            "Crédito", 
                            self.Entradas_Credito, 
                            Tipos_Credito
                        )
                    self.Entradas_Credito[0]["Tipo"].set(Valores["Tipo_Credito"])
                    if Valores.get("Numero_Credito"):
                        self.Entradas_Credito[0]["Numero"].insert(0, str(Valores["Numero_Credito"]))

                # Más de un comprador.
                self.Mas_Un_Comprador.set(Valores.get("Mas_Un_Comprador", False))

                # Remitos.
                if Valores.get("Tipo_Remito"):
                    if not self.Entradas_Remitos:
                        self.Agregar_Entrada_Remito()
                    self.Entradas_Remitos[0]["Tipo"].set(Valores["Tipo_Remito"])
                    self.Entradas_Remitos[0]["Punto"].insert(0, str(Valores.get("Punto_Venta_Remito", "")))
                    self.Entradas_Remitos[0]["Numero"].insert(0, str(Valores.get("Comprobante_Remito", "")))
                    if "Fecha" in self.Entradas_Remitos[0]:
                        self.Entradas_Remitos[0]["Fecha"].insert(0, str(Valores.get("Fecha_Remito", "")))


                # Sección tres.
                # Producto.
                self.Entrada_Codigo.delete(0, Tk.END)
                self.Entrada_Codigo.insert(0, Valores.get("Codigo") or "")
                
                self.Entrada_Descripcion.delete(0, Tk.END)
                self.Entrada_Descripcion.insert(0, Valores.get("Producto") or "")
                
                # Cantidad: Incluye valor por defecto.
                self.Entrada_Cantidad.delete(0, Tk.END)
                Cantidad = Valores.get("Cantidad")
                self.Entrada_Cantidad.insert(0, str(Cantidad) if Cantidad is not None else str(1))

                if Valores.get("Unidad_Medida"):
                    self.Combo_Unidad.configure(state = 'normal')
                    self.Combo_Unidad.delete(0, Tk.END)
                    self.Combo_Unidad.insert(0, Valores["Unidad_Medida"])

                self.Entrada_Precio.delete(0, Tk.END)
                Precio = Valores.get("Precio_Unitario")
                self.Entrada_Precio.insert(0, str(Precio) if Precio is not None else "")

                # Bonificación.
                self.Entrada_Descuento.delete(0, Tk.END)
                if Valores.get("Bonificacion_Porcentual"):
                    self.Entrada_Descuento.insert(
                        0, 
                        str(Valores["Bonificacion_Porcentual"])
                    )
                elif Valores.get("Bonificacion_Monto"):
                    self.Entrada_Descuento.insert(
                        0, 
                        str(Valores["Bonificacion_Monto"])
                    )

                # Tributos.
                self.Entrada_Tipo_Tributo.delete(0, Tk.END)
                self.Entrada_Tipo_Tributo.insert(0, Valores.get("Tipo_Tributo") or "")

                self.Entrada_Detalle_Tributo.delete(0, Tk.END)
                self.Entrada_Detalle_Tributo.insert(0, Valores.get("Detalle_Tributo") or "")

                self.Entrada_Base_Imponible.delete(0, Tk.END)
                Base_Imponible = Valores.get("Base_Imponible_Tributo")
                self.Entrada_Base_Imponible.insert(0, str(Base_Imponible) if Base_Imponible is not None else "")

                self.Entrada_Alicuota_Tributo.delete(0, Tk.END)
                Alicuota = Valores.get("Alicuota_Tributo")
                self.Entrada_Alicuota_Tributo.insert(0, str(Alicuota) if Alicuota is not None else "")

                # Decimales: Incluye valores por defecto.
                if Valores.get("Decimales_Precio"):
                    self.Combo_Decimales_Precio.configure(state = 'normal')
                    self.Combo_Decimales_Precio.delete(0, Tk.END)
                    self.Combo_Decimales_Precio.insert(0, Valores["Decimales_Precio"])
                else:
                    self.Combo_Decimales_Precio.insert(0, "2 decimales")

                if Valores.get("Decimales_Cantidad"):
                    self.Combo_Decimales_Cantidad.configure(state = 'normal')
                    self.Combo_Decimales_Cantidad.delete(0, Tk.END)
                    self.Combo_Decimales_Cantidad.insert(0, Valores["Decimales_Cantidad"])
                else:
                    self.Combo_Decimales_Cantidad.insert(0, "2 decimales")

            except Exception as Error:
                print(f"Error en sección específica: {Error}")

        except Exception as Error:
            print(f"Error general al cargar valores predeterminados: {Error}")

    def Crear_Seccion_Producto(self):

        """
        Crea la sección de información del producto incluyendo código,
        descripción, cantidad, precio unitario y descuento.

        Example:
            self.Crear_Seccion_Producto()

        """

        Marco = self.Crear_Marco_Seccion("Información del Producto")

        # Entrada de código de producto.
        Marco_Codigo = ttk.Frame(Marco)
        Marco_Codigo.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Codigo, 
            text = "Código:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Codigo = ttk.Entry(Marco_Codigo)
        self.Entrada_Codigo.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Entrada de descripción del producto.
        Marco_Descripcion = ttk.Frame(Marco)
        Marco_Descripcion.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Descripcion, 
            text = "Producto:"
        ).pack(side = "left", padx = 5)
        
        self.Entrada_Descripcion = ttk.Entry(Marco_Descripcion)
        self.Entrada_Descripcion.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Entrada de cantidad con validación.
        Marco_Cantidad = ttk.Frame(Marco)
        Marco_Cantidad.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Cantidad, 
            text = "Cantidad:"
        ).pack(side = "left", padx = 5)
        
        Validar = self.Ventana.register(Validar_Cantidad)
        self.Entrada_Cantidad = ttk.Entry(
            Marco_Cantidad,
            validate = "key",
            validatecommand = (Validar, "%P")
        )
        self.Entrada_Cantidad.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Selección de unidad de medida.
        Marco_Unidad = ttk.Frame(Marco)
        Marco_Unidad.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Unidad, 
            text = "Unidad de Medida:"
        ).pack(side = "left", padx = 5)
        
        self.Combo_Unidad = ttk.Combobox(
            Marco_Unidad,
            values = Unidades_Medida
        )
        self.Combo_Unidad.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Entrada de precio unitario con validación.
        Marco_Precio = ttk.Frame(Marco)
        Marco_Precio.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Precio, 
            text = "Precio unitario:"
        ).pack(side = "left", padx = 5)
        
        Validar = self.Ventana.register(Validar_Precio_Unitario)
        self.Entrada_Precio = ttk.Entry(
            Marco_Precio,
            validate = "key",
            validatecommand = (Validar, "%P")
        )
        self.Entrada_Precio.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Entrada de descuento con validación.
        Marco_Descuento = ttk.Frame(Marco)
        Marco_Descuento.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Descuento, 
            text = "Bonificación (%):"
        ).pack(side = "left", padx = 5)
        
        Validar = self.Ventana.register(Validar_Descuento)
        self.Entrada_Descuento = ttk.Entry(
            Marco_Descuento,
            validate = "key",
            validatecommand = (Validar, "%P")
        )
        self.Entrada_Descuento.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Selección de lugares decimales.
        Marco_Decimales_Cantidad = ttk.Frame(Marco)
        Marco_Decimales_Cantidad.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Decimales_Cantidad, 
            text = "Decimales en Cantidad:"
        ).pack(side = "left", padx = 5)
        
        self.Combo_Decimales_Cantidad = ttk.Combobox(
            Marco_Decimales_Cantidad,
            values = Decimales_Cantidad
        )
        self.Combo_Decimales_Cantidad.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Selección de tipo de precio unitario.
        Marco_Decimales_Precio = ttk.Frame(Marco)
        Marco_Decimales_Precio.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Decimales_Precio, 
            text = "Decimales en Precio:"
        ).pack(side = "left", padx = 5)
        
        self.Combo_Decimales_Precio = ttk.Combobox(
            Marco_Decimales_Precio,
            values = Decimales_Precio
        )
        self.Combo_Decimales_Precio.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )

        # Sección de tributos.
        Marco_Tributos = ttk.Frame(Marco)
        Marco_Tributos.pack(fill = "x", pady = 5)

        # Campo de tipo de tributo.
        Marco_Tipo_Tributo = ttk.Frame(Marco_Tributos)
        Marco_Tipo_Tributo.pack(fill = "x", pady = 5)

        ttk.Label(Marco_Tipo_Tributo, text = "Tipo de Tributo:").pack(side = "left", padx = 5)

        self.Entrada_Tipo_Tributo = ttk.Entry(Marco_Tipo_Tributo)
        self.Entrada_Tipo_Tributo.pack(side = "right", fill = "x", expand = True, padx = 5)

        # Campo de detalle de tributo.
        Marco_Detalle_Tributo = ttk.Frame(Marco_Tributos)
        Marco_Detalle_Tributo.pack(fill = "x", pady = 5)

        ttk.Label(Marco_Detalle_Tributo, text = "Detalle de Tributo:").pack(side = "left", padx = 5)

        self.Entrada_Detalle_Tributo = ttk.Entry(Marco_Detalle_Tributo)
        self.Entrada_Detalle_Tributo.pack(side = "right", fill = "x", expand = True, padx = 5)

        # Campo de base imponible.
        Marco_Base_Imponible = ttk.Frame(Marco_Tributos)
        Marco_Base_Imponible.pack(fill = "x", pady = 5)

        ttk.Label(Marco_Base_Imponible, text = "Base Imponible:").pack(side = "left", padx = 5)

        self.Entrada_Base_Imponible = ttk.Entry(Marco_Base_Imponible)
        self.Entrada_Base_Imponible.pack(side = "right", fill = "x", expand = True, padx = 5)

        # Campo de alícuota.
        Marco_Alicuota = ttk.Frame(Marco_Tributos)
        Marco_Alicuota.pack(fill = "x", pady = 5)

        ttk.Label(Marco_Alicuota, text = "Alícuota:").pack(side = "left", padx = 5)

        self.Entrada_Alicuota_Tributo = ttk.Entry(Marco_Alicuota)
        self.Entrada_Alicuota_Tributo.pack(side = "right", fill = "x", expand = True, padx = 5)

    def Guardar_Opciones(self):

        """
        Valida todas las entradas y coordina el guardado en cada archivo 
        JSON. Muestra mensajes de error para campos inválidos.

        Example:
            self.Guardar_Opciones()

        """

        # Validar Correo_Electronico antes de guardar.
        Correo_Electronico = self.Entrada_Correo_Electronico.get()
        if Correo_Electronico and not Validar_Correo_Electronico(Correo_Electronico):
            messagebox.showerror(
                "Error",
                "El formato del correo electrónico no es válido."
            )
            return
            
        try:
            # Guardar datos de cada pestaña en su JSON correspondiente.
            self.Guardar_Datos_Usuario()
            self.Guardar_Datos_Opciones()
            self.Guardar_Datos_Facturacion()
            self.Guardar_Valores_Predeterminados()
            
            messagebox.showinfo(
                "Éxito",
                "La configuración se guardó correctamente."
            )
            self.Ventana.destroy()
            
        except Exception as Error:
            messagebox.showerror(
                "Error",
                f"Error al guardar la configuración: {str(Error)}"
            )

    def Guardar_Valores_Predeterminados(self):

        """
        Guarda la ruta del archivo en Valores_Predeterminados.json.

        Example:
            self.Guardar_Valores_Predeterminados()

        """
        
        try:
            # Cargar configuración actual.
            try:
                with open(
                    Json_Valores_Predeterminados, 
                    "r", 
                    encoding = "utf-8"
                ) as Archivo:
                    Configuracion = json.load(Archivo)
            except (FileNotFoundError, json.JSONDecodeError):
                Configuracion = {}

            # Actualizar ruta de archivo.
            Ruta_Archivo = self.Entrada_Archivo.get()
            if (Ruta_Archivo and 
                Ruta_Archivo != "Cargar archivo con los datos a ingresar en AFIP"):
                Configuracion["Ruta_Archivo"] = Ruta_Archivo
            else:
                Configuracion["Ruta_Archivo"] = None

            # Guardar configuración.
            with open(
                Json_Valores_Predeterminados, 
                "w", 
                encoding = "utf-8"
            ) as Archivo:
                json.dump(
                    Configuracion, 
                    Archivo, 
                    indent = 4, 
                    ensure_ascii = False
                )

        except Exception as Error:
            messagebox.showerror(
                "Error",
                f"Error al guardar la ruta del archivo: {str(Error)}"
            )

    def Guardar_Datos_Usuario(self):

        """
        Guarda los datos de la pestaña de cuenta en Usuario.json.

        Example:
            self.Guardar_Datos_Usuario()

        """

        try:
            with open(Json_Usuario, "r", encoding = "utf-8") as Archivo:
                Configuracion_Usuario = json.load(Archivo)
        except (FileNotFoundError, json.JSONDecodeError):
            Configuracion_Usuario = {
                "Licencia": {},
                "Datos_Usuario": {"Informacion_Personal": {"Direccion": {}}}
            }

        # Actualizar datos de usuario.
        Configuracion_Usuario["Datos_Usuario"]["Informacion_Personal"].update({
            "Nombre": self.Entrada_Nombre.get() or None,
            "Cuit": self.Entrada_Cuit.get() or None,
            "Correo_Electronico": self.Entrada_Correo_Electronico_Usuario.get() or None,
            "Numero_Telefono": self.Entrada_Telefono.get() or None,
            "Direccion": {
                "Calle": self.Entrada_Calle.get() or None,
                "Numero": self.Entrada_Numero.get() or None,
                "Piso": self.Entrada_Piso.get() or None,
                "Departamento": self.Entrada_Departamento.get() or None,
                "Codigo_Postal": self.Entrada_Codigo_Postal.get() or None,
                "Ciudad": self.Entrada_Ciudad.get() or None,
                "Provincia": self.Entrada_Provincia.get() or None
            }
        })

        # Guardar Usuario.json.
        with open(Json_Usuario, "w", encoding = "utf-8") as Archivo:
            json.dump(
                Configuracion_Usuario, 
                Archivo, 
                indent = 4, 
                ensure_ascii = False
            )

    def Guardar_Datos_Opciones(self):

        """
        Guarda los datos de la pestaña de opciones en Opciones.json.

        Example:
            self.Guardar_Datos_Opciones()

        """

        try:
            with open(Json_Opciones, "r", encoding = "utf-8") as Archivo:
                Configuracion_Opciones = json.load(Archivo)
        except (FileNotFoundError, json.JSONDecodeError):
            Configuracion_Opciones = {"Configuracion_Aplicacion": {}}

        # Actualizar datos de opciones.
        Configuracion_Opciones["Configuracion_Aplicacion"].update({
            "Tema": (
                "Light" if self.Combo_Tema.get() == "Claro" else "Dark"
            ),
            "Idioma": (
                "Spanish" if self.Combo_Idioma.get() == "Español" 
                else "English"
            ),
            "Actualizaciones_Automaticas": (
                self.Variable_Auto_Actualizacion.get()
            ),
            "Programacion_Inicio": {
                "Habilitado": len(self.Entradas_Programacion) > 0,
                "Programacion": [
                    {
                        "Dia": Entrada["Dia"].get(),
                        "Hora": Entrada["Hora"].get()
                    }
                    for Entrada in self.Entradas_Programacion
                    if Entrada["Dia"].get() and Entrada["Hora"].get()
                ]
            }
        })

        # Guardar Opciones.json.
        with open(Json_Opciones, "w", encoding = "utf-8") as Archivo:
            json.dump(
                Configuracion_Opciones, 
                Archivo, 
                indent = 4, 
                ensure_ascii = False
            )

    def Guardar_Datos_Facturacion(self):

        """
        Guarda los datos de la pestaña de facturación en 
        Valores_Predeterminados.json.

        Example:
            self.Guardar_Datos_Facturacion()

        """

        try:
            with open(
                Json_Valores_Predeterminados, 
                "r", 
                encoding = "utf-8"
            ) as Archivo:
                Configuracion = json.load(Archivo)
        except (FileNotFoundError, json.JSONDecodeError):
            Configuracion = {}

        # Validar campos específicos de facturación.
        if not self.Variable_Misma_Moneda.get():
            Tipo_Cambio = self.Entrada_Tipo_Cambio.get()
            if Tipo_Cambio and not Validar_Tipo_Cambio(Tipo_Cambio):
                raise ValueError(
                    "El tipo de cambio debe ser un número positivo."
                )

        Precio = self.Entrada_Precio.get()
        if Precio and not Validar_Precio_Unitario(Precio):
            raise ValueError(
                "El precio debe ser positivo y menor a 100,000 con"
                + " máximo 6 decimales."
            )

        Cantidad = self.Entrada_Cantidad.get()
        if Cantidad and not Validar_Cantidad(Cantidad):
            raise ValueError("La cantidad debe ser mayor o igual a 1.")

        Descuento = self.Entrada_Descuento.get()
        if Descuento and not Validar_Descuento(Descuento):
            raise ValueError("La bonificación debe estar entre 0 y 100.")

        # Actualizar datos de facturación.
        Configuracion.update({
            "Ruta_Archivo": (
                None
                if not self.Entrada_Archivo.get() or 
                self.Entrada_Archivo.get() == "Cargar archivo con los datos a ingresar en AFIP"
                else self.Entrada_Archivo.get()
            ),
            
            "Usuario_AFIP": self.Entrada_Usuario.get().strip() or None,
            "Contrasena_AFIP": self.Entrada_Contrasena.get().strip() or None,

            "Empresa": self.Entrada_Empresa.get() or None,

            "Punto_Venta": self.Entrada_Punto_Venta.get() or None,
            "Comprobante": self.Combo_Tipo_Comprobante.get() or None,

            "Dias_Previos": (
                int(self.Entrada_Dias_Previos.get()) 
                if self.Entrada_Dias_Previos.get() else None
            ),
            "Ignorar_Dia_Actual": self.Variable_Ignorar_Hoy.get(),
            "Concepto": self.Combo_Concepto.get() or None,
            "Moneda_Extranjera": not self.Variable_Misma_Moneda.get(),
            "Pago_En_Misma_Moneda": self.Variable_Misma_Moneda.get(),
            "Tipo_Moneda_Extranjera": self.Combo_Tipo_Moneda_Extranjera.get() or None,
            "Tipo_Cambio": (
                float(self.Entrada_Tipo_Cambio.get())
                if self.Entrada_Tipo_Cambio.get() else None
            ),
            "Actividad_Asociada": self.Entrada_Actividad_Asociada.get().strip() or None,
            "Referencia": self.Entrada_Referencia.get().strip() or None,

            "IVA": float(self.Combo_IVA.get()) if self.Combo_IVA.get() else None,
            "Tipo_DNI": self.Combo_Tipo_DNI.get() or None,
            "Numero_DNI": self.Entrada_Numero_DNI.get() or None,
            "Apellido_Nombre_Razon_Social": (
                self.Entrada_Nombre_Negocio.get() or None
            ),
            "Domicilio_Comercial": self.Entrada_Domicilio_Comercial.get().strip() or None,
            "Correo_Electronico": self.Entrada_Correo_Electronico.get() or None,
            "Tipo_Pago": [
                Metodo for Metodo, Variable 
                in self.Variables_Metodo_Pago.items() 
                if Variable.get()
            ],
            "Tipo_Debito": self.Entradas_Debito[0]["Tipo"].get() if self.Entradas_Debito else None,
            "Numero_Debito": self.Entradas_Debito[0]["Numero"].get() if self.Entradas_Debito else None,
            "Tipo_Credito": self.Entradas_Credito[0]["Tipo"].get() if self.Entradas_Credito else None,
            "Numero_Credito": self.Entradas_Credito[0]["Numero"].get() if self.Entradas_Credito else None,
            "Mas_Un_Comprador": self.Mas_Un_Comprador.get(),
            "Tipo_Remito": self.Entradas_Remitos[0]["Tipo"].get() if self.Entradas_Remitos else None,
            "Punto_Venta_Remito": self.Entradas_Remitos[0]["Punto"].get() if self.Entradas_Remitos else None,
            "Comprobante_Remito": self.Entradas_Remitos[0]["Numero"].get() if self.Entradas_Remitos else None,
            "Fecha_Remito": self.Entradas_Remitos[0]["Fecha"].get() if self.Entradas_Remitos else None,
            
            "Codigo": self.Entrada_Codigo.get() or None,
            "Producto": self.Entrada_Descripcion.get() or None,
            "Cantidad": (
                float(self.Entrada_Cantidad.get())
                if self.Entrada_Cantidad.get() else None
            ),
            "Unidad_Medida": self.Combo_Unidad.get() or None,
            "Precio_Unitario": (
                float(self.Entrada_Precio.get())
                if self.Entrada_Precio.get() else None
            ),
            "Bonificacion_Porcentual": (
                float(self.Entrada_Descuento.get())
                if self.Entrada_Descuento.get() and float(self.Entrada_Descuento.get()) > 0 else None
            ),
            "Bonificacion_Monto": None,
            "Tipo_Tributo": self.Entrada_Tipo_Tributo.get().strip() or None,
            "Detalle_Tributo": self.Entrada_Detalle_Tributo.get().strip() or None,
            "Base_Imponible_Tributo": (
                float(self.Entrada_Base_Imponible.get().strip())
                if self.Entrada_Base_Imponible.get().strip() else None
            ),
            "Alicuota_Tributo": (
                float(self.Entrada_Alicuota_Tributo.get().strip())
                if self.Entrada_Alicuota_Tributo.get().strip() else None
            ),
            "Decimales_Precio": self.Combo_Decimales_Precio.get() or None,
            "Decimales_Cantidad": self.Combo_Decimales_Cantidad.get() or None
        })

        # Guardar Valores_Predeterminados.json.
        with open(
            Json_Valores_Predeterminados, 
            "w", 
            encoding = "utf-8"
        ) as Archivo:
            json.dump(
                Configuracion, 
                Archivo, 
                indent = 4, 
                ensure_ascii = False
            )

    def Abrir_Enlace_Actualizacion(self):

        """
        Abre el enlace de actualización en el navegador predeterminado 
        cuando se hace clic.

        Example:
            self.Abrir_Enlace_Actualizacion()

        """

        webbrowser.open(Enlace_Suscripcion['Url_Pago'])

    def Al_Cambiar_Moneda(self) -> None:

        """
        Maneja cambios en la opción de pago en moneda.

        Example:
            self.Al_Cambiar_Moneda()

        """

        if self.Variable_Misma_Moneda.get():
            self.Marco_Tipo_Cambio.pack_forget()
            self.Combo_Tipo_Moneda_Extranjera.set('')  # Limpiar selección.
        else:
            # No hacer nada aquí, el campo de tipo de cambio se mostrará
            # solo cuando se seleccione una moneda.
            pass
    
    def Al_Seleccionar_Moneda(self, Evento) -> None:

        """
        Maneja la selección de tipo de moneda extranjera.

        Args:
            Evento: Evento de selección de Combobox.

        Example:
            self.Al_Seleccionar_Moneda(Evento)

        """

        if self.Combo_Tipo_Moneda_Extranjera.get() and not self.Variable_Misma_Moneda.get():
            self.Marco_Tipo_Cambio.pack(fill = "x", pady = 5)
        else:
            self.Marco_Tipo_Cambio.pack_forget()

    def Validar_Dias_Previos(self, Nuevo_Valor):

        """
        Valida que el valor de días previos esté entre 0 y 4.

        Args:
            Nuevo_Valor (str): El valor a validar.

        Returns:
            bool: True si es válido, False en caso contrario.

        Example:
            Resultado = self.Validar_Dias_Previos("3")  # Retorna True

        """

        if not Nuevo_Valor:
            return True
        try:
            Valor = int(Nuevo_Valor)
            return 0 <= Valor <= 4
        except ValueError:
            return False

    def Agregar_Marcador_De_Posicion(
        self, 
        Entrada, 
        Marcador, 
        Color = "gray"
    ):

        """
        Agrega texto marcador de posición a un widget Entry que desaparece
        al obtener el foco.

        Args:
            Entrada (ttk.Entry): El widget de entrada.
            Marcador (str): El texto a mostrar cuando está vacío.
            Color (str): El color del texto marcador.

        Example:
            self.Agregar_Marcador_De_Posicion(
                Entrada = self.Entrada_Archivo,
                Marcador = "Seleccione un archivo...",
                Color = "gray"
            )

        """

        def Al_Obtener_Foco(Evento):
            # Limpiar marcador al obtener foco.
            if Entrada.get() == Marcador:
                Entrada.delete(0, Tk.END)
                Entrada.config(foreground = "black")

        def Al_Perder_Foco(Evento):
            # Restaurar marcador si está vacío.
            if not Entrada.get():
                Entrada.insert(0, Marcador)
                Entrada.config(foreground = Color)

        # Establecer estado inicial.
        Entrada.insert(0, Marcador)
        Entrada.config(foreground = Color)

        # Vincular eventos de foco.
        Entrada.bind("<FocusIn>", Al_Obtener_Foco)
        Entrada.bind("<FocusOut>", Al_Perder_Foco)

    def Iniciar(self):

        """
        Inicializa y ejecuta el bucle principal de la ventana de 
        configuración.

        Example:
            self.Iniciar()  # Inicia la ventana de configuración

        """
        
        self.Ventana.mainloop()
