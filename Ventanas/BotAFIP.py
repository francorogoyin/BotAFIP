from Ventanas.Base import *
from Ventanas.Config import *
from ProPago import Enlace_Suscripcion
from Ventanas.Emparejador import *

class Ventana_BotAFIP(Ventana_Base):

    """
    Ventana_BotAFIP implementa una interfaz moderna y responsiva para la 
    aplicación BotAFIP con un diseño visual mejorado y una mejor 
    experiencia de usuario.

    Attributes:
        Ancho (int): El tamaño horizontal de la ventana en píxeles.
        Alto (int): El tamaño vertical de la ventana en píxeles.
        Ruta_Icono (str): Ruta completa al archivo de ícono.
        Color_Fondo (str): Código de color hexadecimal para el fondo.
        Ruta_Valores_Predeterminados (str): Ruta al archivo JSON.
        Colores_Tema (Dict[str, str]): Esquema de colores para la interfaz.
        Ventana (Tk.Window): La ventana principal de la aplicación.
        Marco_Contenido (ttk.Frame): Contenedor principal para elementos.
        Entrada_Archivo (ttk.Entry): Widget para la ruta del archivo.
        Barra_Progreso (ttk.Progressbar): Indicador visual de progreso.

    Example:
        Ventana_Principal = Ventana_BotAFIP(
            Ancho = 1024,
            Alto = 768,
            Ruta_Icono = "assets/icon.ico"
        )
        Ventana_Principal.Iniciar()

    """

    def __init__(
        self, 
        Ancho: int, 
        Alto: int, 
        Ruta_Icono: str = Ruta_Icono, 
        Color_Fondo: str = "#f5f5f7",
        Ruta_Valores_Predeterminados: str = Json_Valores_Predeterminados
    ):
        # Inicializar clase padre con propiedades de ventana moderna.
        super().__init__(
            Ancho, 
            Alto, 
            "BotAFIP", 
            Ruta_Icono, 
            Color_Fondo
        )
        
        # Definir colores del tema para estilo consistente.
        self.Colores_Tema: Dict[str, str] = {
            "Primario": "#007AFF",
            "Secundario": "#5856D6",
            "Exito": "#34C759",
            "Fondo": Color_Fondo,
            "Superficie": "#FFFFFF",
            "Texto": "#1C1C1E",
            "Texto_Secundario": "#8E8E93"
        }
        
        # Almacenar parámetros de inicialización.
        self.Ancho = Ancho
        self.Alto = Alto
        self.Ruta_Icono = Ruta_Icono
        self.Ruta_Valores_Predeterminados = Ruta_Valores_Predeterminados

        # Almacenar ruta de datos de usuario e inicializar información.
        self.Ruta_Datos_Usuario: str = Json_Usuario
        self.Info_Usuario: Dict[str, Any] = self.Cargar_Datos_Usuario()

        # Configurar estilos modernos.
        self.Configurar_Estilos()
        
        # Crear contenedor principal para diseño responsivo.
        self.Crear_Contenedor_Principal()
        
        # Inicializar componentes de UI.
        self.Crear_Encabezado()
        self.Crear_Seccion_Archivo()
        self.Crear_Seccion_Accion()
        
        # Configurar comportamiento de redimensionamiento.
        self.Configurar_Comportamiento_Responsivo()

    def Cargar_Datos_Usuario(self) -> Dict[str, Any]:

        """
        Carga y retorna los datos de usuario desde el archivo Usuario.json.

        Returns:
            Dict[str, Any]: Diccionario con licencia e información personal.

        Example:
            Datos_Usuario = self.Cargar_Datos_Usuario()
            Estado_Licencia = Datos_Usuario["Licencia"]["Estado"]
        
        """

        try:
            with open(
                self.Ruta_Datos_Usuario, 
                "r", 
                encoding = "utf-8"
            ) as Archivo:
                return json.load(Archivo)
        except (FileNotFoundError, json.JSONDecodeError):
            messagebox.showerror(
                "Error",
                "Error al cargar datos de usuario. Revisar Usuario.json."
            )
            return {}
    
    def Configurar_Estilos(self):

        """
        Configura estilos personalizados para todos los widgets usando un 
        lenguaje de diseño moderno.

        Example:
            self.Configurar_Estilos()  # Aplica estilo moderno

        """

        Estilo = ttk.Style()
        
        # Configurar estilo de botón moderno.
        Estilo.configure(
            "Moderno.TButton",
            padding = (20, 10),
            font = ("Segoe UI", 11),
            background = self.Colores_Tema["Primario"]
        )
        
        # Configurar estilo de entrada.
        Estilo.configure(
            "Moderno.TEntry",
            padding = 10,
            fieldbackground = self.Colores_Tema["Superficie"]
        )
        
        # Configurar estilo de marco.
        Estilo.configure(
            "Moderno.TFrame",
            background = self.Colores_Tema["Fondo"]
        )
        
        # Configurar estilo de barra de progreso.
        Estilo.configure(
            "Moderno.Horizontal.TProgressbar",
            background = self.Colores_Tema["Primario"],
            troughcolor = self.Colores_Tema["Fondo"]
        )

        # Configurar estilo de insignia de condición.
        Estilo.configure(
            "Condicion.TFrame",
            background = self.Colores_Tema["Superficie"]
        )

    def Crear_Contenedor_Principal(self):

        """
        Crea el marco contenedor principal con diseño de cuadrícula 
        responsivo.

        Example:
            self.Crear_Contenedor_Principal()  # Configura diseño principal

        """

        self.Marco_Contenido = ttk.Frame(
            self.Ventana,
            style = "Moderno.TFrame",
            padding = 20
        )
        self.Marco_Contenido.grid(
            row = 0,
            column = 0,
            sticky = "nsew"
        )
        
        # Configurar pesos de cuadrícula para responsividad.
        self.Ventana.grid_rowconfigure(0, weight = 1)
        self.Ventana.grid_columnconfigure(0, weight = 1)
        
        # Configurar cuadrícula del marco de contenido.
        for i in range(4):
            self.Marco_Contenido.grid_rowconfigure(i, weight = 1)
        self.Marco_Contenido.grid_columnconfigure(0, weight = 1)

    def Crear_Encabezado(self):

            """
            Crea la sección de encabezado con título, estado de usuario y botón 
            de configuración.

            Example:
                self.Crear_Encabezado()  # Configura encabezado con información

            """

            Marco_Encabezado = ttk.Frame(
                self.Marco_Contenido,
                style = "Moderno.TFrame"
            )
            Marco_Encabezado.grid(
                row = 0,
                column = 0,
                sticky = "ew",
                pady = (0, 20)
            )
            
            # Crear etiqueta de logo con tamaño apropiado.
            self.Imagen_Logo = Tk.PhotoImage(file = Ruta_Banner)

            # Submuestrear la imagen para reducir tamaño
            self.Imagen_Logo = self.Imagen_Logo.subsample(3, 3)  
            Etiqueta_Logo = Tk.Label(
                Marco_Encabezado,
                image = self.Imagen_Logo,
                bg = self.Colores_Tema["Fondo"]
            )
            Etiqueta_Logo.pack(side = "left")
            
            # Crear marco de estado de usuario.
            Marco_Estado_Usuario = ttk.Frame(
                Marco_Encabezado,
                style = "Moderno.TFrame"
            )
            Marco_Estado_Usuario.pack(side = "right", padx = (0, 10))
            
            # Obtener información de usuario.
            Info_Licencia = self.Info_Usuario.get("Licencia", {})
            Estado_Usuario = Info_Licencia.get("Estado", "Inactivo")
            Condicion_Usuario = Info_Licencia.get("Condicion", "Gratis")
            
            # Crear marco de insignia de condición.
            Insignia_Condicion = ttk.Frame(
                Marco_Estado_Usuario,
                style = "Condicion.TFrame",
                padding = (8, 4)
            )
            Insignia_Condicion.pack(side = "left", padx = 5)

            # Agregar bordes redondeados y borde sutil.
            Insignia_Condicion.configure(
                relief = "solid",
                borderwidth = 1
            )

            # Crear etiqueta de condición (Premium/Gratis).
            Etiqueta_Condicion = ttk.Label(
                Insignia_Condicion,
                text = Condicion_Usuario,
                font = ("Segoe UI", 11, "bold"),
                foreground = (
                    self.Colores_Tema["Exito"] 
                    if Condicion_Usuario == "Premium" 
                    else self.Colores_Tema["Texto_Secundario"]
                ),
                background = self.Colores_Tema["Superficie"]
            )
            Etiqueta_Condicion.pack(side = "left")
            
            # Agregar días restantes de prueba.
            if Estado_Usuario == 'Activo':
                try:
                    Vencimiento = datetime.strptime(
                        Info_Licencia["Fecha_Vencimiento"],
                        "%Y-%m-%d"
                    )
                    Dias_Restantes = (Vencimiento - datetime.now()).days
                    if Dias_Restantes > 0:
                        Etiqueta_Prueba = ttk.Label(
                            Marco_Estado_Usuario,
                            text = f"Quedan {Dias_Restantes} días",
                            font = ("Segoe UI", 11),
                            foreground = self.Colores_Tema["Texto_Secundario"]
                        )
                        Etiqueta_Prueba.pack(side = "left", padx = 5)
                except (KeyError, ValueError):
                    pass
            
            # Crear botón moderno de configuración.
            self.Boton_Configuracion = Tk.Button(
                Marco_Encabezado,
                text = "⚙",
                command = self.Abrir_Configuracion,
                font = ("Segoe UI", 16),
                fg = self.Colores_Tema["Texto"],
                bg = self.Colores_Tema["Fondo"],
                activebackground = self.Colores_Tema["Fondo"],
                bd = 0,
                width = 3,
                height = 1,
                cursor = "hand2"
            )
            self.Boton_Configuracion.pack(side = "right", padx = (10, 0))

    def Crear_Seccion_Archivo(self):

        """
        Crea la sección de selección de archivo con estilo moderno.

        Example:
            self.Crear_Seccion_Archivo()  # Configura entrada de archivo

        """

        Marco_Archivo = ttk.Frame(
            self.Marco_Contenido,
            style = "Moderno.TFrame"
        )
        Marco_Archivo.grid(
            row = 1,
            column = 0,
            sticky = "ew",
            pady = 20
        )
        
        # Crear entrada con estilo.
        self.Entrada_Archivo = ttk.Entry(
            Marco_Archivo,
            style = "Moderno.TEntry",
            font = ("Segoe UI", 11)
        )
        self.Entrada_Archivo.pack(
            side = "left",
            fill = "x",
            expand = True,
            padx = (0, 10)
        )
        
        # Crear botón moderno de exploración.
        self.Boton_Explorar = ttk.Button(
            Marco_Archivo,
            text = "Explorar",
            style = "Moderno.TButton",
            command = self.Seleccionar_Archivo
        )
        self.Boton_Explorar.pack(side = "right")
        
        # Cargar ruta predeterminada.
        self.Cargar_Ruta_Archivo_Predeterminada()

    def Crear_Seccion_Accion(self):

        """
        Crea la sección de acción con botón de inicio y barra de progreso.

        Example:
            self.Crear_Seccion_Accion()  # Configura acciones

        """

        Marco_Accion = ttk.Frame(
            self.Marco_Contenido,
            style = "Moderno.TFrame"
        )
        Marco_Accion.grid(
            row = 2,
            column = 0,
            sticky = "ew",
            pady = 20
        )
        
        # Crear barra de progreso.
        self.Barra_Progreso = ttk.Progressbar(
            Marco_Accion,
            style = "Moderno.Horizontal.TProgressbar",
            mode = "determinate",
            length = 300
        )
        self.Barra_Progreso.pack(fill = "x", pady = (0, 20))
        
        # Crear botón moderno de inicio.
        self.Boton_Iniciar = ttk.Button(
            Marco_Accion,
            text = "Iniciar Proceso",
            style = "Moderno.TButton",
            command = self.Iniciar_Proceso
        )
        self.Boton_Iniciar.pack()

    def Configurar_Comportamiento_Responsivo(self):

        """
        Configura el comportamiento de redimensionamiento para diseño 
        responsivo.

        Example:
            self.Configurar_Comportamiento_Responsivo()  # Configura 
            responsividad

        """

        def Al_Redimensionar(Evento: Optional[Tk.Event]):

            # Ajustar tamaños de widgets según dimensiones de ventana.
            Ancho_Actual = self.Ventana.winfo_width()
            
            # Ajustar longitud de barra de progreso.
            Nueva_Longitud = min(Ancho_Actual - 100, 600)
            self.Barra_Progreso.configure(length = Nueva_Longitud)
            
            # Ajustar padding para diferentes tamaños de ventana.
            if Ancho_Actual < 600:
                self.Marco_Contenido.configure(padding = 10)
            else:
                self.Marco_Contenido.configure(padding = 20)

        # Vincular evento de redimensionamiento.
        self.Ventana.bind("<Configure>", Al_Redimensionar)

    def Mostrar_Estado(
            self, 
            Mensaje: str, 
            Progreso: int = 0
        ):

            """
            Actualiza la barra de progreso y muestra mensajes de estado.

            Args:
                Mensaje (str): Mensaje de estado a mostrar.
                Progreso (int): Valor de progreso (0-100).

            Example:
                self.Mostrar_Estado("Procesando archivo...", 50)

            """

            self.Barra_Progreso["value"] = Progreso
            self.Ventana.update_idletasks()

    def Cargar_Ruta_Archivo_Predeterminada(self) -> None:

        """
        Recupera y establece la última ruta de archivo utilizada desde la 
        configuración. Si no existe o es inválida, establece un texto 
        marcador.

        Example:
            self.Cargar_Ruta_Archivo_Predeterminada()  # Carga ruta guardada

        """

        try:
            with open(
                self.Ruta_Valores_Predeterminados, 
                "r", 
                encoding = "utf-8"
            ) as Archivo:
                Valores_Predeterminados: Dict[str, Any] = json.load(Archivo)
                Ruta_Archivo: Optional[str] = (
                    Valores_Predeterminados.get("Ruta_Archivo")
                )
                
                if Ruta_Archivo:
                    self.Entrada_Archivo.insert(0, Ruta_Archivo)
                    self.Entrada_Archivo.config(
                        foreground = self.Colores_Tema["Texto"]
                    )
                else:
                    self.Agregar_Marcador_De_Posicion(
                        self.Entrada_Archivo,
                        "Seleccione el archivo con los datos a procesar",
                        Color = self.Colores_Tema["Texto_Secundario"]
                    )
        except (FileNotFoundError, json.JSONDecodeError):
            self.Agregar_Marcador_De_Posicion(
                self.Entrada_Archivo,
                "Seleccione el archivo con los datos a procesar",
                Color = self.Colores_Tema["Texto_Secundario"]
            )

    def Abrir_Configuracion(self) -> None:

        """
        Crea y muestra la ventana de configuración para modificar valores 
        predeterminados y preferencias.

        Example:
            self.Abrir_Configuracion()  # Muestra ventana de config

        """

        Ventana_Configuracion(
            Ancho = self.Ancho, 
            Alto = self.Alto, 
            Ruta_Icono = self.Ruta_Icono
        ).Iniciar()

    def Seleccionar_Archivo(self) -> None:

        """
        Abre un diálogo de selección de archivos que soporta formatos Excel 
        y CSV. Actualiza la entrada de archivo con la ruta seleccionada.

        Example:
            self.Seleccionar_Archivo()  # Abre diálogo de archivo

        """

        Tipos_Archivo: Tuple[Tuple[str, str], ...] = (
            ('Excel', '*.xlsx;*.xls'),
            ('CSV', '*.csv'),
            ('Todos los archivos', '*.*')
        )
        
        Nombre_Archivo: str = filedialog.askopenfilename(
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

    def Iniciar_Proceso(self) -> None:

        """
        Inicia el flujo principal de procesamiento con validación de usuario.

        Example:
            self.Iniciar_Proceso()  # Comienza el flujo con validación

        """

        # Verificar estado del usuario.
        if self.Info_Usuario.get("Licencia", {}).get("Estado") != "Activo":
            Respuesta = messagebox.showwarning(
                "Usuario Inactivo",
                "Su usuario está desactivado. ¿Desea activarlo ahora?",
                type = messagebox.YESNO
            )
            if Respuesta == "yes":
                webbrowser.open(Enlace_Suscripcion['Url_Pago'])
            return

        Archivo_Seleccionado: str = self.Entrada_Archivo.get()

        if not Archivo_Seleccionado:
            messagebox.showerror(
                "Error",
                "Por favor, seleccione un archivo para procesar."
            )
            return

        self.Mostrar_Estado("Iniciando proceso...", 0)

        # Confirmar uso de valores predeterminados.
        Usar_Valores_Predeterminados: bool = messagebox.askyesno(
            "Confirmación",
            "¿Desea utilizar los valores de relleno predeterminados?"
        )

        if not Usar_Valores_Predeterminados:
            self.Mostrar_Estado("Abriendo configuración...", 0)
            Ventana_Configuracion(
                Ancho = self.Ancho,
                Alto = self.Alto,
                Ruta_Icono = self.Ruta_Icono
            ).Iniciar()
            return

        self.Mostrar_Estado("Verificando configuración...", 25)

        # Confirmar preferencias de emparejamiento.
        Usar_Emparejamientos_Predeterminados: bool = messagebox.askyesno(
            "Confirmación",
            "¿Desea utilizar los emparejamientos de columnas predeterminados?"
        )

        if not Usar_Emparejamientos_Predeterminados:
            self.Mostrar_Estado("Abriendo emparejamiento...", 25)

            Emparejador = Ventana_Emparejador(
                Ancho = 600,
                Alto = 800,
                Ruta_Icono = Ruta_Icono,
                Ruta_Archivo = Archivo_Seleccionado
            )
            Emparejador.Iniciar()
            return

        # Procesar con configuración confirmada.
        self.Mostrar_Estado("Procesando archivo...", 50)
        print(f"Iniciando proceso con archivo: {Archivo_Seleccionado}")
        print("Usando valores de relleno predeterminados: Sí")
        print("Usando emparejamientos predeterminados: Sí")

        # Simular completado del proceso.
        self.Mostrar_Estado("Proceso completado", 100)

    def Agregar_Marcador_De_Posicion(
        self, 
        Entrada: ttk.Entry, 
        Marcador: str, 
        Color: str
    ) -> None:

        """
        Configura un widget Entry con texto marcador y estilo moderno.

        Args:
            Entrada (ttk.Entry): El widget para agregar marcador.
            Marcador (str): El texto a mostrar cuando está vacío.
            Color (str): El color para el texto marcador.

        Example:
            self.Agregar_Marcador_De_Posicion(
                Mi_Entrada,
                "Ingrese texto aquí",
                Color = Colores_Tema["Texto_Secundario"]
            )

        """

        def Al_Obtener_Foco(Evento: Optional[Tk.Event]) -> None:
            if Entrada.get() == Marcador:
                Entrada.delete(0, Tk.END)
                Entrada.config(
                    foreground = self.Colores_Tema["Texto"]
                )

        def Al_Perder_Foco(Evento: Optional[Tk.Event]) -> None:
            if not Entrada.get():
                Entrada.insert(0, Marcador)
                Entrada.config(foreground = Color)

            Entrada.insert(0, Marcador)
            Entrada.config(foreground = Color)
            Entrada.bind("<FocusIn>", Al_Obtener_Foco)
            Entrada.bind("<FocusOut>", Al_Perder_Foco)

    def Iniciar(self) -> None:

        """
        Inicia el bucle principal de eventos de la aplicación con la 
        interfaz moderna.

        Example:
            self.Iniciar()  # Inicia la aplicación

        """
        
        self.Ventana.mainloop()